from pytracer import InterfaceCommand
from pytracer.util import no_if
from pytracer.enums import SwitchPortMode
from pytracer.typing import OptionalIfNo
from ipaddress import IPv4Address

@InterfaceCommand()
def ip_address(b, ipaddress: OptionalIfNo[IPv4Address] = None, netmask: OptionalIfNo[IPv4Address] = None, *, no: bool = False):
    return no_if(
        no,
        "ip address",
        f"{ipaddress} {netmask}"
    )

@InterfaceCommand()
def shutdown(b, *, no: bool = False):
    return no_if(no, "shutdown")

@InterfaceCommand()
def description(b, description: OptionalIfNo[str] = None, *, no: bool = False):
    return no_if(no, "description", description)

@InterfaceCommand()
def switchport_mode(b, mode: SwitchPortMode, *, no: bool = False):
    return no_if(no, f"switchport mode {mode}")

@InterfaceCommand()
def switchport_access_vlan(b, vid: int):
    return f"switchport access vlan {vid}"

@InterfaceCommand()
def switchport_trunk_native_vlan(vid: int):
    return f"switchport trunk native vlan {vid}"

@InterfaceCommand()
def switchport_trunk_native_vlan(vids: list[int]):
    return f"switchport trunk allowed vlan {vids.join(',')}"

@InterfaceCommand()
def encapsulation_dot1q(vlanid: OptionalIfNo[str] = None, native: bool = False, *, no: bool = False):
    return no_if(no, "encapsulation dot1Q", f"{vlanid} {"native" if native else ""}")
