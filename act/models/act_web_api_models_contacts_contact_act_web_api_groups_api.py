from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .act_web_api_models_address_act_web_api_models_contacts_contact_variant_bhwthg import (
    ActWebApiModelsAddressActWebApiModelsContactsContactVariantBhwthg,
    ActWebApiModelsAddressActWebApiModelsContactsContactVariantBhwthgDict,
)
from .act_web_api_models_address_act_web_api_models_contacts_contact_variant_hnjfvw import (
    ActWebApiModelsAddressActWebApiModelsContactsContactVariantHnjfvw,
    ActWebApiModelsAddressActWebApiModelsContactsContactVariantHnjfvwDict,
)


class ActWebApiModelsContactsContactActWebApiGroupsApi(SdkBaseModel):
    """The person who is designated for giving information or being a representative for an organization."""

    id: Optional[str] = UNSET
    """The unique identifier (id) for this contact."""

    id_status: Optional[str] = Field(default=UNSET, alias="idStatus")
    """The relative social or professional position of an individual within a group or organization."""

    is_user: Optional[bool] = Field(default=UNSET, alias="isUser")
    """An indicator if this contact is also a user within the system."""

    company: Optional[str] = UNSET
    """The organization that this contact is associated with."""

    department: Optional[str] = UNSET
    """An area of special expertise or responsibility."""

    company_id: Optional[str] = Field(default=UNSET, alias="companyID")
    """The unique identifier (companyID) for a given companies."""

    contact_type: Optional[str] = Field(default=UNSET, alias="contactType")
    """The type of contact: Contact, Secondary, or User."""

    name_prefix: Optional[str] = Field(default=UNSET, alias="namePrefix")
    """A patronymic prefix."""

    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    """A personal given name."""

    middle_name: Optional[str] = Field(default=UNSET, alias="middleName")
    """A name between one's first name and surname."""

    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    """The family name or surname."""

    name_suffix: Optional[str] = Field(default=UNSET, alias="nameSuffix")
    """Provides additional information about the person that identifies an individual position, educational degree,
    accreditation, orffice, or honors."""

    full_name: Optional[str] = Field(default=UNSET, alias="fullName")
    """The first name, any middle names, and surname of a contact. This may also include name prefixes and sufixes that
    are defined within Act!"""

    is_favorite: Optional[bool] = Field(default=UNSET, alias="isFavorite")
    """Assign this contact as a favorite."""

    is_imported: Optional[bool] = Field(default=UNSET, alias="isImported")
    """Identifies last communication or action with a contact."""

    import_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="importDate")
    """This readonly property displays the date that the opportunity was imported into the system."""

    is_private: Optional[bool] = Field(default=UNSET, alias="isPrivate")
    """Identifies last communication or action with a contact."""

    acl: Optional[str] = UNSET
    """Access Levels"""

    last_results: Optional[str] = Field(default=UNSET, alias="lastResults")
    """Identifies last communication or action with a contact."""

    last_email: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastEmail")
    last_attempt: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastAttempt")
    last_reach: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastReach")
    last_meeting: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastMeeting")
    last_letter_sent: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastLetterSent")
    messenger_id: Optional[str] = Field(default=UNSET, alias="messengerID")
    """An online identifier alias."""

    referred_by: Optional[str] = Field(default=UNSET, alias="referredBy")
    """Indicates how this contact came about."""

    salutation: Optional[str] = UNSET
    """A gesture or utterance made as a greeting or acknowledgment."""

    job_title: Optional[str] = Field(default=UNSET, alias="jobTitle")
    """The title or position this contact holds."""

    ama_score: Optional[int] = Field(default=UNSET, alias="amaScore")
    """The contact's"""

    email_address: Optional[str] = Field(default=UNSET, alias="emailAddress")
    """A unique electronic address that an individual can be contacted."""

    alt_email_address: Optional[str] = Field(default=UNSET, alias="altEmailAddress")
    """A unique electronic address that an individual can be contacted."""

    personal_email_address: Optional[str] = Field(default=UNSET, alias="personalEmailAddress")
    """A unique electronic address that an individual can be contacted."""

    website: Optional[str] = UNSET
    """The contact's web site."""

    birthday: Optional[RFC3339DateTime] = UNSET
    """The anniversary of the day on which a person was born."""

    business_address: Optional[ActWebApiModelsAddressActWebApiModelsContactsContactVariantHnjfvw] = Field(
        default=UNSET, alias="businessAddress"
    )
    """The contact's business address."""

    business_phone: Optional[str] = Field(default=UNSET, alias="businessPhone")
    """The contact's business phone number."""

    business_extension: Optional[str] = Field(default=UNSET, alias="businessExtension")
    """The contact's business phone number extension."""

    business_country_code: Optional[int] = Field(default=UNSET, alias="businessCountryCode")
    """The contact's business phone country code."""

    business_mask_format: Optional[str] = Field(default=UNSET, alias="businessMaskFormat")
    """The contact's business phone mask format."""

    mobile_phone: Optional[str] = Field(default=UNSET, alias="mobilePhone")
    """The contact's mobile phone number."""

    mobile_extension: Optional[str] = Field(default=UNSET, alias="mobileExtension")
    """The contact's mobile phone extension."""

    mobile_country_code: Optional[int] = Field(default=UNSET, alias="mobileCountryCode")
    """The contact's mobile phone country code."""

    mobile_mask_format: Optional[str] = Field(default=UNSET, alias="mobileMaskFormat")
    """The contact's mobile phone mask format."""

    fax_phone: Optional[str] = Field(default=UNSET, alias="faxPhone")
    """The contact's fax phone number."""

    fax_extension: Optional[str] = Field(default=UNSET, alias="faxExtension")
    """The contact's fax phone number extension."""

    fax_country_code: Optional[int] = Field(default=UNSET, alias="faxCountryCode")
    """The contact's fax phone country code."""

    fax_mask_format: Optional[str] = Field(default=UNSET, alias="faxMaskFormat")
    """The contact's fax phone mask format."""

    home_address: Optional[ActWebApiModelsAddressActWebApiModelsContactsContactVariantBhwthg] = Field(
        default=UNSET, alias="homeAddress"
    )
    """The contact's home address."""

    home_phone: Optional[str] = Field(default=UNSET, alias="homePhone")
    """The contact's home phone number."""

    home_extension: Optional[str] = Field(default=UNSET, alias="homeExtension")
    """The contact's home phone extension."""

    home_country_code: Optional[int] = Field(default=UNSET, alias="homeCountryCode")
    """The contact's home phone country code."""

    home_mask_format: Optional[str] = Field(default=UNSET, alias="homeMaskFormat")
    """The contact's home phone mask format."""

    alternate_phone: Optional[str] = Field(default=UNSET, alias="alternatePhone")
    """The contact's alternate phone number."""

    alternate_extension: Optional[str] = Field(default=UNSET, alias="alternateExtension")
    """The contact's alternate phone number extension."""

    alternate_country_code: Optional[int] = Field(default=UNSET, alias="alternateCountryCode")
    """The contact's alternate phone country code."""

    alternate_mask_format: Optional[str] = Field(default=UNSET, alias="alternateMaskFormat")
    """The contact's alternate phone mask."""

    pager_phone: Optional[str] = Field(default=UNSET, alias="pagerPhone")
    """The contact's pager phone number."""

    pager_extension: Optional[str] = Field(default=UNSET, alias="pagerExtension")
    """The contact's pager phone number extension"""

    pager_country_code: Optional[int] = Field(default=UNSET, alias="pagerCountryCode")
    """The contact's pager phone country code."""

    pager_mask_format: Optional[str] = Field(default=UNSET, alias="pagerMaskFormat")
    """The contact's pager phone mask."""

    aem_opt_out: Optional[bool] = Field(default=UNSET, alias="aemOptOut")
    aem_bounce_back: Optional[bool] = Field(default=UNSET, alias="aemBounceBack")
    record_manager_id: Optional[str] = Field(default=UNSET, alias="recordManagerID")
    """The record manager."""

    quickbooks_id: Optional[str] = Field(default=UNSET, alias="quickbooksId")
    """Quickbooks external Id to match record with quickbooks contact"""

    nylas_contact_id: Optional[str] = Field(default=UNSET, alias="nylasContactId")
    """Nylas contact Id to match record with a contact"""

    custom_fields: Optional[dict[str, dict[str, Any]]] = Field(default=UNSET, alias="customFields")
    created: Optional[RFC3339DateTime] = UNSET
    edited: Optional[RFC3339DateTime] = UNSET
    edited_by: Optional[str] = Field(default=UNSET, alias="editedBy")
    record_manager: Optional[str] = Field(default=UNSET, alias="recordManager")


