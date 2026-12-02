from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAnalyticsForecastByProduct(SdkBaseModel):
    """Sales revenue or revenues is income received from selling goods or services over a period of time."""

    product_id: Optional[str] = Field(default=UNSET, alias="productId")
    """Unique identifier for the product."""

    product_name: Optional[str] = Field(default=UNSET, alias="productName")
    """Defines a unique name for the product."""

    total_value: Optional[float] = Field(default=UNSET, alias="totalValue")
    """The total product amount."""

    weighted_value: Optional[float] = Field(default=UNSET, alias="weightedValue")
    opp_count: Optional[int] = Field(default=UNSET, alias="oppCount")
    total_value_percent: Optional[float] = Field(default=UNSET, alias="totalValuePercent")
    weighted_value_percent: Optional[float] = Field(default=UNSET, alias="weightedValuePercent")
    count_percent: Optional[float] = Field(default=UNSET, alias="countPercent")


class ActWebApiModelsAnalyticsForecastByProductDict(TypedDict):
    product_id: NotRequired[str]
    product_name: NotRequired[str]
    total_value: NotRequired[float]
    weighted_value: NotRequired[float]
    opp_count: NotRequired[int]
    total_value_percent: NotRequired[float]
    weighted_value_percent: NotRequired[float]
    count_percent: NotRequired[float]
