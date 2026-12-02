from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.firs_day_of_week import FirsDayOfWeekOrStr
from .enums.firs_day_of_work_week import FirsDayOfWorkWeekOrStr


class ActWebApiModelsCalendarCalendarPreferences(SdkBaseModel):
    firs_day_of_work_week: Optional[FirsDayOfWorkWeekOrStr] = Field(default=UNSET, alias="firsDayOfWorkWeek")
    number_of_work_week_days: Optional[int] = Field(default=UNSET, alias="numberOfWorkWeekDays")
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    end_tme: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTme")
    daily_calendar_increment: Optional[int] = Field(default=UNSET, alias="dailyCalendarIncrement")
    work_week_calendar_increment: Optional[int] = Field(default=UNSET, alias="workWeekCalendarIncrement")
    firs_day_of_week: Optional[FirsDayOfWeekOrStr] = Field(default=UNSET, alias="firsDayOfWeek")
    first_week_of_year_month: Optional[int] = Field(default=UNSET, alias="firstWeekOfYearMonth")
    first_week_of_year_day: Optional[int] = Field(default=UNSET, alias="firstWeekOfYearDay")
    calendar_show_on: Optional[str] = Field(default=UNSET, alias="calendarShowOn")
    enable_popups_for: Optional[str] = Field(default=UNSET, alias="enablePopupsFor")
    activity_duration_banner: Optional[int] = Field(default=UNSET, alias="activityDurationBanner")
    display_events: Optional[bool] = Field(default=UNSET, alias="displayEvents")


class ActWebApiModelsCalendarCalendarPreferencesDict(TypedDict):
    firs_day_of_work_week: NotRequired[FirsDayOfWorkWeekOrStr]
    number_of_work_week_days: NotRequired[int]
    start_time: NotRequired[RFC3339DateTime]
    end_tme: NotRequired[RFC3339DateTime]
    daily_calendar_increment: NotRequired[int]
    work_week_calendar_increment: NotRequired[int]
    firs_day_of_week: NotRequired[FirsDayOfWeekOrStr]
    first_week_of_year_month: NotRequired[int]
    first_week_of_year_day: NotRequired[int]
    calendar_show_on: NotRequired[str]
    enable_popups_for: NotRequired[str]
    activity_duration_banner: NotRequired[int]
    display_events: NotRequired[bool]
