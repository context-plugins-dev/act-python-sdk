from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsHistoriesHistoryTypeActWebApiModelsActivitiesClearActivity(SdkBaseModel):
    """Provides information about the history event."""

    id: Optional[int] = UNSET
    """This unique identifier (HistoryTypeId) for a given history type."""

    name: Optional[str] = UNSET
    """This defines the type of history event at which it will be known."""

    activity_type_id: Optional[int] = Field(default=UNSET, alias="activityTypeId")
    """This defines the type of activity event at which it will be known."""

    activity_type_name: Optional[str] = Field(default=UNSET, alias="activityTypeName")
    """This defines the type of activity event at which it will be known."""

    description: Optional[str] = UNSET
    """A written representation or account of a history event."""


class ActWebApiModelsHistoriesHistoryTypeActWebApiModelsActivitiesClearActivityDict(TypedDict):
    id: NotRequired[int]
    name: NotRequired[str]
    activity_type_id: NotRequired[int]
    activity_type_name: NotRequired[str]
    description: NotRequired[str]
