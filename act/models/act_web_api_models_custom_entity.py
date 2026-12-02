from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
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


class ActWebApiModelsCustomEntity(SdkBaseModel):
    """Represents the base properties of a custom table."""

    id: Optional[str] = UNSET
    """The unique identifier (id) for this custom entity."""

    companies: Optional[list[ActWebApiModelsCompaniesEmbeddedCompany]] = UNSET
    """List of companies that are associated to this custom entity."""

    contacts: Optional[list[ActWebApiModelsContactsEmbeddedContact]] = UNSET
    """List of contacts that are associated to this custom entity."""

    groups: Optional[list[ActWebApiModelsGroupsEmbeddedGroup]] = UNSET
    """List of groups that are associated to this custom entity."""

    opportunity: Optional[list[ActWebApiModelsOpportunitiesEmbeddedOpportunity]] = UNSET
    """List of opportunity that are associated to this custom entity."""

    created: Optional[RFC3339DateTime] = UNSET
    """The date that this record was created."""

    edited: Optional[RFC3339DateTime] = UNSET
    """The date that this record was edited."""

    edited_by: Optional[str] = Field(default=UNSET, alias="editedBy")
    """The user's name that last editied this record."""

    record_owner: Optional[str] = Field(default=UNSET, alias="recordOwner")
    """The user's name that owners this record."""


class ActWebApiModelsCustomEntityDict(TypedDict):
    id: NotRequired[str]
    companies: NotRequired[list[ActWebApiModelsCompaniesEmbeddedCompanyDict]]
    contacts: NotRequired[list[ActWebApiModelsContactsEmbeddedContactDict]]
    groups: NotRequired[list[ActWebApiModelsGroupsEmbeddedGroupDict]]
    opportunity: NotRequired[list[ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]]
    created: NotRequired[RFC3339DateTime]
    edited: NotRequired[RFC3339DateTime]
    edited_by: NotRequired[str]
    record_owner: NotRequired[str]
