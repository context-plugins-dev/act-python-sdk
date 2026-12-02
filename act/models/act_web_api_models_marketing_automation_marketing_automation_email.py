from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsMarketingAutomationMarketingAutomationEmail(SdkBaseModel):
    """AMA Emails"""

    id: Optional[str] = UNSET
    """Unique identifier."""

    email_id: str = Field(alias="emailId")
    """The unique identifier (id) for this email."""

    campaign_id: str = Field(alias="campaignId")
    """The unique identifier (id) for this campaign."""

    campaign_name: str = Field(alias="campaignName")
    """The friendly name of the campaign."""

    contacts: Optional[list[str]] = UNSET
    receiver_email: Optional[str] = Field(default=UNSET, alias="receiverEmail")
    sender_email: Optional[str] = Field(default=UNSET, alias="senderEmail")
    send_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="sendDate")
    subject: Optional[str] = UNSET
    url: Optional[str] = UNSET
    jump_url: Optional[str] = Field(default=UNSET, alias="jumpUrl")
    clicks: Optional[bool] = UNSET
    click_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="clickDate")
    opens: Optional[bool] = UNSET
    open_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="openDate")
    bounced: Optional[bool] = UNSET
    """When an email message cannot be delivered to an email address"""

    unsubscribed: Optional[bool] = UNSET
    """Cancel from an electronic mailing list."""

    complained: Optional[bool] = UNSET
    """A statement that a situation is unsatisfactory or unacceptable"""

    is_private: Optional[bool] = Field(default=UNSET, alias="isPrivate")


class ActWebApiModelsMarketingAutomationMarketingAutomationEmailDict(TypedDict):
    id: NotRequired[str]
    email_id: str
    campaign_id: str
    campaign_name: str
    contacts: NotRequired[list[str]]
    receiver_email: NotRequired[str]
    sender_email: NotRequired[str]
    send_date: NotRequired[RFC3339DateTime]
    subject: NotRequired[str]
    url: NotRequired[str]
    jump_url: NotRequired[str]
    clicks: NotRequired[bool]
    click_date: NotRequired[RFC3339DateTime]
    opens: NotRequired[bool]
    open_date: NotRequired[RFC3339DateTime]
    bounced: NotRequired[bool]
    unsubscribed: NotRequired[bool]
    complained: NotRequired[bool]
    is_private: NotRequired[bool]
