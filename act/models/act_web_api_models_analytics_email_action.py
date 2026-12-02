from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAnalyticsEmailAction(SdkBaseModel):
    """Describes information about e-marketing email actions"""

    action: Optional[str] = UNSET
    """Gets the e-marketing action."""

    count: Optional[int] = UNSET
    """Gets the total number of actions related to the number of e-marketing emails sent."""

    percent: Optional[int] = UNSET
    """Gets the percentage of actions to sent e-marketing emails."""


class ActWebApiModelsAnalyticsEmailActionDict(TypedDict):
    action: NotRequired[str]
    count: NotRequired[int]
    percent: NotRequired[int]
