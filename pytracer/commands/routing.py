from pytracer.typing import IPAddress
from pytracer.util import format_optionals_in_order, no_if
from pytracer import Command, ExecutionContext
from typing import Optional

@Command(ctxs=[ExecutionContext.ConfigureTerminal])
def ip_route(b, prefix: IPAddress, mask: IPAddress, hop_ip: IPAddress, distance: Optional[int] = None, tag: Optional[str] = None, permanent: bool = False, *, no: bool = False):
    params = format_optionals_in_order([distance, tag, "permanent" if permanent else None], "ip route")

    return no_if(no, f"ip route {prefix} {mask} {hop_ip}", params)
