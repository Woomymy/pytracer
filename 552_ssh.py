from cisconf import *

set_mode(ExecutionMode.Configure_Term)

user("SSHadmin", "$cisco123!")
ip_domain_name("ccna-lab.com")
crypto_key_gen_rsa('1024')

with lines(Lines.Vty, VTY_LINE_START, "4"):
    transport_input(TransportInput.SSH)
    require_login("local")

print_config()
