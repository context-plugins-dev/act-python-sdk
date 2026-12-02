from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Restriction(str, Enum):
    ALL = "All"
    FIRST_OCCURRENCE = "FirstOccurrence"
    FIRST_UNCLEARED_OCCURRENCE = "FirstUnclearedOccurrence"

    __str__ = str.__str__


RestrictionOrStr: TypeAlias = Annotated[Restriction | str, open_enum_validator(Restriction)]
