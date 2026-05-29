from pytracer import InterfaceCommand
from pytracer.util import no_if
from pytracer.enums import SwitchPortMode, DuplexMode, EthernetSpeedMode
from pytracer.typing import OptionalIfNo
from ipaddress import IPv4Address

@InterfaceCommand()
def duplex(mode: DuplexMode):
    return f"duplex {mode}"

@InterfaceCommand()
def speed(speed: EthernetSpeedMode):
    return f"speed {speed}"

@InterfaceCommand()
def mdix_auto(*, no: bool = False):
    return no_if(no, "mdix auto")

@InterfaceCommand()
def ip_address(ipaddress: OptionalIfNo[IPv4Address] = None, netmask: OptionalIfNo[IPv4Address] = None, *, no: bool = False):
    return no_if(
        no,
        "ip address",
        f"{ipaddress} {netmask}"
    )

@InterfaceCommand()
def shutdown(*, no: bool = False):
    return no_if(no, "shutdown")

@InterfaceCommand()
def description(description: OptionalIfNo[str] = None, *, no: bool = False):
    return no_if(no, "description", description)

@InterfaceCommand()
def switchport_mode(mode: SwitchPortMode, *, no: bool = False):
    return no_if(no, f"switchport mode {mode}")

@InterfaceCommand()
def switchport_access_vlan(vid: int):
    return f"switchport access vlan {vid}"

@InterfaceCommand()
def switchport_trunk_native_vlan(vid: int):
    return f"switchport trunk native vlan {vid}"

@InterfaceCommand()
def switchport_trunk_allowed_vlans(vids: list[int]):
    return f"switchport trunk allowed vlan {','.join(str(vid) for vid in vids)}"

@InterfaceCommand()
def encapsulation_dot1q(vlanid: OptionalIfNo[str] = None, native: bool = False, *, no: bool = False):
    return no_if(no, "encapsulation dot1Q", f"{vlanid} {"native" if native else ""}")
