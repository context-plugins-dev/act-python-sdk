from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsMarketingAutomationCampaign(SdkBaseModel):
    id: Optional[str] = UNSET
    """Unique identifier."""

    email_id: Optional[str] = Field(default=UNSET, alias="emailId")
    """The unique identifier (id) for this email."""

    campaign_id: Optional[str] = Field(default=UNSET, alias="campaignId")
    """The unique identifier (id) for this campaign."""

    campaign_name: Optional[str] = Field(default=UNSET, alias="campaignName")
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
    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createDate")
    create_user_id: Optional[str] = Field(default=UNSET, alias="createUserId")
    creator_name: Optional[str] = Field(default=UNSET, alias="creatorName")
    edit_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="editDate")
    edit_user_id: Optional[str] = Field(default=UNSET, alias="editUserId")
    editor_name: Optional[str] = Field(default=UNSET, alias="editorName")
    manage_user_id: Optional[str] = Field(default=UNSET, alias="manageUserId")
    manager_name: Optional[str] = Field(default=UNSET, alias="managerName")
    recipient_email: Optional[str] = Field(default=UNSET, alias="recipientEmail")
    type_enum: Optional[int] = Field(default=UNSET, alias="typeEnum")


class ActWebApiModelsMarketingAutomationCampaignDict(TypedDict):
    id: NotRequired[str]
    email_id: NotRequired[str]
    campaign_id: NotRequired[str]
    campaign_name: NotRequired[str]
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
    create_date: NotRequired[RFC3339DateTime]
    create_user_id: NotRequired[str]
    creator_name: NotRequired[str]
    edit_date: NotRequired[RFC3339DateTime]
    edit_user_id: NotRequired[str]
    editor_name: NotRequired[str]
    manage_user_id: NotRequired[str]
    manager_name: NotRequired[str]
    recipient_email: NotRequired[str]
    type_enum: NotRequired[int]
