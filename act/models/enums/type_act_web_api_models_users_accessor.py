from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeActWebApiModelsUsersAccessor(str, Enum):
    """The type of accessor (User = 1 or Team = 2)"""

    UNKNOWN = "Unknown"
    USER = "User"
    TEAM = "Team"
    RESOURCE = "Resource"

    __str__ = str.__str__


TypeActWebApiModelsUsersAccessorOrStr: TypeAlias = Annotated[
    TypeActWebApiModelsUsersAccessor | str, open_enum_validator(TypeActWebApiModelsUsersAccessor)
]
