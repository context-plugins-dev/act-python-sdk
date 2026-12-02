from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAnalyticsMarketingLead(SdkBaseModel):
    contact_id: Optional[str] = Field(default=UNSET, alias="contactId")
    contact_name: Optional[str] = Field(default=UNSET, alias="contactName")
    company_name: Optional[str] = Field(default=UNSET, alias="companyName")
    business_phone: Optional[str] = Field(default=UNSET, alias="businessPhone")
    business_email: Optional[str] = Field(default=UNSET, alias="businessEmail")
    ama_score: Optional[int] = Field(default=UNSET, alias="amaScore")
    sends: Optional[int] = UNSET
    total_clicks: Optional[int] = Field(default=UNSET, alias="totalClicks")
    total_opens: Optional[int] = Field(default=UNSET, alias="totalOpens")
    unique_clicks: Optional[int] = Field(default=UNSET, alias="uniqueClicks")
    unique_opens: Optional[int] = Field(default=UNSET, alias="uniqueOpens")


class ActWebApiModelsAnalyticsMarketingLeadDict(TypedDict):
    contact_id: NotRequired[str]
    contact_name: NotRequired[str]
    company_name: NotRequired[str]
    business_phone: NotRequired[str]
    business_email: NotRequired[str]
    ama_score: NotRequired[int]
    sends: NotRequired[int]
    total_clicks: NotRequired[int]
    total_opens: NotRequired[int]
    unique_clicks: NotRequired[int]
    unique_opens: NotRequired[int]
