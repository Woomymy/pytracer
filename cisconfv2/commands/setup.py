from cisconfv2.enums import ExecutionContext, ServiceType, BannerType
from cisconfv2.exceptions import InvalidConfigException
from cisconfv2.typing import HostnameString, NonEmptyString, OptionalForNo
from cisconfv2.util import no_if
from cisconfv2 import Command

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def hostname(b, hostname: HostnameString) -> str:
    return f"hostname {hostname}"

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def service_enable(b, servicetype: ServiceType, options: NonEmptyString | None = None, *, no: bool = False):
    if servicetype == ServiceType.Timestamps and options is None:
        raise InvalidConfigException("Timestamps service config needs an option")

    if options != None and not no:
        return f"service {servicetype.value} {options}"
    else:
        return no_if(no, f"service {servicetype.value}")

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def enable_secret(b, secret: NonEmptyString) -> str:
    return f"enable secret {secret}"

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def ip_domain_lookup(b, *, no: bool = False) -> str:
    return no_if(no, "ip domain-lookup")

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def banner(b, bannertype: BannerType, message: OptionalForNo[NonEmptyString], *, no: bool = False) -> str:
    return no_if(no, f"banner {bannertype.value}", f"\"{message}\"")

@Command(ctxs=[ExecutionContext.Privileged])
def save_running_config(b) -> str:
    b._conf_add("copy running-config startup-config")
    return ""

