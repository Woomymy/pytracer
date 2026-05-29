from pytracer import ConfigBuilder
from pytracer.commands import *
from pytracer.enums import *
from pytracer.constants import *

ENABLE_PW = "class"
CONSOLE_PW = "cisco"

config_builder = ConfigBuilder()

config_builder.switch_to_context(ExecutionContext.ConfigureTerminal)

hostname("R1")
service_enable(ServiceType.PasswordEncryption)
enable_secret(ENABLE_PW)
banner(BannerType.Motd, "Pas de betises")

with config_builder.line(LineType.Console, CONSOLE_LINE_START):
    password(CONSOLE_PW)
    line_login()

with config_builder.line(LineType.Aux, AUX_LINE_START):
    line_exec(no=True)

with config_builder.interface("G0/0"):
    speed(EthernetSpeedMode.Auto)
    ip_address(IPv4Address("192.168.0.36"),
        IPv4Address("255.255.255.0"))
    
    ip_address(no=True)

ip_default_gateway(IPv4Address("192.168.0.1"))

banner(BannerType.Motd, no=True)

ip_route(IPv4Address("0.0.0.0"), IPv4Address("0.0.0.0"), IPv4Address("192.168.0.1"))

user("user", "password")
ip_domain_name(no=True)

with config_builder.lines(LineType.Vty, VTY_LINE_START, VTY_LINE_END):
    transport_input([LineTransportInput.SSH, LineTransportInput.Telnet])

config_builder.switch_to_context(ExecutionContext.Privileged)
save_running_config()

config_builder.print()
