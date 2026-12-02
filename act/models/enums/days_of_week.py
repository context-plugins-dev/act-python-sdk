from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DaysOfWeek(str, Enum):
    SUNDAY = "Sunday"
    MONDAY = "Monday"
    TUESDAY = "Tuesday"
    WEDNESDAY = "Wednesday"
    THURSDAY = "Thursday"
    FRIDAY = "Friday"
    SATURDAY = "Saturday"

    __str__ = str.__str__


DaysOfWeekOrStr: TypeAlias = Annotated[DaysOfWeek | str, open_enum_validator(DaysOfWeek)]
