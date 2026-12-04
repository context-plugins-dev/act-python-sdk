from __future__ import annotations

from typing import Any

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
from .act_web_api_models_opportunities_stage_act_web_api_models_opportunities_opportunity import (
    ActWebApiModelsOpportunitiesStageActWebApiModelsOpportunitiesOpportunity,
    ActWebApiModelsOpportunitiesStageActWebApiModelsOpportunitiesOpportunityDict,
)
from .enums.status_act_web_api_models_opportunities_opportunity import (
    StatusActWebApiModelsOpportunitiesOpportunityOrStr,
)


class ActWebApiModelsOpportunitiesOpportunity(SdkBaseModel):
    """A contact or company which has been qualified."""

    id: Optional[str] = UNSET
    """A unique identifier that represents a potential piece of business."""

    name: Optional[str] = UNSET
    """The name of an opportunity."""

    actual_close_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="actualCloseDate")
    """The date that the opportunity as closed."""

    companies: Optional[list[ActWebApiModelsCompaniesEmbeddedCompany]] = UNSET
    """List of companies that are associated to this opportunity entity."""

    competitor: Optional[str] = UNSET
    """Gets the name of the competitor for this opportunity."""

    contact_names: Optional[str] = Field(default=UNSET, alias="contactNames")
    """The names of the contacts associated with this opportunity."""

    contacts: Optional[list[ActWebApiModelsContactsEmbeddedContact]] = UNSET
    """List of contacts that are associated to this opportunity entity."""

    creator: Optional[str] = UNSET
    """The name of the creator of this opportunity."""

    days_open: Optional[int] = Field(default=UNSET, alias="daysOpen")
    """The number of days this opportunity has been opened."""

    days_in_stage: Optional[int] = Field(default=UNSET, alias="daysInStage")
    """the number of days this opportunity has been in a given stage."""

    estimated_close_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="estimatedCloseDate")
    """The date the opportunity is expected to be closed."""

    stage_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="stageStartDate")
    """The date the opportunity stage started."""

    gross_margin: Optional[float] = Field(default=UNSET, alias="grossMargin")
    """Represents the net sales less the cost of goods and services sold."""

    groups: Optional[list[ActWebApiModelsGroupsEmbeddedGroup]] = UNSET
    """List of groups that are associated to this opportunity entity."""

    is_private: Optional[bool] = Field(default=UNSET, alias="isPrivate")
    """Indicates whether this opportunity is private"""

    acl: Optional[str] = UNSET
    """Access Levels"""

    open_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="openDate")
    """The date the opportunity was opened."""

    probability: Optional[int] = UNSET
    """The likelihood this opportunity will will be won by the close date."""

    product_total: Optional[float] = Field(default=UNSET, alias="productTotal")
    """The total cost of the product or services."""

    product: Optional[str] = UNSET
    """Comma-delimited list of product names."""

    reason: Optional[str] = UNSET
    """Describes why the opportunity status changed."""

    source: Optional[str] = UNSET
    """Describes the source of the opportunity."""

    source_id: Optional[str] = Field(default=UNSET, alias="sourceId")
    """The external source id for the opportunity"""

    stage: Optional[ActWebApiModelsOpportunitiesStageActWebApiModelsOpportunitiesOpportunity] = UNSET
    """The stage of the opportunity."""

    status: Optional[StatusActWebApiModelsOpportunitiesOpportunityOrStr] = UNSET
    """This gets/sets the opportunity status (0 = Open, 1 = Won, 2 = Lost, or 3 = inactive)."""

    status_name: Optional[str] = Field(default=UNSET, alias="statusName")
    """This displays the opportunity status name (Open, Won, Lost, or inactive)."""

    import_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="importDate")
    """This readonly property displays the date that the opportunity was imported into the system."""

    total_per_company: Optional[float] = Field(default=UNSET, alias="totalPerCompany")
    """The average total per associated company."""

    total_per_contact: Optional[float] = Field(default=UNSET, alias="totalPerContact")
    """The average total per associated contact."""

    total_per_group: Optional[float] = Field(default=UNSET, alias="totalPerGroup")
    """The average total per associated group."""

    weighted_total: Optional[float] = Field(default=UNSET, alias="weightedTotal")
    """The weight of the product."""

    quickbooks_invoice_id: Optional[str] = Field(default=UNSET, alias="quickbooksInvoiceId")
    """Quickbooks external Id to match record with quickbooks contact"""

    related_entities_resolver: Optional[bool] = Field(default=UNSET, alias="relatedEntitiesResolver")
    """If true: prevents related entities from serializing."""

    record_manager_id: Optional[str] = Field(default=UNSET, alias="recordManagerID")
    """The record manager."""

    custom_fields: Optional[dict[str, dict[str, Any]]] = Field(default=UNSET, alias="customFields")
    created: Optional[RFC3339DateTime] = UNSET
    edited: Optional[RFC3339DateTime] = UNSET
    edited_by: Optional[str] = Field(default=UNSET, alias="editedBy")
    record_manager: Optional[str] = Field(default=UNSET, alias="recordManager")


class ActWebApiModelsOpportunitiesOpportunityDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    actual_close_date: NotRequired[RFC3339DateTime]
    companies: NotRequired[list[ActWebApiModelsCompaniesEmbeddedCompanyDict]]
    competitor: NotRequired[str]
    contact_names: NotRequired[str]
    contacts: NotRequired[list[ActWebApiModelsContactsEmbeddedContactDict]]
    creator: NotRequired[str]
    days_open: NotRequired[int]
    days_in_stage: NotRequired[int]
    estimated_close_date: NotRequired[RFC3339DateTime]
    stage_start_date: NotRequired[RFC3339DateTime]
    gross_margin: NotRequired[float]
    groups: NotRequired[list[ActWebApiModelsGroupsEmbeddedGroupDict]]
    is_private: NotRequired[bool]
    acl: NotRequired[str]
    open_date: NotRequired[RFC3339DateTime]
    probability: NotRequired[int]
    product_total: NotRequired[float]
    product: NotRequired[str]
    reason: NotRequired[str]
    source: NotRequired[str]
    source_id: NotRequired[str]
    stage: NotRequired[ActWebApiModelsOpportunitiesStageActWebApiModelsOpportunitiesOpportunityDict]
    status: NotRequired[StatusActWebApiModelsOpportunitiesOpportunityOrStr]
    status_name: NotRequired[str]
    import_date: NotRequired[RFC3339DateTime]
    total_per_company: NotRequired[float]
    total_per_contact: NotRequired[float]
    total_per_group: NotRequired[float]
    weighted_total: NotRequired[float]
    quickbooks_invoice_id: NotRequired[str]
    related_entities_resolver: NotRequired[bool]
    record_manager_id: NotRequired[str]
    custom_fields: NotRequired[dict[str, dict[str, Any]]]
    created: NotRequired[RFC3339DateTime]
    edited: NotRequired[RFC3339DateTime]
    edited_by: NotRequired[str]
    record_manager: NotRequired[str]
