from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsAnalyticsCampaignResult(SdkBaseModel):
    campaign_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="campaignDate")
    campaign_name: Optional[str] = Field(default=UNSET, alias="campaignName")
    sends: Optional[int] = UNSET
    opens: Optional[int] = UNSET
    clicks: Optional[int] = UNSET
    unique_clicks: Optional[int] = Field(default=UNSET, alias="uniqueClicks")
    unique_sends: Optional[int] = Field(default=UNSET, alias="uniqueSends")


class ActWebApiModelsAnalyticsCampaignResultDict(TypedDict):
    campaign_date: NotRequired[RFC3339DateTime]
    campaign_name: NotRequired[str]
    sends: NotRequired[int]
    opens: NotRequired[int]
    clicks: NotRequired[int]
    unique_clicks: NotRequired[int]
    unique_sends: NotRequired[int]
