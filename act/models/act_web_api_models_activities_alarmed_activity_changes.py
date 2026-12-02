from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_activities_alarmed_activity import (
    ActWebApiModelsActivitiesAlarmedActivity,
    ActWebApiModelsActivitiesAlarmedActivityDict,
)


class ActWebApiModelsActivitiesAlarmedActivityChanges(SdkBaseModel):
    """Represents the result of a poll for alarm updates: activities whose alarm state
                has changed since the client last checked."""

    deleted_ids: Optional[list[str]] = Field(default=UNSET, alias="deletedIds")
    """Activity IDs from the client's tracked set that are no longer alarmed
                (cleared, snoozed past expiry, or deleted)."""

    alarms: Optional[list[ActWebApiModelsActivitiesAlarmedActivity]] = UNSET
    """The current state of alarmed activities matching the requested IDs."""


class ActWebApiModelsActivitiesAlarmedActivityChangesDict(TypedDict):
    deleted_ids: NotRequired[list[str]]
    alarms: NotRequired[list[ActWebApiModelsActivitiesAlarmedActivityDict]]
