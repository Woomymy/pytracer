from cisconf import *

set_mode(ExecutionMode.Configure_Term)

with interface('G0/0/1'):
    no_shutdown()
    ip_address('10.20.0.4', '255.255.255.0')

ip_route('0.0.0.0', '0.0.0.0', '10.20.0.1')

print_config()
