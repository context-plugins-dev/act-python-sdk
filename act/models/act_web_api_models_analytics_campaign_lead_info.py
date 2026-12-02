from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAnalyticsCampaignLeadInfo(SdkBaseModel):
    """A Breakdown of opportunities within a campaign (# of opportunities, total and weighted values)."""

    campaign_id: Optional[str] = Field(default=UNSET, alias="campaignId")
    campaign_name: Optional[str] = Field(default=UNSET, alias="campaignName")
    lead_count: Optional[int] = Field(default=UNSET, alias="leadCount")
    total_value: Optional[float] = Field(default=UNSET, alias="totalValue")
    weighted_value: Optional[float] = Field(default=UNSET, alias="weightedValue")


class ActWebApiModelsAnalyticsCampaignLeadInfoDict(TypedDict):
    campaign_id: NotRequired[str]
    campaign_name: NotRequired[str]
    lead_count: NotRequired[int]
    total_value: NotRequired[float]
    weighted_value: NotRequired[float]
