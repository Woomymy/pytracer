from typing_extensions import TypeAliasType
from typing import Annotated, Optional, TypeVar
from pydantic import StringConstraints

PasswordString = TypeAliasType('PasswordString', Annotated[str, StringConstraints(min_length=1, max_length=64)])
HostnameString = TypeAliasType('HostnameString', Annotated[str, StringConstraints(min_length=1, max_length=63)])
NonEmptyString = TypeAliasType('NonEmptyString', Annotated[str, StringConstraints(min_length=1)])

T = TypeVar("T")
OptionalForNo = Optional[T]
