from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAnalyticsWonLostMetrics(SdkBaseModel):
    """Describes opportunity wins vs losses."""

    status: Optional[str] = UNSET
    revenue: Optional[float] = UNSET
    count: Optional[int] = UNSET
    revenue_percent: Optional[int] = Field(default=UNSET, alias="revenuePercent")
    count_percent: Optional[int] = Field(default=UNSET, alias="countPercent")


class ActWebApiModelsAnalyticsWonLostMetricsDict(TypedDict):
    status: NotRequired[str]
    revenue: NotRequired[float]
    count: NotRequired[int]
    revenue_percent: NotRequired[int]
    count_percent: NotRequired[int]
