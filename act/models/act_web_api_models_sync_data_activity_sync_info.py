from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsSyncDataActivitySyncInfo(SdkBaseModel):
    """Activty sync info"""

    activity_id: Optional[str] = Field(default=UNSET, alias="activityId")
    """Activity identifier."""

    external_id: Optional[str] = Field(default=UNSET, alias="externalId")
    """External id"""

    calendar_uid: Optional[str] = Field(default=UNSET, alias="calendarUid")
    """Calendar Uid"""


class ActWebApiModelsSyncDataActivitySyncInfoDict(TypedDict):
    activity_id: NotRequired[str]
    external_id: NotRequired[str]
    calendar_uid: NotRequired[str]
