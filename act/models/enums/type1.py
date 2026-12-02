from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Type1(str, Enum):
    """The type of accessor (User = 1 or Team = 2)"""

    UNKNOWN = "Unknown"
    USER = "User"
    TEAM = "Team"
    RESOURCE = "Resource"

    __str__ = str.__str__


Type1OrStr: TypeAlias = Annotated[Type1 | str, open_enum_validator(Type1)]
