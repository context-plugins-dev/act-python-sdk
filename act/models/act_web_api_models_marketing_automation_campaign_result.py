from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsMarketingAutomationCampaignResult(SdkBaseModel):
    campaign_id: Optional[str] = Field(default=UNSET, alias="campaignId")
    campaign_email_id: Optional[str] = Field(default=UNSET, alias="campaignEmailId")
    campaign_name: Optional[str] = Field(default=UNSET, alias="campaignName")
    campaign_results_id: Optional[str] = Field(default=UNSET, alias="campaignResultsId")
    clicks: Optional[int] = UNSET
    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createDate")
    create_user_id: Optional[str] = Field(default=UNSET, alias="createUserId")
    creator_name: Optional[str] = Field(default=UNSET, alias="creatorName")
    edit_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="editDate")
    editor_name: Optional[str] = Field(default=UNSET, alias="editorName")
    edit_user_id: Optional[str] = Field(default=UNSET, alias="editUserId")
    has_complained: Optional[bool] = Field(default=UNSET, alias="hasComplained")
    is_bounced: Optional[bool] = Field(default=UNSET, alias="isBounced")
    is_private: Optional[bool] = Field(default=UNSET, alias="isPrivate")
    is_unsubscribed: Optional[bool] = Field(default=UNSET, alias="isUnsubscribed")
    jump_to_url: Optional[str] = Field(default=UNSET, alias="jumpToURL")
    last_click_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastClickDate")
    manager_name: Optional[str] = Field(default=UNSET, alias="managerName")
    manage_user_id: Optional[str] = Field(default=UNSET, alias="manageUserId")
    open_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="openDate")
    opens: Optional[int] = UNSET
    recipient_email: Optional[str] = Field(default=UNSET, alias="recipientEmail")
    send_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="sendDate")
    sender_email: Optional[str] = Field(default=UNSET, alias="senderEmail")
    subject_line: Optional[str] = Field(default=UNSET, alias="subjectLine")
    type_enum: Optional[int] = Field(default=UNSET, alias="typeEnum")
    url: Optional[str] = UNSET


class ActWebApiModelsMarketingAutomationCampaignResultDict(TypedDict):
    campaign_id: NotRequired[str]
    campaign_email_id: NotRequired[str]
    campaign_name: NotRequired[str]
    campaign_results_id: NotRequired[str]
    clicks: NotRequired[int]
    create_date: NotRequired[RFC3339DateTime]
    create_user_id: NotRequired[str]
    creator_name: NotRequired[str]
    edit_date: NotRequired[RFC3339DateTime]
    editor_name: NotRequired[str]
    edit_user_id: NotRequired[str]
    has_complained: NotRequired[bool]
    is_bounced: NotRequired[bool]
    is_private: NotRequired[bool]
    is_unsubscribed: NotRequired[bool]
    jump_to_url: NotRequired[str]
    last_click_date: NotRequired[RFC3339DateTime]
    manager_name: NotRequired[str]
    manage_user_id: NotRequired[str]
    open_date: NotRequired[RFC3339DateTime]
    opens: NotRequired[int]
    recipient_email: NotRequired[str]
    send_date: NotRequired[RFC3339DateTime]
    sender_email: NotRequired[str]
    subject_line: NotRequired[str]
    type_enum: NotRequired[int]
    url: NotRequired[str]
