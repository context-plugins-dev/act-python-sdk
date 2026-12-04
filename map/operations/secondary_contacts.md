<!-- Generated file — do not edit; regenerated with the SDK. -->

# SecondaryContacts — operations

Accessor: `client.secondary_contacts` · Source: `act/apis/secondary_contacts.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.secondary_contacts.secondary_contacts_delete_33369209

- **Route**: `DELETE /api/contacts/{contactId}/secondary-contacts/{id}`
- **Signature**: `def secondary_contacts_delete_33369209(contact_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`, `id_`
- **Params**: `contact_id` — path `contactId` · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SecondaryContactsDelete33369209ErrorBody]`
- **Error**: `SecondaryContactsDelete33369209ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `SecondaryContactsDelete33369209ErrorBody` | `act/errors/secondary_contacts_delete33369209_error.py` |

### client.secondary_contacts.secondary_contacts_get_5_ae7_c09_d

- **Route**: `GET /api/contacts/{contactId}/secondary-contacts/{id}`
- **Signature**: `def secondary_contacts_get_5_ae7_c09_d(contact_id: str, id_: str, *, phone_format: PhoneFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`, `id_`
- **Params**: `contact_id` — path `contactId` · `id_` — path `id` · `phone_format` — query `phoneFormat`
- **Returns (parsed)**: `ActWebApiModelsContactsContactActWebApiContactsApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, SecondaryContactsGet5Ae7C09DErrorBody]`
- **Error**: `SecondaryContactsGet5Ae7C09DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `SecondaryContactsGet5Ae7C09DErrorBody` | `act/errors/secondary_contacts_get5_ae7_c09_d_error.py` |

### client.secondary_contacts.secondary_contacts_get_cd9_bb980

- **Route**: `GET /api/contacts/{contactId}/secondary-contacts`
- **Signature**: `def secondary_contacts_get_cd9_bb980(contact_id: str, *, phone_format: PhoneFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `phone_format` — query `phoneFormat`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiContactsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], SecondaryContactsGetCd9Bb980ErrorBody]`
- **Error**: `SecondaryContactsGetCd9Bb980ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `SecondaryContactsGetCd9Bb980ErrorBody` | `act/errors/secondary_contacts_get_cd9_bb980_error.py` |

### client.secondary_contacts.secondary_contacts_patch_29_cc2_e85

- **Route**: `PATCH /api/contacts/{contactId}/secondary-contacts/{id}`
- **Signature**: `def secondary_contacts_patch_29_cc2_e85(contact_id: str, id_template: str, *, phone_format: PhoneFormatOrStr | None = None, id_: str | None = None, id_status: str | None = None, is_user: bool | None = None, company: str | None = None, department: str | None = None, company_id: str | None = None, contact_type: str | None = None, name_prefix: str | None = None, first_name: str | None = None, middle_name: str | None = None, last_name: str | None = None, name_suffix: str | None = None, full_name: str | None = None, is_favorite: bool | None = None, is_imported: bool | None = None, import_date: RFC3339DateTime | None = None, is_private: bool | None = None, acl: str | None = None, last_results: str | None = None, last_email: RFC3339DateTime | None = None, last_attempt: RFC3339DateTime | None = None, last_reach: RFC3339DateTime | None = None, last_meeting: RFC3339DateTime | None = None, last_letter_sent: RFC3339DateTime | None = None, messenger_id: str | None = None, referred_by: str | None = None, salutation: str | None = None, job_title: str | None = None, ama_score: int | None = None, email_address: str | None = None, alt_email_address: str | None = None, personal_email_address: str | None = None, website: str | None = None, birthday: RFC3339DateTime | None = None, business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None, business_phone: str | None = None, business_extension: str | None = None, business_country_code: int | None = None, business_mask_format: str | None = None, mobile_phone: str | None = None, mobile_extension: str | None = None, mobile_country_code: int | None = None, mobile_mask_format: str | None = None, fax_phone: str | None = None, fax_extension: str | None = None, fax_country_code: int | None = None, fax_mask_format: str | None = None, home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None, home_phone: str | None = None, home_extension: str | None = None, home_country_code: int | None = None, home_mask_format: str | None = None, alternate_phone: str | None = None, alternate_extension: str | None = None, alternate_country_code: int | None = None, alternate_mask_format: str | None = None, pager_phone: str | None = None, pager_extension: str | None = None, pager_country_code: int | None = None, pager_mask_format: str | None = None, aem_opt_out: bool | None = None, aem_bounce_back: bool | None = None, record_manager_id: str | None = None, quickbooks_id: str | None = None, nylas_contact_id: str | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`, `id_template`
- **Params**: `contact_id` — path `contactId` · `id_template` — path `id` · `phone_format` — query `phoneFormat` · `id_` — form field `id` · `id_status` — form field `idStatus` · `is_user` — form field `isUser` · `company` — form field · `department` — form field · `company_id` — form field `companyID` · `contact_type` — form field `contactType` · `name_prefix` — form field `namePrefix` · `first_name` — form field `firstName` · `middle_name` — form field `middleName` · `last_name` — form field `lastName` · `name_suffix` — form field `nameSuffix` · `full_name` — form field `fullName` · `is_favorite` — form field `isFavorite` · `is_imported` — form field `isImported` · `import_date` — form field `importDate` · `is_private` — form field `isPrivate` · `acl` — form field · `last_results` — form field `lastResults` · `last_email` — form field `lastEmail` · `last_attempt` — form field `lastAttempt` · `last_reach` — form field `lastReach` · `last_meeting` — form field `lastMeeting` · `last_letter_sent` — form field `lastLetterSent` · `messenger_id` — form field `messengerID` · `referred_by` — form field `referredBy` · `salutation` — form field · `job_title` — form field `jobTitle` · `ama_score` — form field `amaScore` · `email_address` — form field `emailAddress` · `alt_email_address` — form field `altEmailAddress` · `personal_email_address` — form field `personalEmailAddress` · `website` — form field · `birthday` — form field · `business_address` — form field `businessAddress` · `business_phone` — form field `businessPhone` · `business_extension` — form field `businessExtension` · `business_country_code` — form field `businessCountryCode` · `business_mask_format` — form field `businessMaskFormat` · `mobile_phone` — form field `mobilePhone` · `mobile_extension` — form field `mobileExtension` · `mobile_country_code` — form field `mobileCountryCode` · `mobile_mask_format` — form field `mobileMaskFormat` · `fax_phone` — form field `faxPhone` · `fax_extension` — form field `faxExtension` · `fax_country_code` — form field `faxCountryCode` · `fax_mask_format` — form field `faxMaskFormat` · `home_address` — form field `homeAddress` · `home_phone` — form field `homePhone` · `home_extension` — form field `homeExtension` · `home_country_code` — form field `homeCountryCode` · `home_mask_format` — form field `homeMaskFormat` · `alternate_phone` — form field `alternatePhone` · `alternate_extension` — form field `alternateExtension` · `alternate_country_code` — form field `alternateCountryCode` · `alternate_mask_format` — form field `alternateMaskFormat` · `pager_phone` — form field `pagerPhone` · `pager_extension` — form field `pagerExtension` · `pager_country_code` — form field `pagerCountryCode` · `pager_mask_format` — form field `pagerMaskFormat` · `aem_opt_out` — form field `aemOptOut` · `aem_bounce_back` — form field `aemBounceBack` · `record_manager_id` — form field `recordManagerID` · `quickbooks_id` — form field `quickbooksId` · `nylas_contact_id` — form field `nylasContactId` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsContactsContactActWebApiContactsApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, SecondaryContactsPatch29Cc2E85ErrorBody]`
- **Error**: `SecondaryContactsPatch29Cc2E85ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsAddressVariantHnjfvw` | `act/models/act_web_api_models_address_variant_hnjfvw.py` |
| `ActWebApiModelsAddressVariantHnjfvwDict` | `act/models/act_web_api_models_address_variant_hnjfvw.py` |
| `ActWebApiModelsAddressVariantBhwthg` | `act/models/act_web_api_models_address_variant_bhwthg.py` |
| `ActWebApiModelsAddressVariantBhwthgDict` | `act/models/act_web_api_models_address_variant_bhwthg.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `SecondaryContactsPatch29Cc2E85ErrorBody` | `act/errors/secondary_contacts_patch29_cc2_e85_error.py` |

### client.secondary_contacts.secondary_contacts_post_c7_cbe102

- **Route**: `POST /api/contacts/{contactId}/secondary-contacts`
- **Signature**: `def secondary_contacts_post_c7_cbe102(contact_id: str, *, phone_format: PhoneFormatOrStr | None = None, id_: str | None = None, id_status: str | None = None, is_user: bool | None = None, company: str | None = None, department: str | None = None, company_id: str | None = None, contact_type: str | None = None, name_prefix: str | None = None, first_name: str | None = None, middle_name: str | None = None, last_name: str | None = None, name_suffix: str | None = None, full_name: str | None = None, is_favorite: bool | None = None, is_imported: bool | None = None, import_date: RFC3339DateTime | None = None, is_private: bool | None = None, acl: str | None = None, last_results: str | None = None, last_email: RFC3339DateTime | None = None, last_attempt: RFC3339DateTime | None = None, last_reach: RFC3339DateTime | None = None, last_meeting: RFC3339DateTime | None = None, last_letter_sent: RFC3339DateTime | None = None, messenger_id: str | None = None, referred_by: str | None = None, salutation: str | None = None, job_title: str | None = None, ama_score: int | None = None, email_address: str | None = None, alt_email_address: str | None = None, personal_email_address: str | None = None, website: str | None = None, birthday: RFC3339DateTime | None = None, business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None, business_phone: str | None = None, business_extension: str | None = None, business_country_code: int | None = None, business_mask_format: str | None = None, mobile_phone: str | None = None, mobile_extension: str | None = None, mobile_country_code: int | None = None, mobile_mask_format: str | None = None, fax_phone: str | None = None, fax_extension: str | None = None, fax_country_code: int | None = None, fax_mask_format: str | None = None, home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None, home_phone: str | None = None, home_extension: str | None = None, home_country_code: int | None = None, home_mask_format: str | None = None, alternate_phone: str | None = None, alternate_extension: str | None = None, alternate_country_code: int | None = None, alternate_mask_format: str | None = None, pager_phone: str | None = None, pager_extension: str | None = None, pager_country_code: int | None = None, pager_mask_format: str | None = None, aem_opt_out: bool | None = None, aem_bounce_back: bool | None = None, record_manager_id: str | None = None, quickbooks_id: str | None = None, nylas_contact_id: str | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `phone_format` — query `phoneFormat` · `id_` — form field `id` · `id_status` — form field `idStatus` · `is_user` — form field `isUser` · `company` — form field · `department` — form field · `company_id` — form field `companyID` · `contact_type` — form field `contactType` · `name_prefix` — form field `namePrefix` · `first_name` — form field `firstName` · `middle_name` — form field `middleName` · `last_name` — form field `lastName` · `name_suffix` — form field `nameSuffix` · `full_name` — form field `fullName` · `is_favorite` — form field `isFavorite` · `is_imported` — form field `isImported` · `import_date` — form field `importDate` · `is_private` — form field `isPrivate` · `acl` — form field · `last_results` — form field `lastResults` · `last_email` — form field `lastEmail` · `last_attempt` — form field `lastAttempt` · `last_reach` — form field `lastReach` · `last_meeting` — form field `lastMeeting` · `last_letter_sent` — form field `lastLetterSent` · `messenger_id` — form field `messengerID` · `referred_by` — form field `referredBy` · `salutation` — form field · `job_title` — form field `jobTitle` · `ama_score` — form field `amaScore` · `email_address` — form field `emailAddress` · `alt_email_address` — form field `altEmailAddress` · `personal_email_address` — form field `personalEmailAddress` · `website` — form field · `birthday` — form field · `business_address` — form field `businessAddress` · `business_phone` — form field `businessPhone` · `business_extension` — form field `businessExtension` · `business_country_code` — form field `businessCountryCode` · `business_mask_format` — form field `businessMaskFormat` · `mobile_phone` — form field `mobilePhone` · `mobile_extension` — form field `mobileExtension` · `mobile_country_code` — form field `mobileCountryCode` · `mobile_mask_format` — form field `mobileMaskFormat` · `fax_phone` — form field `faxPhone` · `fax_extension` — form field `faxExtension` · `fax_country_code` — form field `faxCountryCode` · `fax_mask_format` — form field `faxMaskFormat` · `home_address` — form field `homeAddress` · `home_phone` — form field `homePhone` · `home_extension` — form field `homeExtension` · `home_country_code` — form field `homeCountryCode` · `home_mask_format` — form field `homeMaskFormat` · `alternate_phone` — form field `alternatePhone` · `alternate_extension` — form field `alternateExtension` · `alternate_country_code` — form field `alternateCountryCode` · `alternate_mask_format` — form field `alternateMaskFormat` · `pager_phone` — form field `pagerPhone` · `pager_extension` — form field `pagerExtension` · `pager_country_code` — form field `pagerCountryCode` · `pager_mask_format` — form field `pagerMaskFormat` · `aem_opt_out` — form field `aemOptOut` · `aem_bounce_back` — form field `aemBounceBack` · `record_manager_id` — form field `recordManagerID` · `quickbooks_id` — form field `quickbooksId` · `nylas_contact_id` — form field `nylasContactId` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsContactsContactActWebApiContactsApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, SecondaryContactsPostC7Cbe102ErrorBody]`
- **Error**: `SecondaryContactsPostC7Cbe102ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsAddressVariantHnjfvw` | `act/models/act_web_api_models_address_variant_hnjfvw.py` |
| `ActWebApiModelsAddressVariantHnjfvwDict` | `act/models/act_web_api_models_address_variant_hnjfvw.py` |
| `ActWebApiModelsAddressVariantBhwthg` | `act/models/act_web_api_models_address_variant_bhwthg.py` |
| `ActWebApiModelsAddressVariantBhwthgDict` | `act/models/act_web_api_models_address_variant_bhwthg.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `SecondaryContactsPostC7Cbe102ErrorBody` | `act/errors/secondary_contacts_post_c7_cbe102_error.py` |

### client.secondary_contacts.secondary_contacts_put_promote_baf24408

- **Route**: `PUT /api/contacts/{contactId}/secondary-contacts/{id}/promote`
- **Signature**: `def secondary_contacts_put_promote_baf24408(contact_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`, `id_`
- **Params**: `contact_id` — path `contactId` · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SecondaryContactsPutPromoteBaf24408ErrorBody]`
- **Error**: `SecondaryContactsPutPromoteBaf24408ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `SecondaryContactsPutPromoteBaf24408ErrorBody` | `act/errors/secondary_contacts_put_promote_baf24408_error.py` |

### client.secondary_contacts.secondary_contacts_put_5975_aaf3

- **Route**: `PUT /api/contacts/{contactId}/secondary-contacts/{id}`
- **Signature**: `def secondary_contacts_put_5975_aaf3(contact_id: str, id_template: str, *, phone_format: PhoneFormatOrStr | None = None, id_: str | None = None, id_status: str | None = None, is_user: bool | None = None, company: str | None = None, department: str | None = None, company_id: str | None = None, contact_type: str | None = None, name_prefix: str | None = None, first_name: str | None = None, middle_name: str | None = None, last_name: str | None = None, name_suffix: str | None = None, full_name: str | None = None, is_favorite: bool | None = None, is_imported: bool | None = None, import_date: RFC3339DateTime | None = None, is_private: bool | None = None, acl: str | None = None, last_results: str | None = None, last_email: RFC3339DateTime | None = None, last_attempt: RFC3339DateTime | None = None, last_reach: RFC3339DateTime | None = None, last_meeting: RFC3339DateTime | None = None, last_letter_sent: RFC3339DateTime | None = None, messenger_id: str | None = None, referred_by: str | None = None, salutation: str | None = None, job_title: str | None = None, ama_score: int | None = None, email_address: str | None = None, alt_email_address: str | None = None, personal_email_address: str | None = None, website: str | None = None, birthday: RFC3339DateTime | None = None, business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None, business_phone: str | None = None, business_extension: str | None = None, business_country_code: int | None = None, business_mask_format: str | None = None, mobile_phone: str | None = None, mobile_extension: str | None = None, mobile_country_code: int | None = None, mobile_mask_format: str | None = None, fax_phone: str | None = None, fax_extension: str | None = None, fax_country_code: int | None = None, fax_mask_format: str | None = None, home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None, home_phone: str | None = None, home_extension: str | None = None, home_country_code: int | None = None, home_mask_format: str | None = None, alternate_phone: str | None = None, alternate_extension: str | None = None, alternate_country_code: int | None = None, alternate_mask_format: str | None = None, pager_phone: str | None = None, pager_extension: str | None = None, pager_country_code: int | None = None, pager_mask_format: str | None = None, aem_opt_out: bool | None = None, aem_bounce_back: bool | None = None, record_manager_id: str | None = None, quickbooks_id: str | None = None, nylas_contact_id: str | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`, `id_template`
- **Params**: `contact_id` — path `contactId` · `id_template` — path `id` · `phone_format` — query `phoneFormat` · `id_` — form field `id` · `id_status` — form field `idStatus` · `is_user` — form field `isUser` · `company` — form field · `department` — form field · `company_id` — form field `companyID` · `contact_type` — form field `contactType` · `name_prefix` — form field `namePrefix` · `first_name` — form field `firstName` · `middle_name` — form field `middleName` · `last_name` — form field `lastName` · `name_suffix` — form field `nameSuffix` · `full_name` — form field `fullName` · `is_favorite` — form field `isFavorite` · `is_imported` — form field `isImported` · `import_date` — form field `importDate` · `is_private` — form field `isPrivate` · `acl` — form field · `last_results` — form field `lastResults` · `last_email` — form field `lastEmail` · `last_attempt` — form field `lastAttempt` · `last_reach` — form field `lastReach` · `last_meeting` — form field `lastMeeting` · `last_letter_sent` — form field `lastLetterSent` · `messenger_id` — form field `messengerID` · `referred_by` — form field `referredBy` · `salutation` — form field · `job_title` — form field `jobTitle` · `ama_score` — form field `amaScore` · `email_address` — form field `emailAddress` · `alt_email_address` — form field `altEmailAddress` · `personal_email_address` — form field `personalEmailAddress` · `website` — form field · `birthday` — form field · `business_address` — form field `businessAddress` · `business_phone` — form field `businessPhone` · `business_extension` — form field `businessExtension` · `business_country_code` — form field `businessCountryCode` · `business_mask_format` — form field `businessMaskFormat` · `mobile_phone` — form field `mobilePhone` · `mobile_extension` — form field `mobileExtension` · `mobile_country_code` — form field `mobileCountryCode` · `mobile_mask_format` — form field `mobileMaskFormat` · `fax_phone` — form field `faxPhone` · `fax_extension` — form field `faxExtension` · `fax_country_code` — form field `faxCountryCode` · `fax_mask_format` — form field `faxMaskFormat` · `home_address` — form field `homeAddress` · `home_phone` — form field `homePhone` · `home_extension` — form field `homeExtension` · `home_country_code` — form field `homeCountryCode` · `home_mask_format` — form field `homeMaskFormat` · `alternate_phone` — form field `alternatePhone` · `alternate_extension` — form field `alternateExtension` · `alternate_country_code` — form field `alternateCountryCode` · `alternate_mask_format` — form field `alternateMaskFormat` · `pager_phone` — form field `pagerPhone` · `pager_extension` — form field `pagerExtension` · `pager_country_code` — form field `pagerCountryCode` · `pager_mask_format` — form field `pagerMaskFormat` · `aem_opt_out` — form field `aemOptOut` · `aem_bounce_back` — form field `aemBounceBack` · `record_manager_id` — form field `recordManagerID` · `quickbooks_id` — form field `quickbooksId` · `nylas_contact_id` — form field `nylasContactId` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsContactsContactActWebApiContactsApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, SecondaryContactsPut5975Aaf3ErrorBody]`
- **Error**: `SecondaryContactsPut5975Aaf3ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsAddressVariantHnjfvw` | `act/models/act_web_api_models_address_variant_hnjfvw.py` |
| `ActWebApiModelsAddressVariantHnjfvwDict` | `act/models/act_web_api_models_address_variant_hnjfvw.py` |
| `ActWebApiModelsAddressVariantBhwthg` | `act/models/act_web_api_models_address_variant_bhwthg.py` |
| `ActWebApiModelsAddressVariantBhwthgDict` | `act/models/act_web_api_models_address_variant_bhwthg.py` |
| `ActWebApiModelsContactsContactActWebApiContactsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_contacts_api.py` |
| `SecondaryContactsPut5975Aaf3ErrorBody` | `act/errors/secondary_contacts_put5975_aaf3_error.py` |

