from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAnalyticsPeriodicRevenueAndCost(SdkBaseModel):
    """Sales revenue or revenues is income received from selling goods or services over a period of time."""

    time_period: Optional[str] = Field(default=UNSET, alias="timePeriod")
    """The name of a specific time interval."""

    alternate_text: Optional[str] = Field(default=UNSET, alias="alternateText")
    revenue: Optional[float] = UNSET
    """The income generated from sale of goods or services, or any other use of capital or assets, associated with the
    main operations of an organization before any costs or expenses are deducted."""

    cost: Optional[float] = UNSET
    """An amount that has to be paid or given up in order to get something."""

    opp_count: Optional[int] = Field(default=UNSET, alias="oppCount")
    """Total count of opportunity produces assicated with the revenue."""


class ActWebApiModelsAnalyticsPeriodicRevenueAndCostDict(TypedDict):
    time_period: NotRequired[str]
    alternate_text: NotRequired[str]
    revenue: NotRequired[float]
    cost: NotRequired[float]
    opp_count: NotRequired[int]
