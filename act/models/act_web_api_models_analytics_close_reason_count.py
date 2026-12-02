from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAnalyticsCloseReasonCount(SdkBaseModel):
    """Totals the number of closed reasons."""

    reason: Optional[str] = UNSET
    count: Optional[int] = UNSET


class ActWebApiModelsAnalyticsCloseReasonCountDict(TypedDict):
    reason: NotRequired[str]
    count: NotRequired[int]
