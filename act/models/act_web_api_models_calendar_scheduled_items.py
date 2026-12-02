from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.record_type import RecordTypeOrStr


class ActWebApiModelsCalendarScheduledItems(SdkBaseModel):
    id: Optional[str] = UNSET
    record_type: Optional[RecordTypeOrStr] = Field(default=UNSET, alias="recordType")
    title: Optional[str] = UNSET
    duration: Optional[float] = UNSET
    duration_display: Optional[str] = Field(default=UNSET, alias="durationDisplay")
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    details: Optional[str] = UNSET
    is_private: Optional[bool] = Field(default=UNSET, alias="isPrivate")


class ActWebApiModelsCalendarScheduledItemsDict(TypedDict):
    id: NotRequired[str]
    record_type: NotRequired[RecordTypeOrStr]
    title: NotRequired[str]
    duration: NotRequired[float]
    duration_display: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    details: NotRequired[str]
    is_private: NotRequired[bool]
