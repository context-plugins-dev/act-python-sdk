from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsTasksAlarmRequest(SdkBaseModel):
    """Request model for alarm operations that act on one or more activities."""

    activity_ids: Optional[list[str]] = Field(default=UNSET, alias="activityIds")
    """The ActivityID values of the activities to act on.
                Corresponds to the ActivityID field returned by the alarm endpoints."""


class ActWebApiModelsTasksAlarmRequestDict(TypedDict):
    activity_ids: NotRequired[list[str]]
