from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DayType(str, Enum):
    """Describing the day-portion of the recurrence pattern."""

    NONE = "None"
    NUMBERED = "Numbered"
    NAMED = "Named"
    TYPED = "Typed"

    __str__ = str.__str__


DayTypeOrStr: TypeAlias = Annotated[DayType | str, open_enum_validator(DayType)]
