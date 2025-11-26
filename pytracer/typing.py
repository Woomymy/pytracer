from typing_extensions import TypeAliasType
from typing import Annotated, Optional, TypeVar
from pydantic import StringConstraints

PasswordString = Annotated[str, StringConstraints(min_length=1, max_length=64)]
HostnameString = Annotated[str, StringConstraints(min_length=1, max_length=63)]
NonEmptyString = Annotated[str, StringConstraints(min_length=1)]

T = TypeVar("T")
OptionalForNo = Optional[T]
