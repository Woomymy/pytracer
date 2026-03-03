from pytracer.enums import ExecutionContext, ServiceType, BannerType, ConfigurationMode
from pytracer.exceptions import InvalidConfigException
from pytracer.typing import HostnameString, NonEmptyString, OptionalIfNo
from pytracer.util import no_if
from pytracer import Command

from ipaddress import IPv4Address

@Command(
    ctxs = [ctx for ctx in ExecutionContext],
    cfg_modes=[mode for mode in ConfigurationMode] + [None])
def raw(b, command: str) -> str:
    return command

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def hostname(b, name: OptionalIfNo[HostnameString] = None, *, no: bool = False) -> str:
    return no_if(no, "hostname", name)

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def service_enable(b, servicetype: ServiceType, options: NonEmptyString | None = None, *, no: bool = False):
    if servicetype == ServiceType.Timestamps and options is None:
        raise InvalidConfigException("Timestamps service config needs an option")

    if options != None and not no:
        return f"service {servicetype} {options}"
    else:
        return no_if(no, f"service {servicetype}")

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def enable_secret(b, secret: OptionalIfNo[NonEmptyString], *, no: bool = False) -> str:
    return no_if(no, f"enable secret", secret)

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def ip_domain_lookup(b, *, no: bool = False) -> str:
    return no_if(no, "ip domain-lookup")

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def banner(b, bannertype: BannerType, message: OptionalIfNo[NonEmptyString] = None, *, no: bool = False) -> str:
    return no_if(no, f"banner {bannertype}", message)

@Command(ctxs=[ExecutionContext.Privileged])
def save_running_config(b) -> str:
    b._conf_add("copy running-config startup-config")
    return ""

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def ip_default_gateway(b, gateway: OptionalIfNo[IPv4Address], *, no: bool = False):
    return no_if(no, "ip default-gateway", str(gateway))

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def user(b, username: str, secret: OptionalIfNo[NonEmptyString] = None, *, no: bool = False):
    return no_if(no, f"user {username}", f"secret {secret}")

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def ip_domain_name(b, name: OptionalIfNo[NonEmptyString] = None, *, no: bool = False):
    return no_if(no, f"ip domain-name", name)

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def crypto_key_gen_rsa(b, modulus: int = 4096):
    return f"crypto key generate rsa general-keys modulus {modulus}"
