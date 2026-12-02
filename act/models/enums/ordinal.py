from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Ordinal(str, Enum):
    """Describes recurrence in relative terms for certain recurrence patterns (i.e. First, Third, Last) ."""

    NONE = "None"
    FIRST = "First"
    SECOND = "Second"
    THIRD = "Third"
    FOURTH = "Fourth"
    LAST = "Last"

    __str__ = str.__str__


OrdinalOrStr: TypeAlias = Annotated[Ordinal | str, open_enum_validator(Ordinal)]
