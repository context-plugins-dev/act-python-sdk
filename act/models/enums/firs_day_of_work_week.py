from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FirsDayOfWorkWeek(str, Enum):
    SUNDAY = "Sunday"
    MONDAY = "Monday"
    TUESDAY = "Tuesday"
    WEDNESDAY = "Wednesday"
    THURSDAY = "Thursday"
    FRIDAY = "Friday"
    SATURDAY = "Saturday"

    __str__ = str.__str__


FirsDayOfWorkWeekOrStr: TypeAlias = Annotated[FirsDayOfWorkWeek | str, open_enum_validator(FirsDayOfWorkWeek)]
