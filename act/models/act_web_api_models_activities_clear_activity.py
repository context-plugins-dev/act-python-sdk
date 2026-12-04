from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .act_web_api_models_attachments_attachment_variant_evjgva import (
    ActWebApiModelsAttachmentsAttachmentVariantEvjgva,
    ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict,
)
from .act_web_api_models_histories_history_type_act_web_api_models_activities_clear_activity import (
    ActWebApiModelsHistoriesHistoryTypeActWebApiModelsActivitiesClearActivity,
    ActWebApiModelsHistoriesHistoryTypeActWebApiModelsActivitiesClearActivityDict,
)


class ActWebApiModelsActivitiesClearActivity(SdkBaseModel):
    """Creates a history when clearing an activity"""

    history_type: Optional[ActWebApiModelsHistoriesHistoryTypeActWebApiModelsActivitiesClearActivity] = Field(
        default=UNSET, alias="historyType"
    )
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

    attachment: Optional[ActWebApiModelsAttachmentsAttachmentVariantEvjgva] = UNSET
    """Gets the attachment referenced by this note."""


class ActWebApiModelsActivitiesClearActivityDict(TypedDict):
    history_type: NotRequired[ActWebApiModelsHistoriesHistoryTypeActWebApiModelsActivitiesClearActivityDict]
    start_time: RFC3339DateTime
    end_time: RFC3339DateTime
    include_details_to_history: NotRequired[bool]
    details: NotRequired[str]
    subject: NotRequired[str]
    is_private: NotRequired[bool]
    attachment: NotRequired[ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict]
