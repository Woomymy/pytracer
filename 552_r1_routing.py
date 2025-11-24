from cisconf import *

NATIVE_VLAN = "1000"

# needs_dot1q, ip
IFACES_CONFIG_MAP = {
    'G0/0/1.20': (True, ('10.20.0.1', '255.255.255.0')),
    'G0/0/1.30': (True, ('10.30.0.1', '255.255.255.0')),
    'G0/0/1.40': (True, ('10.40.0.1', '255.255.255.0')),
    # A besoin de l'encapsulation .1Q
    'G0/0/1.1000': (True, None),
    'G0/0/0': (False, ('172.16.1.1', '255.255.255.0')),
}

set_mode(ExecutionMode.Configure_Term)

with interface("G0/0/1"):
    no_shutdown()

for iface, (needs_dot1q, ip) in IFACES_CONFIG_MAP.items():
    with interface(iface):
        no_shutdown()
        if needs_dot1q:
            vlanid = iface.split('.')[1] # vlanid == sub if id
            encapsulation_dot1q(vlanid, vlanid == NATIVE_VLAN)
            description("Some Vlan")
        if ip != None:
            ip_address(*ip)

print_config()
