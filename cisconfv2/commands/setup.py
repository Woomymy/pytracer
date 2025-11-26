from cisconfv2.Enums import ExecutionContext, ServiceType, BannerType
from cisconfv2.typing import HostnameString, NonEmptyString
from cisconfv2 import InvalidConfigException, Command

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def hostname(b, hostname: HostnameString) -> str:
    return f"hostname {hostname}"

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def service_enable(b, servicetype: ServiceType, options: NonEmptyString | None = None):
    if servicetype == ServiceType.Timestamps and options is None:
        raise InvalidConfigException("Timestamps service config needs an option")

    if options != None:
        return f"service {servicetype.value} {options}"
    else:
        return f"service {servicetype.value}"

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def enable_secret(b, secret: NonEmptyString) -> str:
    return f"enable secret {secret}"

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def no_ip_domain_lookup(b) -> str:
    return f"no ip domain-lookup"


@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def banner(b, bannertype: BannerType, message: NonEmptyString) -> str:
    return f"banner {bannertype.value} \"{message}\""
