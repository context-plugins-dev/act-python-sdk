from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsAnalyticsUserActivityDetail(SdkBaseModel):
    activity_id: Optional[str] = Field(default=UNSET, alias="activityId")
    regarding: Optional[str] = UNSET
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    type_: Optional[str] = Field(default=UNSET, alias="type")
    user_name: Optional[str] = Field(default=UNSET, alias="userName")
    contact_name: Optional[str] = Field(default=UNSET, alias="contactName")
    location: Optional[str] = UNSET


class ActWebApiModelsAnalyticsUserActivityDetailDict(TypedDict):
    activity_id: NotRequired[str]
    regarding: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    type_: NotRequired[str]
    user_name: NotRequired[str]
    contact_name: NotRequired[str]
    location: NotRequired[str]
