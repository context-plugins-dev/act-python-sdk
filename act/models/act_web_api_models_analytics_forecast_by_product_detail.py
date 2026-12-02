from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsAnalyticsForecastByProductDetail(SdkBaseModel):
    opp_name: Optional[str] = Field(default=UNSET, alias="oppName")
    product_name: Optional[str] = Field(default=UNSET, alias="productName")
    probability_pct: Optional[int] = Field(default=UNSET, alias="probabilityPct")
    status: Optional[str] = UNSET
    product_weighted_value: Optional[float] = Field(default=UNSET, alias="productWeightedValue")
    est_close_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="estCloseDate")


class ActWebApiModelsAnalyticsForecastByProductDetailDict(TypedDict):
    opp_name: NotRequired[str]
    product_name: NotRequired[str]
    probability_pct: NotRequired[int]
    status: NotRequired[str]
    product_weighted_value: NotRequired[float]
    est_close_date: NotRequired[RFC3339DateTime]
