from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_analytics_email_action import (
    ActWebApiModelsAnalyticsEmailAction,
    ActWebApiModelsAnalyticsEmailActionDict,
)


class ActWebApiModelsAnalyticsEmarketingHistory(SdkBaseModel):
    """Describes historical e-marketing information."""

    sends: Optional[int] = UNSET
    """Gets the total number of e-marketing emails sent."""

    email_actions: Optional[list[ActWebApiModelsAnalyticsEmailAction]] = Field(default=UNSET, alias="emailActions")
    """Describes information about e-marketing email actions"""


class ActWebApiModelsAnalyticsEmarketingHistoryDict(TypedDict):
    sends: NotRequired[int]
    email_actions: NotRequired[list[ActWebApiModelsAnalyticsEmailActionDict]]
