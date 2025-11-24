from cisconf import *

TRUNK_INTERFACE = "F0/1"
MANAGEMENT_VLAN = "20"
NATIVE_VLAN = '1000'
ALLOWED_VLANS = '20,30,40,1000'
MANAGEMENT_VLAN_IP = ('10.20.0.3', '255.255.255.0')

IP_DEFAULT_GATEWAY = '10.20.0.1'

VLANS = {
    '20': "Management",
    '30': "Operations",
    '40': "Sales",
    '999': "ParkingLot",
    '1000': "Native"
}

VLANS_RANGES = {
    '20': 'F0/5',
    '30': '',
    '40': 'F0/18',
    '999': 'F0/2-4, F0/6-17, F0/19-24, G0/1-2',
}

set_mode(ExecutionMode.Configure_Term)

# Création des VLANs
for vid, vname in VLANS.items():
    with vlan(vid):
        name(vname)

ip_default_gateway(IP_DEFAULT_GATEWAY)
with interface(MANAGEMENT_VLAN, InterfaceType.Vlan):
    ip_address(*MANAGEMENT_VLAN_IP)

for vid, vports in VLANS_RANGES.items():
    if vports.strip() != "":
        with interfaces(vports):
            switchport_mode(SwitchPortMode.Access)
            switchport_access_vlan(vid)
            shutdown()

# S1 a 2 trunks
for iface in [TRUNK_INTERFACE]:
    with interface(iface):
        switchport_mode(SwitchPortMode.Trunk)
        switchport_trunk_native_vlan(NATIVE_VLAN)
        switchport_trunk_allowed_vlan(ALLOWED_VLANS)

print_config()
