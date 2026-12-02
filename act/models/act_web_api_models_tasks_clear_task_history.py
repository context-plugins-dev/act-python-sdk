from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsTasksClearTaskHistory(SdkBaseModel):
    """Creates a history when clearing an activity"""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The time the activity is to begin."""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The time the activity is to end."""

    include_details_to_history: Optional[bool] = Field(default=UNSET, alias="includeDetailsToHistory")
    """Indicates that shared history includes details."""

    details: Optional[str] = UNSET
    """Additional detailed information about the activity."""

    subject: Optional[str] = UNSET
    """A description of the action to be completed."""

    is_private: Optional[bool] = Field(default=UNSET, alias="isPrivate")
    """Indicates elevated security that only the creator/owner has access to this activity."""


class ActWebApiModelsTasksClearTaskHistoryDict(TypedDict):
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    include_details_to_history: NotRequired[bool]
    details: NotRequired[str]
    subject: NotRequired[str]
    is_private: NotRequired[bool]
