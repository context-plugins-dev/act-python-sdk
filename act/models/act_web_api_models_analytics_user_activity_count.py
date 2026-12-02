from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAnalyticsUserActivityCount(SdkBaseModel):
    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    user_name: Optional[str] = Field(default=UNSET, alias="userName")
    activity_count: Optional[int] = Field(default=UNSET, alias="activityCount")


class ActWebApiModelsAnalyticsUserActivityCountDict(TypedDict):
    user_id: NotRequired[str]
    user_name: NotRequired[str]
    activity_count: NotRequired[int]
