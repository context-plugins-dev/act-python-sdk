from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .act_web_api_models_activities_recur_day import (
    ActWebApiModelsActivitiesRecurDay,
    ActWebApiModelsActivitiesRecurDayDict,
)
from .enums.recur_type import RecurTypeOrStr


class ActWebApiModelsActivitiesRecurSpecVariantVdwzqe(SdkBaseModel):
    """The recurrence pattern for the activity."""

    series_start: Optional[RFC3339DateTime] = Field(default=UNSET, alias="seriesStart")
    """Specifying the starting time for a given day."""

    day: Optional[ActWebApiModelsActivitiesRecurDay] = UNSET
    """Specifying the day of a recurrence."""

    series_end: Optional[RFC3339DateTime] = Field(default=UNSET, alias="seriesEnd")
    """Specifying the ending time for a given day."""

    is_endless: Optional[bool] = Field(default=UNSET, alias="isEndless")
    """Flag denoting whether an end date has been specified for the pattern. Note: If false, the following defaults are
    used: For Daily and Weekly: 2 years beyond the start date For Monthly and Yearly: June 6, 2073."""

    month: Optional[int] = UNSET
    """Represents the specific month for certain recurrence patterns"""

    frequency: Optional[int] = UNSET
    """Represents how often for the recurrence patterns"""

    recur_type: Optional[RecurTypeOrStr] = Field(default=UNSET, alias="recurType")
    """Represents a unit of time used to separate recurences (i.e. Daily, Weekly, Monthly, Yearly)."""


class ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict(TypedDict):
    series_start: NotRequired[RFC3339DateTime]
    day: NotRequired[ActWebApiModelsActivitiesRecurDayDict]
    series_end: NotRequired[RFC3339DateTime]
    is_endless: NotRequired[bool]
    month: NotRequired[int]
    frequency: NotRequired[int]
    recur_type: NotRequired[RecurTypeOrStr]
