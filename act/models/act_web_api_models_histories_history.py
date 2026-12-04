from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .act_web_api_models_attachments_attachment_variant_czfkdr import (
    ActWebApiModelsAttachmentsAttachmentVariantCzfkdr,
    ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict,
)
from .act_web_api_models_companies_embedded_company import (
    ActWebApiModelsCompaniesEmbeddedCompany,
    ActWebApiModelsCompaniesEmbeddedCompanyDict,
)
from .act_web_api_models_contacts_embedded_contact import (
    ActWebApiModelsContactsEmbeddedContact,
    ActWebApiModelsContactsEmbeddedContactDict,
)
from .act_web_api_models_groups_embedded_group import (
    ActWebApiModelsGroupsEmbeddedGroup,
    ActWebApiModelsGroupsEmbeddedGroupDict,
)
from .act_web_api_models_histories_history_type import (
    ActWebApiModelsHistoriesHistoryType,
    ActWebApiModelsHistoriesHistoryTypeDict,
)
from .act_web_api_models_opportunities_embedded_opportunity import (
    ActWebApiModelsOpportunitiesEmbeddedOpportunity,
    ActWebApiModelsOpportunitiesEmbeddedOpportunityDict,
)


class ActWebApiModelsHistoriesHistory(SdkBaseModel):
    id: Optional[str] = UNSET
    record_manager_id: Optional[str] = Field(default=UNSET, alias="recordManagerID")
    record_manager: Optional[str] = Field(default=UNSET, alias="recordManager")
    create_user_id: Optional[str] = Field(default=UNSET, alias="createUserID")
    create_user_name: Optional[str] = Field(default=UNSET, alias="createUserName")
    edit_user_id: Optional[str] = Field(default=UNSET, alias="editUserID")
    edit_user_name: Optional[str] = Field(default=UNSET, alias="editUserName")
    contact_email: Optional[str] = Field(default=UNSET, alias="contactEmail")
    contact_phone: Optional[str] = Field(default=UNSET, alias="contactPhone")
    contact_phone_ext: Optional[str] = Field(default=UNSET, alias="contactPhoneExt")
    contact_company: Optional[str] = Field(default=UNSET, alias="contactCompany")
    is_private: Optional[bool] = Field(default=UNSET, alias="isPrivate")
    details: Optional[str] = UNSET
    regarding: Optional[str] = UNSET
    duration: Optional[str] = UNSET
    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    outlook_id: Optional[str] = Field(default=UNSET, alias="outlookID")
    history_type_id: Optional[int] = Field(default=UNSET, alias="historyTypeID")
    history_type: Optional[ActWebApiModelsHistoriesHistoryType] = Field(default=UNSET, alias="historyType")
    """This class provides information about the history event."""

    created: Optional[RFC3339DateTime] = UNSET
    edited: Optional[RFC3339DateTime] = UNSET
    companies: Optional[list[ActWebApiModelsCompaniesEmbeddedCompany]] = UNSET
    """List of companies that are associated to this history entity."""

    contacts: Optional[list[ActWebApiModelsContactsEmbeddedContact]] = UNSET
    """List of contacts that are associated to this history entity."""

    groups: Optional[list[ActWebApiModelsGroupsEmbeddedGroup]] = UNSET
    """List a groups that are associated to this history entity."""

    opportunities: Optional[list[ActWebApiModelsOpportunitiesEmbeddedOpportunity]] = UNSET
    """List a opportunities that are associated to this history entity."""

    attachment: Optional[ActWebApiModelsAttachmentsAttachmentVariantCzfkdr] = UNSET
    """Gets the attachment referenced by this history item."""


class ActWebApiModelsHistoriesHistoryDict(TypedDict):
    id: NotRequired[str]
    record_manager_id: NotRequired[str]
    record_manager: NotRequired[str]
    create_user_id: NotRequired[str]
    create_user_name: NotRequired[str]
    edit_user_id: NotRequired[str]
    edit_user_name: NotRequired[str]
    contact_email: NotRequired[str]
    contact_phone: NotRequired[str]
    contact_phone_ext: NotRequired[str]
    contact_company: NotRequired[str]
    is_private: NotRequired[bool]
    details: NotRequired[str]
    regarding: NotRequired[str]
    duration: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    outlook_id: NotRequired[str]
    history_type_id: NotRequired[int]
    history_type: NotRequired[ActWebApiModelsHistoriesHistoryTypeDict]
    created: NotRequired[RFC3339DateTime]
    edited: NotRequired[RFC3339DateTime]
    companies: NotRequired[list[ActWebApiModelsCompaniesEmbeddedCompanyDict]]
    contacts: NotRequired[list[ActWebApiModelsContactsEmbeddedContactDict]]
    groups: NotRequired[list[ActWebApiModelsGroupsEmbeddedGroupDict]]
    opportunities: NotRequired[list[ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]]
    attachment: NotRequired[ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict]
