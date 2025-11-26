from enum import Enum

class ExecutionContext(Enum):
    Privileged = "privileged"
    ConfigureTerminal = "conf_terminal"

class ConfigurationMode(Enum):
    Interface = "interface"
    Line = "line"
    Vlan = "vlan"

class InterfaceType(Enum):
    Port = ""
    Vlan = "vlan"

class LineType(Enum):
    Console = "console"
    Vty = "vty"
    Aux = "aux"

class ServiceType(Enum):
    Dhcp = "dhcp"
    Timestamps = "timestamps"
    PasswordEncryption = "password-encryption"
    Nagle = "nagle"    

class BannerType(Enum):
    Motd = "motd"
    Login = "login"
