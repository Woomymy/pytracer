from contextlib import contextmanager

from enumerations import *

config_script = []

VTY_LINE_START = '0'
VTY_LINE_END = '15'

CONSOLE_LINE_START = '0'

AUX_LINE_START = '0'

@contextmanager
def line(linetype: Lines, lineid: str):
    config_script.append(f"line {linetype.value} {lineid}")

    try:
        yield None
    finally:
        config_script.append("exit")

@contextmanager
def lines(linetype: Lines, rangestart: str, rangeend: str):
    config_script.append(f"line {linetype.value} {rangestart} {rangeend}")

    try:
        yield None
    finally:
        config_script.append("exit")

@contextmanager
def vlan(vlanid: str):
    config_script.append(f"vlan {vlanid}")

    try:
        yield None
    finally:
        config_script.append("exit")

@contextmanager
def interface(inid: str, intype: InterfaceType = InterfaceType.Port):
    if intype == InterfaceType.Port:
        # interface G0/0/0
        config_script.append(f"interface {inid}")
    else:
        # interface vlan 20
        config_script.append(f"interface {intype.value} {inid}")

    try:
        yield None
    finally:
        config_script.append("exit")

@contextmanager
def interfaces(rangestring: str):
    config_script.append(f"interface range {rangestring}")

    try:
        yield None
    finally:
        config_script.append("exit")

def no_ip_domain_lookup():
    config_script.append("no ip domain-lookup")

def save_running_config():
    # By default IOS asks for confirmation
    config_script.append("copy running-config startup-config")
    config_script.append("")

def set_password(password: str):
    config_script.append(f"password {password}")

def require_login(options: str = ""):
    config_script.append(f"login {options}")

def enable_secret(secret: str):
    config_script.append(f"enable secret {secret}")

def hostname(hostname: str):
    config_script.append(f"hostname {hostname}")

def enable_password_encryption():
    config_script.append("service password-encryption")

def banner(bannertype: Banners, message: str):
    config_script.append(f"banner {bannertype.value} \"{message}\"")

def raw_command(command: str):
    config_script.append(command)

def get_script() -> list:
    return config_script

def no_exec():
    config_script.append("no exec")

def name(name: str):
    config_script.append(f"name {name}")

def set_mode(mode: ExecutionMode):
    config_script.append(mode.value)

def ip_address(ip: str, netmask: str):
    config_script.append(f"ip address {ip} {netmask}")

def shutdown():
    config_script.append("shutdown")

def no_shutdown():
    config_script.append("no shutdown")

def ip_default_gateway(gateway: str):
    config_script.append(f"ip default-gateway {gateway}")

def switchport_mode(mode: SwitchPortMode):
    config_script.append(f"switchport mode {mode.value}")

def switchport_access_vlan(vid: str):
    config_script.append(f"switchport access vlan {vid}")

def switchport_trunk_native_vlan(vid: str):
    config_script.append(f"switchport trunk native vlan {vid}")

def switchport_trunk_allowed_vlan(vlans: str):
    config_script.append(f"switchport trunk allowed vlan {vlans}")

def encapsulation_dot1q(vlanid: str, native: bool = False):
    config_script.append(f"encapsulation dot1Q {vlanid} {"native" if native else ""}")

def print_config():
    print('\n'.join(get_script()))

def ip_route(prefix: str, mask: str, hop: str, metric: int | None = None):
    metricpart = "" if metric is None else f" {metric}"

    config_script.append(f"ip route {prefix} {mask} {hop}{metricpart}")

def user(username: str, secret: str):
    config_script.append(f"user {username} secret {secret}")

def ip_domain_name(name: str):
    config_script.append(f"ip domain-name {name}")

def crypto_key_gen_rsa(modulus: str = "4096"):
    config_script.append(f"crypto key generate rsa general-keys modulus {modulus}")

def transport_input(input: TransportInput):
    config_script.append(f"transport input {input.value}")

def description(desc: str):
    config_script.append(f"description {desc}")

## ACLs
# Access list numérotée, déprécié
def access_list(id: str, command: str):
    config_script.append(f"access-list {id} {command}")

def reset_access_list(id: str):
    config_script.append(f"no access-list {id}")

def ip_access_group(id: str, mode: AccessGroupMode):
    config_script.append(f"ip access-group {id} {mode.value}")
