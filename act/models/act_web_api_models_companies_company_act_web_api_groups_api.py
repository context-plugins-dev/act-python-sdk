from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .act_web_api_models_address_act_web_api_models_companies_company import (
    ActWebApiModelsAddressActWebApiModelsCompaniesCompany,
    ActWebApiModelsAddressActWebApiModelsCompaniesCompanyDict,
)
from .act_web_api_models_address_act_web_api_models_companies_company_variant_ubgfaa import (
    ActWebApiModelsAddressActWebApiModelsCompaniesCompanyVariantUbgfaa,
    ActWebApiModelsAddressActWebApiModelsCompaniesCompanyVariantUbgfaaDict,
)
from .act_web_api_models_address_act_web_api_models_companies_company_variant_wxdvxv import (
    ActWebApiModelsAddressActWebApiModelsCompaniesCompanyVariantWxdvxv,
    ActWebApiModelsAddressActWebApiModelsCompaniesCompanyVariantWxdvxvDict,
)


class ActWebApiModelsCompaniesCompanyActWebApiGroupsApi(SdkBaseModel):
    """A company is any entity that engages in business."""

    id: Optional[str] = UNSET
    """The unique identifier (id) for this company."""

    name: Optional[str] = UNSET
    """The company's given name."""

    address: Optional[ActWebApiModelsAddressActWebApiModelsCompaniesCompany] = UNSET
    """The company's business address."""

    billing_address: Optional[ActWebApiModelsAddressActWebApiModelsCompaniesCompanyVariantWxdvxv] = Field(
        default=UNSET, alias="billingAddress"
    )
    """The company's billing address."""

    description: Optional[str] = UNSET
    """A brief written representation or account of this company."""

    division: Optional[str] = UNSET
    """The name of a smaller part of a parent company tasked with overseeing different types of products or services
    than those offered by the parent company."""

    fax: Optional[str] = UNSET
    """The company's fax phone number."""

    fax_extension: Optional[str] = Field(default=UNSET, alias="faxExtension")
    """The company's fax phone number extension."""

    has_divisions: Optional[bool] = Field(default=UNSET, alias="hasDivisions")
    """This readonly property indicates that this company has divisions."""

    hierarchy_level: Optional[int] = Field(default=UNSET, alias="hierarchyLevel")
    """The positional level of where this company lays within a company hierarchy."""

    id_status: Optional[str] = Field(default=UNSET, alias="idStatus")
    """The relative social or professional position of an individual within a group or organization."""

    import_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="importDate")
    """This readonly property displays the date that the opportunity was imported into the system."""

    industry: Optional[str] = UNSET
    """Economic activity concerned with the processing of raw materials and manufacture of goods in factories."""

    is_private: Optional[bool] = Field(default=UNSET, alias="isPrivate")
    """Indicates elevated security that only the creator/owner has access to this company."""

    acl: Optional[str] = UNSET
    """Access Levels"""

    number_of_employees: Optional[int] = Field(default=UNSET, alias="numberOfEmployees")
    """The total number of employees that this company operates with."""

    root_parent_id: Optional[str] = Field(default=UNSET, alias="rootParentID")
    """The unique identifier (id) of the parent company."""

    parent_id: Optional[str] = Field(default=UNSET, alias="parentID")
    """The unique identifier (id) of the parent company."""

    phone: Optional[str] = UNSET
    """The company's phone number."""

    phone_extension: Optional[str] = Field(default=UNSET, alias="phoneExtension")
    """The company's phone number extension."""

    referred_by: Optional[str] = Field(default=UNSET, alias="referredBy")
    """Mention or allude to."""

    region: Optional[str] = UNSET
    """A part of a country, of the world, etc., that is different or separate from other parts in some way."""

    revenue: Optional[float] = UNSET
    """The amount of money that this company actually receives during a specific period, including discounts and
    deductions for returned merchandise."""

    shipping_address: Optional[ActWebApiModelsAddressActWebApiModelsCompaniesCompanyVariantUbgfaa] = Field(
        default=UNSET, alias="shippingAddress"
    )
    """The company's shipping address."""

    sic_code: Optional[str] = Field(default=UNSET, alias="sicCode")
    """Standard Industrial Classification (SIC) codes are four-digit numerical codes assigned by the U.S. government to
    business establishments to identify the primary business of the establishment."""

    territory: Optional[str] = UNSET
    """Geographical area."""

    ticker_symbol: Optional[str] = Field(default=UNSET, alias="tickerSymbol")
    """An arrangement of characters (usually letters) representing a particular security listed on an exchange or
    otherwise traded publicly."""

    toll_free_phone: Optional[str] = Field(default=UNSET, alias="tollFreePhone")
    """The company's toll free phone number."""

    toll_free_extension: Optional[str] = Field(default=UNSET, alias="tollFreeExtension")
    """The company's toll free phone number."""

    website: Optional[str] = UNSET
    """The company's website."""

    record_manager_id: Optional[str] = Field(default=UNSET, alias="recordManagerID")
    """The record manager."""

    custom_fields: Optional[dict[str, dict[str, Any]]] = Field(default=UNSET, alias="customFields")
    created: Optional[RFC3339DateTime] = UNSET
    edited: Optional[RFC3339DateTime] = UNSET
    edited_by: Optional[str] = Field(default=UNSET, alias="editedBy")
    record_manager: Optional[str] = Field(default=UNSET, alias="recordManager")


class ActWebApiModelsCompaniesCompanyActWebApiGroupsApiDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    address: NotRequired[ActWebApiModelsAddressActWebApiModelsCompaniesCompanyDict]
    billing_address: NotRequired[ActWebApiModelsAddressActWebApiModelsCompaniesCompanyVariantWxdvxvDict]
    description: NotRequired[str]
    division: NotRequired[str]
    fax: NotRequired[str]
    fax_extension: NotRequired[str]
    has_divisions: NotRequired[bool]
    hierarchy_level: NotRequired[int]
    id_status: NotRequired[str]
    import_date: NotRequired[RFC3339DateTime]
    industry: NotRequired[str]
    is_private: NotRequired[bool]
    acl: NotRequired[str]
    number_of_employees: NotRequired[int]
    root_parent_id: NotRequired[str]
    parent_id: NotRequired[str]
    phone: NotRequired[str]
    phone_extension: NotRequired[str]
    referred_by: NotRequired[str]
    region: NotRequired[str]
    revenue: NotRequired[float]
    shipping_address: NotRequired[ActWebApiModelsAddressActWebApiModelsCompaniesCompanyVariantUbgfaaDict]
    sic_code: NotRequired[str]
    territory: NotRequired[str]
    ticker_symbol: NotRequired[str]
    toll_free_phone: NotRequired[str]
    toll_free_extension: NotRequired[str]
    website: NotRequired[str]
    record_manager_id: NotRequired[str]
    custom_fields: NotRequired[dict[str, dict[str, Any]]]
    created: NotRequired[RFC3339DateTime]
    edited: NotRequired[RFC3339DateTime]
    edited_by: NotRequired[str]
    record_manager: NotRequired[str]