class ActWebApiModelsContactsContactActWebApiGroupsApiDict(TypedDict):
    id: NotRequired[str]
    id_status: NotRequired[str]
    is_user: NotRequired[bool]
    company: NotRequired[str]
    department: NotRequired[str]
    company_id: NotRequired[str]
    contact_type: NotRequired[str]
    name_prefix: NotRequired[str]
    first_name: NotRequired[str]
    middle_name: NotRequired[str]
    last_name: NotRequired[str]
    name_suffix: NotRequired[str]
    full_name: NotRequired[str]
    is_favorite: NotRequired[bool]
    is_imported: NotRequired[bool]
    import_date: NotRequired[RFC3339DateTime]
    is_private: NotRequired[bool]
    acl: NotRequired[str]
    last_results: NotRequired[str]
    last_email: NotRequired[RFC3339DateTime]
    last_attempt: NotRequired[RFC3339DateTime]
    last_reach: NotRequired[RFC3339DateTime]
    last_meeting: NotRequired[RFC3339DateTime]
    last_letter_sent: NotRequired[RFC3339DateTime]
    messenger_id: NotRequired[str]
    referred_by: NotRequired[str]
    salutation: NotRequired[str]
    job_title: NotRequired[str]
    ama_score: NotRequired[int]
    email_address: NotRequired[str]
    alt_email_address: NotRequired[str]
    personal_email_address: NotRequired[str]
    website: NotRequired[str]
    birthday: NotRequired[RFC3339DateTime]
    business_address: NotRequired[ActWebApiModelsAddressActWebApiModelsContactsContactVariantHnjfvwDict]
    business_phone: NotRequired[str]
    business_extension: NotRequired[str]
    business_country_code: NotRequired[int]
    business_mask_format: NotRequired[str]
    mobile_phone: NotRequired[str]
    mobile_extension: NotRequired[str]
    mobile_country_code: NotRequired[int]
    mobile_mask_format: NotRequired[str]
    fax_phone: NotRequired[str]
    fax_extension: NotRequired[str]
    fax_country_code: NotRequired[int]
    fax_mask_format: NotRequired[str]
    home_address: NotRequired[ActWebApiModelsAddressActWebApiModelsContactsContactVariantBhwthgDict]
    home_phone: NotRequired[str]
    home_extension: NotRequired[str]
    home_country_code: NotRequired[int]
    home_mask_format: NotRequired[str]
    alternate_phone: NotRequired[str]
    alternate_extension: NotRequired[str]
    alternate_country_code: NotRequired[int]
    alternate_mask_format: NotRequired[str]
    pager_phone: NotRequired[str]
    pager_extension: NotRequired[str]
    pager_country_code: NotRequired[int]
    pager_mask_format: NotRequired[str]
    aem_opt_out: NotRequired[bool]
    aem_bounce_back: NotRequired[bool]
    record_manager_id: NotRequired[str]
    quickbooks_id: NotRequired[str]
    nylas_contact_id: NotRequired[str]
    custom_fields: NotRequired[dict[str, dict[str, Any]]]
    created: NotRequired[RFC3339DateTime]
    edited: NotRequired[RFC3339DateTime]
    edited_by: NotRequired[str]
    record_manager: NotRequired[str]
