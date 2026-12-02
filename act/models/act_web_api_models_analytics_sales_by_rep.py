from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAnalyticsSalesByRep(SdkBaseModel):
    sales_rep: Optional[str] = Field(default=UNSET, alias="salesRep")
    revenue: Optional[float] = UNSET
    opp_count: Optional[int] = Field(default=UNSET, alias="oppCount")
    revenue_percent: Optional[int] = Field(default=UNSET, alias="revenuePercent")
    count_percent: Optional[int] = Field(default=UNSET, alias="countPercent")


class ActWebApiModelsAnalyticsSalesByRepDict(TypedDict):
    sales_rep: NotRequired[str]
    revenue: NotRequired[float]
    opp_count: NotRequired[int]
    revenue_percent: NotRequired[int]
    count_percent: NotRequired[int]
