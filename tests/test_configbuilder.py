from pytracer import ConfigBuilder, ExecutionContext, ConfigurationMode
from pytracer.enums import LineType, InterfaceType
from pytest import fixture

@fixture(autouse=True)
def reset_config_builder():
    ConfigBuilder.reset_instance()

class TestConfigBuilder():
    def test_set_context(self):
        """
        Checks if context is always ExecutionContext.Privileged when starting
        and changing to configureterminal works
        """
        config_builder = ConfigBuilder()

        assert config_builder.get_current_ctx() == ExecutionContext.Privileged

        assert config_builder.get_script() == []

        config_builder.switch_to_context(ExecutionContext.ConfigureTerminal)
        assert config_builder.get_current_ctx() == ExecutionContext.ConfigureTerminal
        assert config_builder.get_script() == ['configure terminal']

        config_builder.switch_to_context(ExecutionContext.Privileged)
        assert config_builder.get_current_ctx() == ExecutionContext.Privileged
        assert config_builder.get_script() == ['configure terminal', 'end']

        # Test if not chaning context does something
        config_builder.switch_to_context(ExecutionContext.Privileged)
        assert config_builder.get_current_ctx() == ExecutionContext.Privileged
        assert config_builder.get_script() == ['configure terminal', 'end']

    def test_conf_add(self):
        """
        Checks if context is always ExecutionContext.Privileged when starting
        and changing to configureterminal works
        """
        cb = ConfigBuilder()

        cb._conf_add('hello world')
        script = ['hello world']
        assert cb.get_script() == script

    def test_conf_add_indent(self):
        """
        Check if indent works fine by default
        """
        cb = ConfigBuilder()
        script = []

        cb.switch_to_context(ExecutionContext.ConfigureTerminal)
        cb._conf_add('hello')
        script.append('configure terminal')
        script.append('    hello')

        assert cb.get_script() == script

        with cb.line(LineType.Vty, 0):
            cb._conf_add('hello')
        
        # depth for configure terminal + line vty
        script.append('    line vty 0')
        script.append('        hello')
        script.append('    exit')

        assert cb.get_script() == script

        # Manual indent
        cb._conf_add('hello world', 1)
        script.append('    hello world')
        assert cb.get_script() == script

    def test_config_mode_changes(self):
        """
        Checks if cfg_mode is always set correctly
        """
        cb = ConfigBuilder()

        cb.switch_to_context(ExecutionContext.ConfigureTerminal)
        assert cb.get_config_mode() == None

        with cb.interface('G0/0/0'):
            assert cb.get_config_mode() == ConfigurationMode.Interface

        with cb.interface('G0/0/0', InterfaceType.Vlan):
            assert cb.get_config_mode() == ConfigurationMode.Interface

        with cb.interfaces('G0/0/0'):
            assert cb.get_config_mode() == ConfigurationMode.Interface

        with cb.line(LineType.Vty, 0):
            assert cb.get_config_mode() == ConfigurationMode.Line

        with cb.lines(LineType.Vty, 0, 15):
            assert cb.get_config_mode() == ConfigurationMode.Line

        with cb.vlan(50):
            assert cb.get_config_mode() == ConfigurationMode.Vlan
