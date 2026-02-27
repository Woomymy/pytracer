from pytracer.enums import ExecutionContext, ConfigurationMode
from pytracer.typing import NonEmptyString
from pytracer import Command

@Command(ctxs=[ExecutionContext.ConfigureTerminal], cfg_modes=[
    ConfigurationMode.Vlan
])
def set_name(b, name: NonEmptyString) -> str:
    return f"name {name}"
