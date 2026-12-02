from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsAnalyticsCampaignInfo(SdkBaseModel):
    campaign_id: Optional[str] = Field(default=UNSET, alias="campaignId")
    campaign_name: Optional[str] = Field(default=UNSET, alias="campaignName")
    send_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="sendDate")


class ActWebApiModelsAnalyticsCampaignInfoDict(TypedDict):
    campaign_id: NotRequired[str]
    campaign_name: NotRequired[str]
    send_date: NotRequired[RFC3339DateTime]
