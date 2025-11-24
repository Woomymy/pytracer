from enum import Enum

class Lines(Enum):
    Console = "console"
    Vty = "vty"
    Aux = "aux"

class Banners(Enum):
    Motd = "motd"
    Login = "login"

class ExecutionMode(Enum):
    Privileged = "enable"
    Configure_Term = "conf t"

class InterfaceType(Enum):
    Port = ''
    Vlan = 'vlan'

class SwitchPortMode(Enum):
    Access = 'access'
    Trunk = 'trunk'

class TransportInput(Enum):
    SSH = "ssh"

class AccessGroupMode(Enum):
    In = "in"
    Out = "out"
