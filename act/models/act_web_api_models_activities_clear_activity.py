from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .act_web_api_models_attachments_attachment1_act_web_api_tasks_api import (
    ActWebApiModelsAttachmentsAttachment1ActWebApiTasksApi,
    ActWebApiModelsAttachmentsAttachment1ActWebApiTasksApiDict,
)
from .act_web_api_models_histories_history_type1 import (
    ActWebApiModelsHistoriesHistoryType1,
    ActWebApiModelsHistoriesHistoryType1Dict,
)


class ActWebApiModelsActivitiesClearActivity(SdkBaseModel):
    """Creates a history when clearing an activity"""

    history_type: Optional[ActWebApiModelsHistoriesHistoryType1] = Field(default=UNSET, alias="historyType")
    """Provides information about the history event."""

    start_time: RFC3339DateTime = Field(alias="startTime")
    """The time the activity is to begin."""

    end_time: RFC3339DateTime = Field(alias="endTime")
    """The time the activity is to end."""

    include_details_to_history: Optional[bool] = Field(default=UNSET, alias="includeDetailsToHistory")
    """Indicates that shared history includes details."""

    details: Optional[str] = UNSET
    """Additional detailed information about the activity."""

    subject: Optional[str] = UNSET
    """A description of the action to be completed."""

    is_private: Optional[bool] = Field(default=UNSET, alias="isPrivate")
    """Indicates elevated security that only the creator/owner has access to this activity."""

    attachment: Optional[ActWebApiModelsAttachmentsAttachment1ActWebApiTasksApi] = UNSET
    """Gets the attachment referenced by this note."""


class ActWebApiModelsActivitiesClearActivityDict(TypedDict):
    history_type: NotRequired[ActWebApiModelsHistoriesHistoryType1Dict]
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    include_details_to_history: NotRequired[bool]
    details: NotRequired[str]
    subject: NotRequired[str]
    is_private: NotRequired[bool]
    attachment: NotRequired[ActWebApiModelsAttachmentsAttachment1ActWebApiTasksApiDict]
