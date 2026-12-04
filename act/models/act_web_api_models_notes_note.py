from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .act_web_api_models_attachments_attachment_variant_evjgva import (
    ActWebApiModelsAttachmentsAttachmentVariantEvjgva,
    ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict,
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
from .act_web_api_models_opportunities_embedded_opportunity import (
    ActWebApiModelsOpportunitiesEmbeddedOpportunity,
    ActWebApiModelsOpportunitiesEmbeddedOpportunityDict,
)


class ActWebApiModelsNotesNote(SdkBaseModel):
    id: Optional[str] = UNSET
    record_manager: Optional[str] = Field(default=UNSET, alias="recordManager")
    record_manager_id: Optional[str] = Field(default=UNSET, alias="recordManagerID")
    create_user_id: Optional[str] = Field(default=UNSET, alias="createUserID")
    is_private: Optional[bool] = Field(default=UNSET, alias="isPrivate")
    note_text: Optional[str] = Field(default=UNSET, alias="noteText")
    note_type_id: Optional[int] = Field(default=UNSET, alias="noteTypeID")
    """The type of note.
                POST: optional — defaults to 100 (General) if omitted.
                PATCH: optional — existing value preserved if omitted.
                PUT: required — omitting returns 400."""

    display_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="displayDate")
    created: Optional[RFC3339DateTime] = UNSET
    edited: Optional[RFC3339DateTime] = UNSET
    companies: Optional[list[ActWebApiModelsCompaniesEmbeddedCompany]] = UNSET
    """List of companies that are associated to this note entity."""

    contacts: Optional[list[ActWebApiModelsContactsEmbeddedContact]] = UNSET
    """List of companies that are associated to this note entity."""

    groups: Optional[list[ActWebApiModelsGroupsEmbeddedGroup]] = UNSET
    """List a groups that are associated to this note entity."""

    opportunities: Optional[list[ActWebApiModelsOpportunitiesEmbeddedOpportunity]] = UNSET
    """List a opportunities that are associated to this note entity."""

    attachment: Optional[ActWebApiModelsAttachmentsAttachmentVariantEvjgva] = UNSET
    """Gets the attachment referenced by this note."""


class ActWebApiModelsNotesNoteDict(TypedDict):
    id: NotRequired[str]
    record_manager: NotRequired[str]
    record_manager_id: NotRequired[str]
    create_user_id: NotRequired[str]
    is_private: NotRequired[bool]
    note_text: NotRequired[str]
    note_type_id: NotRequired[int]
    display_date: NotRequired[RFC3339DateTime]
    created: NotRequired[RFC3339DateTime]
    edited: NotRequired[RFC3339DateTime]
    companies: NotRequired[list[ActWebApiModelsCompaniesEmbeddedCompanyDict]]
    contacts: NotRequired[list[ActWebApiModelsContactsEmbeddedContactDict]]
    groups: NotRequired[list[ActWebApiModelsGroupsEmbeddedGroupDict]]
    opportunities: NotRequired[list[ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]]
    attachment: NotRequired[ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict]
