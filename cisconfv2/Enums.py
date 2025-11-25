from enum import Enum

class ExecutionContext(Enum):
    Privileged = "privileged",
    Configure_Terminal = "conf_terminal"

class ConfigurationMode(Enum):
    Interface = "interface"

class InterfaceType(Enum):
    Port = ''
    Vlan = 'vlan'
