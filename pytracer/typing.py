"""
Alias types and utility functions for working with types
"""

from ipaddress import IPv4Address, IPv6Address
from typing import Annotated, Optional, TypeVar, Callable, get_origin, get_args, TypeAliasType

from pydantic import StringConstraints, TypeAdapter

PasswordString = Annotated[str, StringConstraints(min_length=1, max_length=64)]
HostnameString = Annotated[str, StringConstraints(min_length=1, max_length=63)]
NonEmptyString = Annotated[str, StringConstraints(min_length=1)]

T = TypeVar("T")
type OptionalIfNo[T] = Optional[T]

IPAddress = IPv4Address | IPv6Address

def validate_nocall(func: Callable, **kwargs):
    """
    Calls pydantic validation but doesn't call the function
    """
    for k, v in kwargs.items():
        if k in func.__annotations__:
            TypeAdapter(func.__annotations__[k]).validate_python(v)

def remove_container_type_if(cond: bool, func: Callable,
                             remove_type: type | TypeAliasType = OptionalIfNo):
    """
    Transforms <remove_type> (OptinalIfNo[T] Option[T], Union[T], ...)
    to T in annotations if condition is met
    """
    if cond:
        # Remove the "remove_type" container to make pydantic ignore None
        for var, annotation in func.__annotations__.items():
            if get_origin(annotation) is remove_type:
                # OptionalIfNo[str] -> str
                func.__annotations__[var] = get_args(annotation)[0]
