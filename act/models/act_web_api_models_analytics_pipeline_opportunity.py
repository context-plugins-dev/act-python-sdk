from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsAnalyticsPipelineOpportunity(SdkBaseModel):
    """Opportunity currently being worked."""

    id: Optional[str] = UNSET
    """A unique identifier that represents an opportunity in the pipeline."""

    name: Optional[str] = UNSET
    """The name of the opportunity"""

    contact_name: Optional[str] = Field(default=UNSET, alias="contactName")
    """The name of the contact."""

    company_name: Optional[str] = Field(default=UNSET, alias="companyName")
    """The name of the company"""

    stage_id: Optional[str] = Field(default=UNSET, alias="stageId")
    """A unique identifier that represents the stage of the opportunity."""

    stage_name: Optional[str] = Field(default=UNSET, alias="stageName")
    """The name of the stage that the opportunity is in."""

    est_close_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="estCloseDate")
    """The date the opportunity is expected to be closed."""

    total_value: Optional[float] = Field(default=UNSET, alias="totalValue")
    """The total cost of the product or services."""

    weighted_value: Optional[float] = Field(default=UNSET, alias="weightedValue")
    """The weight of the product."""

    contact_count: Optional[int] = Field(default=UNSET, alias="contactCount")
    """The number of contacts"""

    probability_pct: Optional[int] = Field(default=UNSET, alias="probabilityPct")
    """Probability of successfully winning the sale"""


class ActWebApiModelsAnalyticsPipelineOpportunityDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    contact_name: NotRequired[str]
    company_name: NotRequired[str]
    stage_id: NotRequired[str]
    stage_name: NotRequired[str]
    est_close_date: NotRequired[RFC3339DateTime]
    total_value: NotRequired[float]
    weighted_value: NotRequired[float]
    contact_count: NotRequired[int]
    probability_pct: NotRequired[int]
