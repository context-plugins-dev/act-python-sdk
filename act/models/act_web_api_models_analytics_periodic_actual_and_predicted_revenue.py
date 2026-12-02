from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAnalyticsPeriodicActualAndPredictedRevenue(SdkBaseModel):
    """This model describes actual revenue vs. potential revenue vs. projected (weighted) revenue for a given time
    period. Projected values
                are available for future time periods and describe the weighted total value of open activities.
                Potential is the total value
                of all active opportunities for the time period"""

    time_period: Optional[str] = Field(default=UNSET, alias="timePeriod")
    """The name of a specific time interval"""

    actual: Optional[float] = UNSET
    """The actual revenue with the time period."""

    potential: Optional[float] = UNSET
    """The total value of all active opportunities for the time period."""

    projected: Optional[float] = UNSET
    """The projected weighted revenue for a given time period."""


class ActWebApiModelsAnalyticsPeriodicActualAndPredictedRevenueDict(TypedDict):
    time_period: NotRequired[str]
    actual: NotRequired[float]
    potential: NotRequired[float]
    projected: NotRequired[float]
