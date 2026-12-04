<!-- Generated file — do not edit; regenerated with the SDK. -->

# Contacts — operations

Accessor: `client.contacts` · Source: `act/apis/contacts.py` · 33 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.contacts.contacts_delete_associated_contacts_from_company_01636144

- **Route**: `DELETE /api/companies/{companyId}/associated-contacts`
- **Signature**: `def contacts_delete_associated_contacts_from_company_01636144(company_id: str, *, contacts: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`
- **Params**: `company_id` — path `companyId` · `contacts` — form field
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ContactsDeleteAssociatedContactsFromCompany01636144ErrorBody]`
- **Error**: `ContactsDeleteAssociatedContactsFromCompany01636144ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsDeleteAssociatedContactsFromCompany01636144ErrorBody` | `act/errors/contacts_delete_associated_contacts_from_company01636144_error.py` |

### client.contacts.contacts_delete_associated_contacts_from_company_bf82_bc0_f

- **Route**: `DELETE /api/companies/{companyId}/associated-contacts/{contactId}`
- **Signature**: `def contacts_delete_associated_contacts_from_company_bf82_bc0_f(company_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`, `contact_id`
- **Params**: `company_id` — path `companyId` · `contact_id` — path `contactId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ContactsDeleteAssociatedContactsFromCompanyBf82Bc0FErrorBody]`
- **Error**: `ContactsDeleteAssociatedContactsFromCompanyBf82Bc0FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsDeleteAssociatedContactsFromCompanyBf82Bc0FErrorBody` | `act/errors/contacts_delete_associated_contacts_from_company_bf82_bc0_f_error.py` |

### client.contacts.contacts_delete_associated_contacts_from_group_62_f8_f0_fa

- **Route**: `DELETE /api/groups/{groupId}/associated-contacts/{contactId}`
- **Signature**: `def contacts_delete_associated_contacts_from_group_62_f8_f0_fa(group_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`, `contact_id`
- **Params**: `group_id` — path `groupId` · `contact_id` — path `contactId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ContactsDeleteAssociatedContactsFromGroup62F8F0FaErrorBody]`
- **Error**: `ContactsDeleteAssociatedContactsFromGroup62F8F0FaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsDeleteAssociatedContactsFromGroup62F8F0FaErrorBody` | `act/errors/contacts_delete_associated_contacts_from_group62_f8_f0_fa_error.py` |

### client.contacts.contacts_delete_associated_contacts_from_group_acb6_d180

- **Route**: `DELETE /api/groups/{groupId}/associated-contacts`
- **Signature**: `def contacts_delete_associated_contacts_from_group_acb6_d180(group_id: str, *, contacts: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupId` · `contacts` — form field
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ContactsDeleteAssociatedContactsFromGroupAcb6D180ErrorBody]`
- **Error**: `ContactsDeleteAssociatedContactsFromGroupAcb6D180ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsDeleteAssociatedContactsFromGroupAcb6D180ErrorBody` | `act/errors/contacts_delete_associated_contacts_from_group_acb6_d180_error.py` |

### client.contacts.contacts_delete_associated_contacts_from_opportunity_1_d52_afd2

- **Route**: `DELETE /api/opportunities/{opportunityId}/associated-contacts`
- **Signature**: `def contacts_delete_associated_contacts_from_opportunity_1_d52_afd2(opportunity_id: str, *, contacts: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId` · `contacts` — form field
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsDeleteAssociatedContactsFromOpportunity1D52Afd2ErrorBody]`
- **Error**: `ContactsDeleteAssociatedContactsFromOpportunity1D52Afd2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsDeleteAssociatedContactsFromOpportunity1D52Afd2ErrorBody` | `act/errors/contacts_delete_associated_contacts_from_opportunity1_d52_afd2_error.py` |

### client.contacts.contacts_delete_associated_contacts_from_opportunity_474_a1_a27

- **Route**: `DELETE /api/opportunities/{opportunityId}/associated-contacts/{contactId}`
- **Signature**: `def contacts_delete_associated_contacts_from_opportunity_474_a1_a27(opportunity_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`, `contact_id`
- **Params**: `opportunity_id` — path `opportunityId` · `contact_id` — path `contactId`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsDeleteAssociatedContactsFromOpportunity474A1A27ErrorBody]`
- **Error**: `ContactsDeleteAssociatedContactsFromOpportunity474A1A27ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsDeleteAssociatedContactsFromOpportunity474A1A27ErrorBody` | `act/errors/contacts_delete_associated_contacts_from_opportunity474_a1_a27_error.py` |

### client.contacts.contacts_delete_contact_59870332

- **Route**: `DELETE /api/contacts/{contactId}`
- **Signature**: `def contacts_delete_contact_59870332(contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ContactsDeleteContact59870332ErrorBody]`
- **Error**: `ContactsDeleteContact59870332ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ContactsDeleteContact59870332ErrorBody` | `act/errors/contacts_delete_contact59870332_error.py` |

### client.contacts.contacts_get_associated_contacts_from_company_34_a1_c438

- **Route**: `GET /api/companies/{companyId}/associated-contacts`
- **Signature**: `def contacts_get_associated_contacts_from_company_34_a1_c438(company_id: str, *, phone_format: PhoneFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`
- **Params**: `company_id` — path `companyId` · `phone_format` — query `phoneFormat`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsGetAssociatedContactsFromCompany34A1C438ErrorBody]`
- **Error**: `ContactsGetAssociatedContactsFromCompany34A1C438ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsGetAssociatedContactsFromCompany34A1C438ErrorBody` | `act/errors/contacts_get_associated_contacts_from_company34_a1_c438_error.py` |

### client.contacts.contacts_get_associated_contacts_from_custom_entity_6197_f6_e7

- **Route**: `GET /api/{entityName}/{id}/associated-contacts`
- **Signature**: `def contacts_get_associated_contacts_from_custom_entity_6197_f6_e7(entity_name: str, id_: str, *, phone_format: PhoneFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `entity_name`, `id_`
- **Params**: `entity_name` — path `entityName` · `id_` — path `id` · `phone_format` — query `phoneFormat`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsGetAssociatedContactsFromCustomEntity6197F6E7ErrorBody]`
- **Error**: `ContactsGetAssociatedContactsFromCustomEntity6197F6E7ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsGetAssociatedContactsFromCustomEntity6197F6E7ErrorBody` | `act/errors/contacts_get_associated_contacts_from_custom_entity6197_f6_e7_error.py` |

### client.contacts.contacts_get_associated_contacts_from_group_8_fb71684

- **Route**: `GET /api/groups/{groupId}/associated-contacts`
- **Signature**: `def contacts_get_associated_contacts_from_group_8_fb71684(group_id: str, *, phone_format: PhoneFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupId` · `phone_format` — query `phoneFormat`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsGetAssociatedContactsFromGroup8Fb71684ErrorBody]`
- **Error**: `ContactsGetAssociatedContactsFromGroup8Fb71684ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsGetAssociatedContactsFromGroup8Fb71684ErrorBody` | `act/errors/contacts_get_associated_contacts_from_group8_fb71684_error.py` |

### client.contacts.contacts_get_associated_contacts_from_opportunity_25342_ca2

- **Route**: `GET /api/opportunities/{opportunityId}/associated-contacts`
- **Signature**: `def contacts_get_associated_contacts_from_opportunity_25342_ca2(opportunity_id: str, *, phone_format: PhoneFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId` · `phone_format` — query `phoneFormat`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsGetAssociatedContactsFromOpportunity25342Ca2ErrorBody]`
- **Error**: `ContactsGetAssociatedContactsFromOpportunity25342Ca2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsGetAssociatedContactsFromOpportunity25342Ca2ErrorBody` | `act/errors/contacts_get_associated_contacts_from_opportunity25342_ca2_error.py` |

### client.contacts.contacts_get_contact_access_level_1_fd81_cbe

- **Route**: `GET /api/contacts/{contactId}/access`
- **Signature**: `def contacts_get_contact_access_level_1_fd81_cbe(contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId`
- **Returns (parsed)**: `ActWebApiModelsContactsAccessLevel`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsAccessLevel, ContactsGetContactAccessLevel1Fd81CbeErrorBody]`
- **Error**: `ContactsGetContactAccessLevel1Fd81CbeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsAccessLevel` | `act/models/act_web_api_models_contacts_access_level.py` |
| `ContactsGetContactAccessLevel1Fd81CbeErrorBody` | `act/errors/contacts_get_contact_access_level1_fd81_cbe_error.py` |

### client.contacts.contacts_get_contact_web_info_52862_aa8

- **Route**: `GET /api/contacts/webinfo`
- **Signature**: `def contacts_get_contact_web_info_52862_aa8(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsUsersWebInfo]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsUsersWebInfo], ContactsGetContactWebInfo52862Aa8ErrorBody]`
- **Error**: `ContactsGetContactWebInfo52862Aa8ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersWebInfo` | `act/models/act_web_api_models_users_web_info.py` |
| `ContactsGetContactWebInfo52862Aa8ErrorBody` | `act/errors/contacts_get_contact_web_info52862_aa8_error.py` |

### client.contacts.contacts_get_contact_e09_eb702

- **Route**: `GET /api/contacts/{contactId}`
- **Signature**: `def contacts_get_contact_e09_eb702(contact_id: str, *, phone_format: PhoneFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `phone_format` — query `phoneFormat`
- **Returns (parsed)**: `ActWebApiModelsContactsContactActWebApiContactsApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsGetContactE09Eb702ErrorBody]`
- **Error**: `ContactsGetContactE09Eb702ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsGetContactE09Eb702ErrorBody` | `act/errors/contacts_get_contact_e09_eb702_error.py` |

### client.contacts.contacts_get_contacts_by_group_array_1477_f23_b

- **Route**: `GET /api/group-contacts`
- **Signature**: `def contacts_get_contacts_by_group_array_1477_f23_b(*, ids: list[str] | None = None, phone_format: PhoneFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `ids` — query · `phone_format` — query `phoneFormat`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsGetContactsByGroupArray1477F23BErrorBody]`
- **Error**: `ContactsGetContactsByGroupArray1477F23BErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsGetContactsByGroupArray1477F23BErrorBody` | `act/errors/contacts_get_contacts_by_group_array1477_f23_b_error.py` |

### client.contacts.contacts_get_contacts_by_ids_55_f074_bd

- **Route**: `GET /api/contacts/by-ids`
- **Signature**: `def contacts_get_contacts_by_ids_55_f074_bd(ids: list[str], *, phone_format: PhoneFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ids`
- **Params**: `ids` — query · `phone_format` — query `phoneFormat`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsGetContactsByIds55F074BdErrorBody]`
- **Error**: `ContactsGetContactsByIds55F074BdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsGetContactsByIds55F074BdErrorBody` | `act/errors/contacts_get_contacts_by_ids55_f074_bd_error.py` |

### client.contacts.contacts_get_contacts_nearby_79_c9_a6_e2

- **Route**: `GET /api/contacts/nearby`
- **Signature**: `def contacts_get_contacts_nearby_79_c9_a6_e2(latitude: float, longitude: float, radius: int, *, phone_format: PhoneFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `latitude`, `longitude`, `radius`
- **Params**: `latitude` — query · `longitude` — query · `radius` — query · `phone_format` — query `phoneFormat`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsGetContactsNearby79C9A6E2ErrorBody]`
- **Error**: `ContactsGetContactsNearby79C9A6E2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsGetContactsNearby79C9A6E2ErrorBody` | `act/errors/contacts_get_contacts_nearby79_c9_a6_e2_error.py` |

### client.contacts.contacts_get_contacts_70_c5959_a

- **Route**: `GET /api/contacts`
- **Signature**: `def contacts_get_contacts_70_c5959_a(*, phone_format: PhoneFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `phone_format` — query `phoneFormat`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsGetContacts70C5959AErrorBody]`
- **Error**: `ContactsGetContacts70C5959AErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsGetContacts70C5959AErrorBody` | `act/errors/contacts_get_contacts70_c5959_a_error.py` |

### client.contacts.contacts_get_my_record_a9_bca3_eb

- **Route**: `GET /api/contacts/myrecord`
- **Signature**: `def contacts_get_my_record_a9_bca3_eb(*, phone_format: PhoneFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `phone_format` — query `phoneFormat`
- **Returns (parsed)**: `ActWebApiModelsContactsContactActWebApiContactsApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsGetMyRecordA9Bca3EbErrorBody]`
- **Error**: `ContactsGetMyRecordA9Bca3EbErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsGetMyRecordA9Bca3EbErrorBody` | `act/errors/contacts_get_my_record_a9_bca3_eb_error.py` |

### client.contacts.contacts_patch_contact_7296_ff7_d

- **Route**: `PATCH /api/contacts/{contactId}`
- **Signature**: `def contacts_patch_contact_7296_ff7_d(contact_id: str, *, phone_format: PhoneFormatOrStr | None = None, id_: str | None = None, id_status: str | None = None, is_user: bool | None = None, company: str | None = None, department: str | None = None, company_id: str | None = None, contact_type: str | None = None, name_prefix: str | None = None, first_name: str | None = None, middle_name: str | None = None, last_name: str | None = None, name_suffix: str | None = None, full_name: str | None = None, is_favorite: bool | None = None, is_imported: bool | None = None, import_date: RFC3339DateTime | None = None, is_private: bool | None = None, acl: str | None = None, last_results: str | None = None, last_email: RFC3339DateTime | None = None, last_attempt: RFC3339DateTime | None = None, last_reach: RFC3339DateTime | None = None, last_meeting: RFC3339DateTime | None = None, last_letter_sent: RFC3339DateTime | None = None, messenger_id: str | None = None, referred_by: str | None = None, salutation: str | None = None, job_title: str | None = None, ama_score: int | None = None, email_address: str | None = None, alt_email_address: str | None = None, personal_email_address: str | None = None, website: str | None = None, birthday: RFC3339DateTime | None = None, business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None, business_phone: str | None = None, business_extension: str | None = None, business_country_code: int | None = None, business_mask_format: str | None = None, mobile_phone: str | None = None, mobile_extension: str | None = None, mobile_country_code: int | None = None, mobile_mask_format: str | None = None, fax_phone: str | None = None, fax_extension: str | None = None, fax_country_code: int | None = None, fax_mask_format: str | None = None, home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None, home_phone: str | None = None, home_extension: str | None = None, home_country_code: int | None = None, home_mask_format: str | None = None, alternate_phone: str | None = None, alternate_extension: str | None = None, alternate_country_code: int | None = None, alternate_mask_format: str | None = None, pager_phone: str | None = None, pager_extension: str | None = None, pager_country_code: int | None = None, pager_mask_format: str | None = None, aem_opt_out: bool | None = None, aem_bounce_back: bool | None = None, record_manager_id: str | None = None, quickbooks_id: str | None = None, nylas_contact_id: str | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `phone_format` — query `phoneFormat` · `id_` — form field `id` · `id_status` — form field `idStatus` · `is_user` — form field `isUser` · `company` — form field · `department` — form field · `company_id` — form field `companyID` · `contact_type` — form field `contactType` · `name_prefix` — form field `namePrefix` · `first_name` — form field `firstName` · `middle_name` — form field `middleName` · `last_name` — form field `lastName` · `name_suffix` — form field `nameSuffix` · `full_name` — form field `fullName` · `is_favorite` — form field `isFavorite` · `is_imported` — form field `isImported` · `import_date` — form field `importDate` · `is_private` — form field `isPrivate` · `acl` — form field · `last_results` — form field `lastResults` · `last_email` — form field `lastEmail` · `last_attempt` — form field `lastAttempt` · `last_reach` — form field `lastReach` · `last_meeting` — form field `lastMeeting` · `last_letter_sent` — form field `lastLetterSent` · `messenger_id` — form field `messengerID` · `referred_by` — form field `referredBy` · `salutation` — form field · `job_title` — form field `jobTitle` · `ama_score` — form field `amaScore` · `email_address` — form field `emailAddress` · `alt_email_address` — form field `altEmailAddress` · `personal_email_address` — form field `personalEmailAddress` · `website` — form field · `birthday` — form field · `business_address` — form field `businessAddress` · `business_phone` — form field `businessPhone` · `business_extension` — form field `businessExtension` · `business_country_code` — form field `businessCountryCode` · `business_mask_format` — form field `businessMaskFormat` · `mobile_phone` — form field `mobilePhone` · `mobile_extension` — form field `mobileExtension` · `mobile_country_code` — form field `mobileCountryCode` · `mobile_mask_format` — form field `mobileMaskFormat` · `fax_phone` — form field `faxPhone` · `fax_extension` — form field `faxExtension` · `fax_country_code` — form field `faxCountryCode` · `fax_mask_format` — form field `faxMaskFormat` · `home_address` — form field `homeAddress` · `home_phone` — form field `homePhone` · `home_extension` — form field `homeExtension` · `home_country_code` — form field `homeCountryCode` · `home_mask_format` — form field `homeMaskFormat` · `alternate_phone` — form field `alternatePhone` · `alternate_extension` — form field `alternateExtension` · `alternate_country_code` — form field `alternateCountryCode` · `alternate_mask_format` — form field `alternateMaskFormat` · `pager_phone` — form field `pagerPhone` · `pager_extension` — form field `pagerExtension` · `pager_country_code` — form field `pagerCountryCode` · `pager_mask_format` — form field `pagerMaskFormat` · `aem_opt_out` — form field `aemOptOut` · `aem_bounce_back` — form field `aemBounceBack` · `record_manager_id` — form field `recordManagerID` · `quickbooks_id` — form field `quickbooksId` · `nylas_contact_id` — form field `nylasContactId` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsContactsContactActWebApiContactsApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsPatchContact7296Ff7DErrorBody]`
- **Error**: `ContactsPatchContact7296Ff7DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsAddressVariantHnjfvw` | `act/models/act_web_api_models_address_variant_hnjfvw.py` |
| `ActWebApiModelsAddressVariantHnjfvwDict` | `act/models/act_web_api_models_address_variant_hnjfvw.py` |
| `ActWebApiModelsAddressVariantBhwthg` | `act/models/act_web_api_models_address_variant_bhwthg.py` |
| `ActWebApiModelsAddressVariantBhwthgDict` | `act/models/act_web_api_models_address_variant_bhwthg.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsPatchContact7296Ff7DErrorBody` | `act/errors/contacts_patch_contact7296_ff7_d_error.py` |

### client.contacts.contacts_post_contact_03914590

- **Route**: `POST /api/contacts`
- **Signature**: `def contacts_post_contact_03914590(*, phone_format: PhoneFormatOrStr | None = None, id_: str | None = None, id_status: str | None = None, is_user: bool | None = None, company: str | None = None, department: str | None = None, company_id: str | None = None, contact_type: str | None = None, name_prefix: str | None = None, first_name: str | None = None, middle_name: str | None = None, last_name: str | None = None, name_suffix: str | None = None, full_name: str | None = None, is_favorite: bool | None = None, is_imported: bool | None = None, import_date: RFC3339DateTime | None = None, is_private: bool | None = None, acl: str | None = None, last_results: str | None = None, last_email: RFC3339DateTime | None = None, last_attempt: RFC3339DateTime | None = None, last_reach: RFC3339DateTime | None = None, last_meeting: RFC3339DateTime | None = None, last_letter_sent: RFC3339DateTime | None = None, messenger_id: str | None = None, referred_by: str | None = None, salutation: str | None = None, job_title: str | None = None, ama_score: int | None = None, email_address: str | None = None, alt_email_address: str | None = None, personal_email_address: str | None = None, website: str | None = None, birthday: RFC3339DateTime | None = None, business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None, business_phone: str | None = None, business_extension: str | None = None, business_country_code: int | None = None, business_mask_format: str | None = None, mobile_phone: str | None = None, mobile_extension: str | None = None, mobile_country_code: int | None = None, mobile_mask_format: str | None = None, fax_phone: str | None = None, fax_extension: str | None = None, fax_country_code: int | None = None, fax_mask_format: str | None = None, home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None, home_phone: str | None = None, home_extension: str | None = None, home_country_code: int | None = None, home_mask_format: str | None = None, alternate_phone: str | None = None, alternate_extension: str | None = None, alternate_country_code: int | None = None, alternate_mask_format: str | None = None, pager_phone: str | None = None, pager_extension: str | None = None, pager_country_code: int | None = None, pager_mask_format: str | None = None, aem_opt_out: bool | None = None, aem_bounce_back: bool | None = None, record_manager_id: str | None = None, quickbooks_id: str | None = None, nylas_contact_id: str | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `phone_format` — query `phoneFormat` · `id_` — form field `id` · `id_status` — form field `idStatus` · `is_user` — form field `isUser` · `company` — form field · `department` — form field · `company_id` — form field `companyID` · `contact_type` — form field `contactType` · `name_prefix` — form field `namePrefix` · `first_name` — form field `firstName` · `middle_name` — form field `middleName` · `last_name` — form field `lastName` · `name_suffix` — form field `nameSuffix` · `full_name` — form field `fullName` · `is_favorite` — form field `isFavorite` · `is_imported` — form field `isImported` · `import_date` — form field `importDate` · `is_private` — form field `isPrivate` · `acl` — form field · `last_results` — form field `lastResults` · `last_email` — form field `lastEmail` · `last_attempt` — form field `lastAttempt` · `last_reach` — form field `lastReach` · `last_meeting` — form field `lastMeeting` · `last_letter_sent` — form field `lastLetterSent` · `messenger_id` — form field `messengerID` · `referred_by` — form field `referredBy` · `salutation` — form field · `job_title` — form field `jobTitle` · `ama_score` — form field `amaScore` · `email_address` — form field `emailAddress` · `alt_email_address` — form field `altEmailAddress` · `personal_email_address` — form field `personalEmailAddress` · `website` — form field · `birthday` — form field · `business_address` — form field `businessAddress` · `business_phone` — form field `businessPhone` · `business_extension` — form field `businessExtension` · `business_country_code` — form field `businessCountryCode` · `business_mask_format` — form field `businessMaskFormat` · `mobile_phone` — form field `mobilePhone` · `mobile_extension` — form field `mobileExtension` · `mobile_country_code` — form field `mobileCountryCode` · `mobile_mask_format` — form field `mobileMaskFormat` · `fax_phone` — form field `faxPhone` · `fax_extension` — form field `faxExtension` · `fax_country_code` — form field `faxCountryCode` · `fax_mask_format` — form field `faxMaskFormat` · `home_address` — form field `homeAddress` · `home_phone` — form field `homePhone` · `home_extension` — form field `homeExtension` · `home_country_code` — form field `homeCountryCode` · `home_mask_format` — form field `homeMaskFormat` · `alternate_phone` — form field `alternatePhone` · `alternate_extension` — form field `alternateExtension` · `alternate_country_code` — form field `alternateCountryCode` · `alternate_mask_format` — form field `alternateMaskFormat` · `pager_phone` — form field `pagerPhone` · `pager_extension` — form field `pagerExtension` · `pager_country_code` — form field `pagerCountryCode` · `pager_mask_format` — form field `pagerMaskFormat` · `aem_opt_out` — form field `aemOptOut` · `aem_bounce_back` — form field `aemBounceBack` · `record_manager_id` — form field `recordManagerID` · `quickbooks_id` — form field `quickbooksId` · `nylas_contact_id` — form field `nylasContactId` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsContactsContactActWebApiContactsApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsPostContact03914590ErrorBody]`
- **Error**: `ContactsPostContact03914590ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsAddressVariantHnjfvw` | `act/models/act_web_api_models_address_variant_hnjfvw.py` |
| `ActWebApiModelsAddressVariantHnjfvwDict` | `act/models/act_web_api_models_address_variant_hnjfvw.py` |
| `ActWebApiModelsAddressVariantBhwthg` | `act/models/act_web_api_models_address_variant_bhwthg.py` |
| `ActWebApiModelsAddressVariantBhwthgDict` | `act/models/act_web_api_models_address_variant_bhwthg.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsPostContact03914590ErrorBody` | `act/errors/contacts_post_contact03914590_error.py` |

### client.contacts.contacts_put_associated_contacts_to_company_621_af2_e3

- **Route**: `PUT /api/companies/{companyId}/associated-contacts/{contactId}`
- **Signature**: `def contacts_put_associated_contacts_to_company_621_af2_e3(company_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`, `contact_id`
- **Params**: `company_id` — path `companyId` · `contact_id` — path `contactId`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsPutAssociatedContactsToCompany621Af2E3ErrorBody]`
- **Error**: `ContactsPutAssociatedContactsToCompany621Af2E3ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsPutAssociatedContactsToCompany621Af2E3ErrorBody` | `act/errors/contacts_put_associated_contacts_to_company621_af2_e3_error.py` |

### client.contacts.contacts_put_associated_contacts_to_company_aff2_f533

- **Route**: `PUT /api/companies/{companyId}/associated-contacts`
- **Signature**: `def contacts_put_associated_contacts_to_company_aff2_f533(company_id: str, *, phone_format: PhoneFormatOrStr | None = None, contacts: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`
- **Params**: `company_id` — path `companyId` · `phone_format` — query `phoneFormat` · `contacts` — form field
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsPutAssociatedContactsToCompanyAff2F533ErrorBody]`
- **Error**: `ContactsPutAssociatedContactsToCompanyAff2F533ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsPutAssociatedContactsToCompanyAff2F533ErrorBody` | `act/errors/contacts_put_associated_contacts_to_company_aff2_f533_error.py` |

### client.contacts.contacts_put_associated_contacts_to_group_4264268_c

- **Route**: `PUT /api/groups/{groupId}/associated-contacts`
- **Signature**: `def contacts_put_associated_contacts_to_group_4264268_c(group_id: str, *, phone_format: PhoneFormatOrStr | None = None, contacts: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupId` · `phone_format` — query `phoneFormat` · `contacts` — form field
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsPutAssociatedContactsToGroup4264268CErrorBody]`
- **Error**: `ContactsPutAssociatedContactsToGroup4264268CErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsPutAssociatedContactsToGroup4264268CErrorBody` | `act/errors/contacts_put_associated_contacts_to_group4264268_c_error.py` |

### client.contacts.contacts_put_associated_contacts_to_group_f1_ca97_f7

- **Route**: `PUT /api/groups/{groupId}/associated-contacts/{contactId}`
- **Signature**: `def contacts_put_associated_contacts_to_group_f1_ca97_f7(group_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`, `contact_id`
- **Params**: `group_id` — path `groupId` · `contact_id` — path `contactId`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsPutAssociatedContactsToGroupF1Ca97F7ErrorBody]`
- **Error**: `ContactsPutAssociatedContactsToGroupF1Ca97F7ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsPutAssociatedContactsToGroupF1Ca97F7ErrorBody` | `act/errors/contacts_put_associated_contacts_to_group_f1_ca97_f7_error.py` |

### client.contacts.contacts_put_associated_contacts_to_opportunity_098_f6405

- **Route**: `PUT /api/opportunities/{opportunityId}/associated-contacts/{contactId}`
- **Signature**: `def contacts_put_associated_contacts_to_opportunity_098_f6405(opportunity_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`, `contact_id`
- **Params**: `opportunity_id` — path `opportunityId` · `contact_id` — path `contactId`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsPutAssociatedContactsToOpportunity098F6405ErrorBody]`
- **Error**: `ContactsPutAssociatedContactsToOpportunity098F6405ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsPutAssociatedContactsToOpportunity098F6405ErrorBody` | `act/errors/contacts_put_associated_contacts_to_opportunity098_f6405_error.py` |

### client.contacts.contacts_put_associated_contacts_to_opportunity_c1_b26508

- **Route**: `PUT /api/opportunities/{opportunityId}/associated-contacts`
- **Signature**: `def contacts_put_associated_contacts_to_opportunity_c1_b26508(opportunity_id: str, *, contacts: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId` · `contacts` — form field
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsPutAssociatedContactsToOpportunityC1B26508ErrorBody]`
- **Error**: `ContactsPutAssociatedContactsToOpportunityC1B26508ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsPutAssociatedContactsToOpportunityC1B26508ErrorBody` | `act/errors/contacts_put_associated_contacts_to_opportunity_c1_b26508_error.py` |

### client.contacts.contacts_put_contact_accessors_626023_e8

- **Route**: `PUT /api/contacts/{contactId}/access`
- **Signature**: `def contacts_put_contact_accessors_626023_e8(contact_id: str, *, type_: TypeOrStr | None = None, accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `type_` — form field `type` · `accessors` — form field
- **Returns (parsed)**: `ActWebApiModelsContactsAccessLevel`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsAccessLevel, ContactsPutContactAccessors626023E8ErrorBody]`
- **Error**: `ContactsPutContactAccessors626023E8ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TypeOrStr` | `act/models/enums/type.py` |
| `ActWebApiModelsUsersAccessor` | `act/models/act_web_api_models_users_accessor.py` |
| `ActWebApiModelsUsersAccessorDict` | `act/models/act_web_api_models_users_accessor.py` |
| `ActWebApiModelsContactsAccessLevel` | `act/models/act_web_api_models_contacts_access_level.py` |
| `ContactsPutContactAccessors626023E8ErrorBody` | `act/errors/contacts_put_contact_accessors626023_e8_error.py` |

### client.contacts.contacts_put_contact_9_b5285_c5

- **Route**: `PUT /api/contacts/{contactId}`
- **Signature**: `def contacts_put_contact_9_b5285_c5(contact_id: str, *, phone_format: PhoneFormatOrStr | None = None, id_: str | None = None, id_status: str | None = None, is_user: bool | None = None, company: str | None = None, department: str | None = None, company_id: str | None = None, contact_type: str | None = None, name_prefix: str | None = None, first_name: str | None = None, middle_name: str | None = None, last_name: str | None = None, name_suffix: str | None = None, full_name: str | None = None, is_favorite: bool | None = None, is_imported: bool | None = None, import_date: RFC3339DateTime | None = None, is_private: bool | None = None, acl: str | None = None, last_results: str | None = None, last_email: RFC3339DateTime | None = None, last_attempt: RFC3339DateTime | None = None, last_reach: RFC3339DateTime | None = None, last_meeting: RFC3339DateTime | None = None, last_letter_sent: RFC3339DateTime | None = None, messenger_id: str | None = None, referred_by: str | None = None, salutation: str | None = None, job_title: str | None = None, ama_score: int | None = None, email_address: str | None = None, alt_email_address: str | None = None, personal_email_address: str | None = None, website: str | None = None, birthday: RFC3339DateTime | None = None, business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None, business_phone: str | None = None, business_extension: str | None = None, business_country_code: int | None = None, business_mask_format: str | None = None, mobile_phone: str | None = None, mobile_extension: str | None = None, mobile_country_code: int | None = None, mobile_mask_format: str | None = None, fax_phone: str | None = None, fax_extension: str | None = None, fax_country_code: int | None = None, fax_mask_format: str | None = None, home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None, home_phone: str | None = None, home_extension: str | None = None, home_country_code: int | None = None, home_mask_format: str | None = None, alternate_phone: str | None = None, alternate_extension: str | None = None, alternate_country_code: int | None = None, alternate_mask_format: str | None = None, pager_phone: str | None = None, pager_extension: str | None = None, pager_country_code: int | None = None, pager_mask_format: str | None = None, aem_opt_out: bool | None = None, aem_bounce_back: bool | None = None, record_manager_id: str | None = None, quickbooks_id: str | None = None, nylas_contact_id: str | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `phone_format` — query `phoneFormat` · `id_` — form field `id` · `id_status` — form field `idStatus` · `is_user` — form field `isUser` · `company` — form field · `department` — form field · `company_id` — form field `companyID` · `contact_type` — form field `contactType` · `name_prefix` — form field `namePrefix` · `first_name` — form field `firstName` · `middle_name` — form field `middleName` · `last_name` — form field `lastName` · `name_suffix` — form field `nameSuffix` · `full_name` — form field `fullName` · `is_favorite` — form field `isFavorite` · `is_imported` — form field `isImported` · `import_date` — form field `importDate` · `is_private` — form field `isPrivate` · `acl` — form field · `last_results` — form field `lastResults` · `last_email` — form field `lastEmail` · `last_attempt` — form field `lastAttempt` · `last_reach` — form field `lastReach` · `last_meeting` — form field `lastMeeting` · `last_letter_sent` — form field `lastLetterSent` · `messenger_id` — form field `messengerID` · `referred_by` — form field `referredBy` · `salutation` — form field · `job_title` — form field `jobTitle` · `ama_score` — form field `amaScore` · `email_address` — form field `emailAddress` · `alt_email_address` — form field `altEmailAddress` · `personal_email_address` — form field `personalEmailAddress` · `website` — form field · `birthday` — form field · `business_address` — form field `businessAddress` · `business_phone` — form field `businessPhone` · `business_extension` — form field `businessExtension` · `business_country_code` — form field `businessCountryCode` · `business_mask_format` — form field `businessMaskFormat` · `mobile_phone` — form field `mobilePhone` · `mobile_extension` — form field `mobileExtension` · `mobile_country_code` — form field `mobileCountryCode` · `mobile_mask_format` — form field `mobileMaskFormat` · `fax_phone` — form field `faxPhone` · `fax_extension` — form field `faxExtension` · `fax_country_code` — form field `faxCountryCode` · `fax_mask_format` — form field `faxMaskFormat` · `home_address` — form field `homeAddress` · `home_phone` — form field `homePhone` · `home_extension` — form field `homeExtension` · `home_country_code` — form field `homeCountryCode` · `home_mask_format` — form field `homeMaskFormat` · `alternate_phone` — form field `alternatePhone` · `alternate_extension` — form field `alternateExtension` · `alternate_country_code` — form field `alternateCountryCode` · `alternate_mask_format` — form field `alternateMaskFormat` · `pager_phone` — form field `pagerPhone` · `pager_extension` — form field `pagerExtension` · `pager_country_code` — form field `pagerCountryCode` · `pager_mask_format` — form field `pagerMaskFormat` · `aem_opt_out` — form field `aemOptOut` · `aem_bounce_back` — form field `aemBounceBack` · `record_manager_id` — form field `recordManagerID` · `quickbooks_id` — form field `quickbooksId` · `nylas_contact_id` — form field `nylasContactId` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsContactsContactActWebApiContactsApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsPutContact9B5285C5ErrorBody]`
- **Error**: `ContactsPutContact9B5285C5ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsAddressVariantHnjfvw` | `act/models/act_web_api_models_address_variant_hnjfvw.py` |
| `ActWebApiModelsAddressVariantHnjfvwDict` | `act/models/act_web_api_models_address_variant_hnjfvw.py` |
| `ActWebApiModelsAddressVariantBhwthg` | `act/models/act_web_api_models_address_variant_bhwthg.py` |
| `ActWebApiModelsAddressVariantBhwthgDict` | `act/models/act_web_api_models_address_variant_bhwthg.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsPutContact9B5285C5ErrorBody` | `act/errors/contacts_put_contact9_b5285_c5_error.py` |

### client.contacts.contacts_put_duplicate_contacts_5_bfa5_e9_a

- **Route**: `PUT /api/contacts/duplicate`
- **Signature**: `def contacts_put_duplicate_contacts_5_bfa5_e9_a(*, primary_fields: bool | None = None, contacts: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `primary_fields` — query `primaryFields` · `contacts` — form field
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsPutDuplicateContacts5Bfa5E9AErrorBody]`
- **Error**: `ContactsPutDuplicateContacts5Bfa5E9AErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsPutDuplicateContacts5Bfa5E9AErrorBody` | `act/errors/contacts_put_duplicate_contacts5_bfa5_e9_a_error.py` |

### client.contacts.contacts_put_duplicate_contacts_a9_b3_d92_a

- **Route**: `PUT /api/contacts/{contactId}/duplicate`
- **Signature**: `def contacts_put_duplicate_contacts_a9_b3_d92_a(contact_id: str, *, primary_fields: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `primary_fields` — query `primaryFields`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsPutDuplicateContactsA9B3D92AErrorBody]`
- **Error**: `ContactsPutDuplicateContactsA9B3D92AErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsPutDuplicateContactsA9B3D92AErrorBody` | `act/errors/contacts_put_duplicate_contacts_a9_b3_d92_a_error.py` |

### client.contacts.contacts_put_hot_lead_subscription_2249_f5_f4

- **Route**: `PUT /api/contacts/{contactId}/hotlead-subscription`
- **Signature**: `def contacts_put_hot_lead_subscription_2249_f5_f4(contact_id: str, *, active: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `active` — query
- **Returns (parsed)**: `ActWebApiModelsContactsContactActWebApiContactsApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsPutHotLeadSubscription2249F5F4ErrorBody]`
- **Error**: `ContactsPutHotLeadSubscription2249F5F4ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `ContactsPutHotLeadSubscription2249F5F4ErrorBody` | `act/errors/contacts_put_hot_lead_subscription2249_f5_f4_error.py` |

### client.contacts.contacts_put_web_info_802_ba403

- **Route**: `PUT /api/contacts/webinfo/{id}/HyperLink/{linkId}`
- **Signature**: `def contacts_put_web_info_802_ba403(id_template: str, link_id: str, *, id_: str | None = None, name: str | None = None, href: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`, `link_id`
- **Params**: `id_template` — path `id` · `link_id` — path `linkId` · `id_` — form field `id` · `name` — form field · `href` — form field
- **Returns (parsed)**: `ActWebApiModelsContactsAccessLevel`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsAccessLevel, ContactsPutWebInfo802Ba403ErrorBody]`
- **Error**: `ContactsPutWebInfo802Ba403ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsAccessLevel` | `act/models/act_web_api_models_contacts_access_level.py` |
| `ContactsPutWebInfo802Ba403ErrorBody` | `act/errors/contacts_put_web_info802_ba403_error.py` |

