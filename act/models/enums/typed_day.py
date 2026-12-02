from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypedDay(str, Enum):
    """Describing the TypedDay (Day, WeekDay or Weekend Day) for the recurrence pattern when DayType is "Typed"."""

    NONE = "None"
    DAY = "Day"
    WEEKDAY = "Weekday"
    WEEKEND_DAY = "WeekendDay"

    __str__ = str.__str__


TypedDayOrStr: TypeAlias = Annotated[TypedDay | str, open_enum_validator(TypedDay)]
