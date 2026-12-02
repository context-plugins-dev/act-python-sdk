from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsTasksSnoozeAlarmsRequest(SdkBaseModel):
    """Request model for snoozing one or more activity alarms."""

    activity_ids: Optional[list[str]] = Field(default=UNSET, alias="activityIds")
    """The ActivityID values of the activities whose alarms should be snoozed.
                Corresponds to the ActivityID field returned by the alarm endpoints."""

    snooze_minutes: Optional[int] = Field(default=UNSET, alias="snoozeMinutes")
    """The number of minutes to snooze the alarms for."""


class ActWebApiModelsTasksSnoozeAlarmsRequestDict(TypedDict):
    activity_ids: NotRequired[list[str]]
    snooze_minutes: NotRequired[int]
