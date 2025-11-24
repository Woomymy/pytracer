# Configuration initiale d'un routeur

from cisconf import *

HOSTNAME = "R2"
ENABLE_PW = "class"
CONSOLE_PW = "cisco"

set_mode(ExecutionMode.Configure_Term)

hostname(HOSTNAME)
enable_password_encryption()
enable_secret(ENABLE_PW)
no_ip_domain_lookup()

banner(Banners.Motd, "Pas de betises")

with line(Lines.Console, CONSOLE_LINE_START):
    set_password(CONSOLE_PW)
    require_login()

with line(Lines.Aux, AUX_LINE_START):
    no_exec()

with lines(Lines.Vty, VTY_LINE_START, VTY_LINE_END):
    set_password(CONSOLE_PW)
    require_login()

raw_command("end")
save_running_config()

print_config()
