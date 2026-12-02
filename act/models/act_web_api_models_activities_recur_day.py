from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.day_type import DayTypeOrStr
from .enums.days_of_week import DaysOfWeekOrStr
from .enums.ordinal import OrdinalOrStr
from .enums.typed_day import TypedDayOrStr


class ActWebApiModelsActivitiesRecurDay(SdkBaseModel):
    """Specifying the day of a recurrence."""

    day_as_int: Optional[int] = Field(default=UNSET, alias="dayAsInt")
    """An integer representation of the day of the week portion of a recurrence pattern."""

    days_of_week: Optional[list[DaysOfWeekOrStr]] = Field(default=UNSET, alias="daysOfWeek")
    """Representation of the day of the week portion of a recurrence pattern."""

    typed_day: Optional[TypedDayOrStr] = Field(default=UNSET, alias="typedDay")
    """Describing the TypedDay (Day, WeekDay or Weekend Day) for the recurrence pattern when DayType is "Typed"."""

    day_type: Optional[DayTypeOrStr] = Field(default=UNSET, alias="dayType")
    """Describing the day-portion of the recurrence pattern."""

    ordinal: Optional[OrdinalOrStr] = UNSET
    """Describes recurrence in relative terms for certain recurrence patterns (i.e. First, Third, Last) ."""


class ActWebApiModelsActivitiesRecurDayDict(TypedDict):
    day_as_int: NotRequired[int]
    days_of_week: NotRequired[list[DaysOfWeekOrStr]]
    typed_day: NotRequired[TypedDayOrStr]
    day_type: NotRequired[DayTypeOrStr]
    ordinal: NotRequired[OrdinalOrStr]
