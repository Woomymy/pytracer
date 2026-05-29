"""
Performs tests on Command
"""

from pydantic import ValidationError
from pytest import raises, fixture

from pytracer.exceptions import InvalidContextException, InvalidConfigModeException
from pytracer.typing import NonEmptyString, OptionalIfNo
from pytracer.enums import LineType, ExecutionContext
from pytracer import ConfigureTerminalCommand, LineCommand, PrivilegedCommand, \
    ConfigBuilder, UniversalCommand, InterfaceCommand


@fixture(autouse=True)
def reset_config_builder():
    ConfigBuilder.reset_instance()

@PrivilegedCommand()
def my_privileged_command() -> str:
    return "test"

@ConfigureTerminalCommand()
def my_ct_command(a: int, b: NonEmptyString = "", c: OptionalIfNo[int] = None, *, no: bool = False) -> str:
    return f"{a} {b} {c}"

@LineCommand()
def my_ct_line_command(a: int, b: NonEmptyString, c: OptionalIfNo[int]) -> str:
    return f"{a} {b} {c}"

@UniversalCommand()
def my_universal_comamnd() -> str:
    return ""

@InterfaceCommand()
def my_multiline_command() -> list[str]:
    return ["hello", "there"]

class TestCommands():
    def test_context_ok(self):
        cb = ConfigBuilder()

        # Should already be the default
        cb.switch_to_context(ExecutionContext.Privileged)
        my_privileged_command()

        # Can't execute configure_terminal in privileged
        with raises(InvalidContextException):
            my_ct_command(0, "i", 0)
        
        cb.switch_to_context(ExecutionContext.ConfigureTerminal)
        my_ct_command(0, "i", 0)

        # Can't execute privileged in configure_terminal
        with raises(InvalidContextException):
            my_privileged_command()
    
    def test_config_mode_ok(self):
        cb = ConfigBuilder()
        cb.switch_to_context(ExecutionContext.ConfigureTerminal)

        # None can run in None
        my_ct_command(0, "i", 0)
        # Can't run [Line] configuration command in [None]
        with raises(InvalidConfigModeException):
            my_ct_line_command(0, "i", 0)

        # Can run line in line
        with cb.line(LineType.Vty, 0):
            my_ct_line_command(0, "1", 0)

        with raises(InvalidConfigModeException):
            # Can't run None in line
            with cb.line(LineType.Vty, 0):
                my_ct_command(0, "1", 0)

    def test_optional_if_no(self):
        cb = ConfigBuilder()
        cb.switch_to_context(ExecutionContext.ConfigureTerminal)

        my_ct_command(0, "i", 0)
        my_ct_command(0, "i", no=True)

        # c is optional if no, but in this case, no = False
        with raises(ValidationError):
            my_ct_command(0, "i")
        
        # b is not Optional If no and the default value is broken
        with raises(ValidationError):
            my_ct_command(0, no=True)

    def test_universal_command(self):
        # Tests if an universal command can run everywhere
        cb = ConfigBuilder()

        my_universal_comamnd()
        cb.switch_to_context(ExecutionContext.ConfigureTerminal)
        my_universal_comamnd()

        with cb.line(LineType.Vty, 0):
            my_universal_comamnd()

    def test_commands_builder_append(self):
        # Check if the commands append text in the config builder
        cb = ConfigBuilder()
        script = []

        my_privileged_command()
        script.append('test')

        cb.switch_to_context(ExecutionContext.ConfigureTerminal)
        script.append('configure terminal')

        with cb.interface("G0/0"):
            script.append('    interface G0/0')
            my_multiline_command()
            script.append('        hello')
            script.append('        there')
        
        script.append('    exit')

        assert cb.get_script() == script

