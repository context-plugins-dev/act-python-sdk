from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_calendar_scheduled_items import (
    ActWebApiModelsCalendarScheduledItems,
    ActWebApiModelsCalendarScheduledItemsDict,
)


class ActWebApiModelsCalendarSchedule(SdkBaseModel):
    date: Optional[str] = UNSET
    total: Optional[int] = UNSET
    total_activities: Optional[int] = Field(default=UNSET, alias="totalActivities")
    total_histories: Optional[int] = Field(default=UNSET, alias="totalHistories")
    items: Optional[list[ActWebApiModelsCalendarScheduledItems]] = UNSET


class ActWebApiModelsCalendarScheduleDict(TypedDict):
    date: NotRequired[str]
    total: NotRequired[int]
    total_activities: NotRequired[int]
    total_histories: NotRequired[int]
    items: NotRequired[list[ActWebApiModelsCalendarScheduledItemsDict]]
