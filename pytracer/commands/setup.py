from pytracer.enums import ServiceType, BannerType
from pytracer.exceptions import InvalidConfigException
from pytracer.typing import HostnameString, NonEmptyString, OptionalIfNo
from pytracer.util import no_if
from pytracer import UniversalCommand, ConfigureTerminalCommand, PrivilegedCommand

from ipaddress import IPv4Address

@UniversalCommand()
def raw(command: str) -> str:
    return command

@ConfigureTerminalCommand()
def hostname(name: OptionalIfNo[HostnameString] = None, *, no: bool = False) -> str:
    return no_if(no, "hostname", name)

@ConfigureTerminalCommand()
def service_enable(servicetype: ServiceType, options: NonEmptyString | None = None, *, no: bool = False):
    if servicetype == ServiceType.Timestamps and options is None:
        raise InvalidConfigException("Timestamps service config needs an option")

    if options != None and not no:
        return f"service {servicetype} {options}"
    else:
        return no_if(no, f"service {servicetype}")

@ConfigureTerminalCommand()
def enable_secret(secret: OptionalIfNo[NonEmptyString], *, no: bool = False) -> str:
    return no_if(no, f"enable secret", secret)

@ConfigureTerminalCommand()
def ip_domain_lookup(*, no: bool = False) -> str:
    return no_if(no, "ip domain-lookup")

@ConfigureTerminalCommand()
def banner(bannertype: BannerType, message: OptionalIfNo[NonEmptyString] = None, *, no: bool = False) -> str:
    return no_if(no, f"banner {bannertype}", message)

@PrivilegedCommand()
def save_running_config() -> list[str]:
    return ["copy running-config startup-config", ""]

@ConfigureTerminalCommand()
def ip_default_gateway(gateway: OptionalIfNo[IPv4Address], *, no: bool = False):
    return no_if(no, "ip default-gateway", str(gateway))

@ConfigureTerminalCommand()
def user(username: str, secret: OptionalIfNo[NonEmptyString] = None, *, no: bool = False):
    return no_if(no, f"user {username}", f"secret {secret}")

@ConfigureTerminalCommand()
def ip_domain_name(name: OptionalIfNo[NonEmptyString] = None, *, no: bool = False):
    return no_if(no, f"ip domain-name", name)

@ConfigureTerminalCommand()
def ip_ssh_version_2():
    return "ip ssh version 2"

@ConfigureTerminalCommand()
def crypto_key_gen_rsa(modulus: int = 4096):
    return f"crypto key generate rsa general-keys modulus {modulus}"
