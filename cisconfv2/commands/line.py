from cisconfv2 import Command
from cisconfv2.Enums import ExecutionContext, ConfigurationMode
from cisconfv2.typing import PasswordString

@Command(ctxs=[ExecutionContext.ConfigureTerminal], cfg_modes=[
    ConfigurationMode.Line
])
def password(b, password: PasswordString) -> str:
    return f"password {password}"

@Command(ctxs=[ExecutionContext.ConfigureTerminal], cfg_modes=[
    ConfigurationMode.Line
])
def line_login(b, local: bool = False) -> str:
    return "login local" if local else "login"

@Command(ctxs=[ExecutionContext.ConfigureTerminal], cfg_modes=[
    ConfigurationMode.Line
])
def line_exec(b, no: bool = False) -> str:
    return "no exec" if no else "exec"

