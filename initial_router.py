from pytracer import ConfigBuilder, ExecutionContext
from pytracer.commands import *
from pytracer.enums import *
from pytracer.constants import *

ENABLE_PW = "class"
CONSOLE_PW = "cisco"

cb = ConfigBuilder()

cb.switch_to_context(ExecutionContext.ConfigureTerminal)

hostname(cb, "R1")
service_enable(cb, ServiceType.PasswordEncryption)
enable_secret(cb, ENABLE_PW)
banner(cb, BannerType.Motd, "Pas de betises")

with cb.line(LineType.Console, CONSOLE_LINE_START):
    password(cb, CONSOLE_PW)
    line_login(cb)

with cb.line(LineType.Aux, AUX_LINE_START):
    line_exec(cb, no=True)

with cb.interface("G0/0"):
    ip_address(cb,
        IPv4Address("192.168.0.36"),
        IPv4Address("255.255.255.0"))
    
    ip_address(cb, no=True)

ip_default_gateway(cb, IPv4Address("192.168.0.1"))

banner(cb, BannerType.Motd, no=True)

ip_route(cb, IPv4Address("0.0.0.0"), IPv4Address("0.0.0.0"), IPv4Address("192.168.0.1"))

user(cb, "user", "password")
ip_domain_name(cb, no=True)

with cb.lines(LineType.Vty, VTY_LINE_START, VTY_LINE_END):
    transport_input(cb, [LineTransportInput.SSH, LineTransportInput.Telnet])

cb.switch_to_context(ExecutionContext.Privileged)
save_running_config(cb)

cb.print()
