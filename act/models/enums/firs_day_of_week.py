from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FirsDayOfWeek(str, Enum):
    SUNDAY = "Sunday"
    MONDAY = "Monday"
    TUESDAY = "Tuesday"
    WEDNESDAY = "Wednesday"
    THURSDAY = "Thursday"
    FRIDAY = "Friday"
    SATURDAY = "Saturday"

    __str__ = str.__str__


FirsDayOfWeekOrStr: TypeAlias = Annotated[FirsDayOfWeek | str, open_enum_validator(FirsDayOfWeek)]
