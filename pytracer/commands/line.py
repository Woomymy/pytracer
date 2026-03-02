from pytracer import Command
from pytracer.util import no_if
from pytracer.enums import ExecutionContext, ConfigurationMode, LineTransportInput
from pytracer.typing import PasswordString

@Command(ctxs=[ExecutionContext.ConfigureTerminal], cfg_modes=[
    ConfigurationMode.Line
])
def password(b, password: PasswordString) -> str:
    return f"password {password}"

@Command(ctxs=[ExecutionContext.ConfigureTerminal], cfg_modes=[
    ConfigurationMode.Line
])
def line_login(b, local: bool = False, *, no: bool = False) -> str:
    return no_if(no, "login local" if local else "login")

@Command(ctxs=[ExecutionContext.ConfigureTerminal], cfg_modes=[
    ConfigurationMode.Line
])
def line_exec(b, *, no: bool = False) -> str:
    return no_if(no, "exec")

@Command(ctxs=[ExecutionContext.ConfigureTerminal], cfg_modes=[
    ConfigurationMode.Line
])
def transport_input(cb, input: LineTransportInput | list[LineTransportInput]):
    input_str = str(input) if type(input) != list else ' '.join(str(v) for v in input)
    return f"transport input {input_str}"
