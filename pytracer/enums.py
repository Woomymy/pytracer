"""
Enumerations for command paramters
"""

from enum import StrEnum

class ExecutionContext(StrEnum):
    Privileged = "privileged"
    ConfigureTerminal = "conf_terminal"

class ConfigurationMode(StrEnum):
    Interface = "interface"
    Line = "line"
    Vlan = "vlan"

class InterfaceType(StrEnum):
    Port = ""
    Vlan = "vlan"

class LineType(StrEnum):
    Console = "console"
    Vty = "vty"
    Aux = "aux"

class SwitchPortMode(StrEnum):
    Access = "access"
    Trunk = "trunk"

class ServiceType(StrEnum):
    Dhcp = "dhcp"
    Timestamps = "timestamps"
    PasswordEncryption = "password-encryption"
    Nagle = "nagle"    

class BannerType(StrEnum):
    Motd = "motd"
    Login = "login"

class LineTransportInput(StrEnum):
    Telnet = "telnet"
    SSH = "ssh"
    All = "all"
    TransportNone = "none"
