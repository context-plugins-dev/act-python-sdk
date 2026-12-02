from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAnalyticsForecastByRep(SdkBaseModel):
    """Sales revenue or revenues is income received from selling goods or services over a period of time."""

    sales_rep: Optional[str] = Field(default=UNSET, alias="salesRep")
    """The name of the sales rep."""

    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """Unique identifier for the user."""

    total_value: Optional[float] = Field(default=UNSET, alias="totalValue")
    """The total product amount."""

    weighted_value: Optional[float] = Field(default=UNSET, alias="weightedValue")
    opp_count: Optional[int] = Field(default=UNSET, alias="oppCount")
    total_value_percent: Optional[float] = Field(default=UNSET, alias="totalValuePercent")
    weighted_value_percent: Optional[float] = Field(default=UNSET, alias="weightedValuePercent")
    count_percent: Optional[float] = Field(default=UNSET, alias="countPercent")


class ActWebApiModelsAnalyticsForecastByRepDict(TypedDict):
    sales_rep: NotRequired[str]
    user_id: NotRequired[str]
    total_value: NotRequired[float]
    weighted_value: NotRequired[float]
    opp_count: NotRequired[int]
    total_value_percent: NotRequired[float]
    weighted_value_percent: NotRequired[float]
    count_percent: NotRequired[float]
