from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsAnalyticsForecastByRepDetail(SdkBaseModel):
    opp_name: Optional[str] = Field(default=UNSET, alias="oppName")
    rep_name: Optional[str] = Field(default=UNSET, alias="repName")
    probability_pct: Optional[int] = Field(default=UNSET, alias="probabilityPct")
    status: Optional[str] = UNSET
    weighted_value: Optional[float] = Field(default=UNSET, alias="weightedValue")
    est_close_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="estCloseDate")


class ActWebApiModelsAnalyticsForecastByRepDetailDict(TypedDict):
    opp_name: NotRequired[str]
    rep_name: NotRequired[str]
    probability_pct: NotRequired[int]
    status: NotRequired[str]
    weighted_value: NotRequired[float]
    est_close_date: NotRequired[RFC3339DateTime]
