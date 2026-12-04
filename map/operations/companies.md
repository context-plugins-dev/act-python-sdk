<!-- Generated file — do not edit; regenerated with the SDK. -->

# Companies — operations

Accessor: `client.companies` · Source: `act/apis/companies.py` · 23 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.companies.companies_delete_associated_companies_from_contact_e46_f5427

- **Route**: `DELETE /api/contacts/{contactId}/associated-companies`
- **Signature**: `def companies_delete_associated_companies_from_contact_e46_f5427(contact_id: str, *, companies: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `companies` — form field
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CompaniesDeleteAssociatedCompaniesFromContactE46F5427ErrorBody]`
- **Error**: `CompaniesDeleteAssociatedCompaniesFromContactE46F5427ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesDeleteAssociatedCompaniesFromContactE46F5427ErrorBody` | `act/errors/companies_delete_associated_companies_from_contact_e46_f5427_error.py` |

### client.companies.companies_delete_associated_companies_from_contact_f2_baec23

- **Route**: `DELETE /api/contacts/{contactId}/associated-companies/{companyId}`
- **Signature**: `def companies_delete_associated_companies_from_contact_f2_baec23(contact_id: str, company_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`, `company_id`
- **Params**: `contact_id` — path `contactId` · `company_id` — path `companyId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CompaniesDeleteAssociatedCompaniesFromContactF2Baec23ErrorBody]`
- **Error**: `CompaniesDeleteAssociatedCompaniesFromContactF2Baec23ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesDeleteAssociatedCompaniesFromContactF2Baec23ErrorBody` | `act/errors/companies_delete_associated_companies_from_contact_f2_baec23_error.py` |

### client.companies.companies_delete_associated_companies_from_opportunity_5_a36_c037

- **Route**: `DELETE /api/opportunities/{opportunityId}/associated-companies/{companyId}`
- **Signature**: `def companies_delete_associated_companies_from_opportunity_5_a36_c037(opportunity_id: str, company_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`, `company_id`
- **Params**: `opportunity_id` — path `opportunityId` · `company_id` — path `companyId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CompaniesDeleteAssociatedCompaniesFromOpportunity5A36C037ErrorBody]`
- **Error**: `CompaniesDeleteAssociatedCompaniesFromOpportunity5A36C037ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesDeleteAssociatedCompaniesFromOpportunity5A36C037ErrorBody` | `act/errors/companies_delete_associated_companies_from_opportunity5_a36_c037_error.py` |

### client.companies.companies_delete_associated_companies_from_opportunity_c7536000

- **Route**: `DELETE /api/opportunities/{opportunityId}/associated-companies`
- **Signature**: `def companies_delete_associated_companies_from_opportunity_c7536000(opportunity_id: str, *, companies: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId` · `companies` — form field
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CompaniesDeleteAssociatedCompaniesFromOpportunityC7536000ErrorBody]`
- **Error**: `CompaniesDeleteAssociatedCompaniesFromOpportunityC7536000ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesDeleteAssociatedCompaniesFromOpportunityC7536000ErrorBody` | `act/errors/companies_delete_associated_companies_from_opportunity_c7536000_error.py` |

### client.companies.companies_delete_company_b5_d7_c6_b0

- **Route**: `DELETE /api/companies/{companyId}`
- **Signature**: `def companies_delete_company_b5_d7_c6_b0(company_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`
- **Params**: `company_id` — path `companyId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CompaniesDeleteCompanyB5D7C6B0ErrorBody]`
- **Error**: `CompaniesDeleteCompanyB5D7C6B0ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `CompaniesDeleteCompanyB5D7C6B0ErrorBody` | `act/errors/companies_delete_company_b5_d7_c6_b0_error.py` |

### client.companies.companies_get_associated_companies_by_contact_87388_c7_a

- **Route**: `GET /api/contacts/{contactId}/associated-companies`
- **Signature**: `def companies_get_associated_companies_by_contact_87388_c7_a(contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId`
- **Returns (parsed)**: `list[ActWebApiModelsCompaniesCompany]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsCompaniesCompany], CompaniesGetAssociatedCompaniesByContact87388C7AErrorBody]`
- **Error**: `CompaniesGetAssociatedCompaniesByContact87388C7AErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCompaniesCompany` | `act/models/act_web_api_models_companies_company.py` |
| `CompaniesGetAssociatedCompaniesByContact87388C7AErrorBody` | `act/errors/companies_get_associated_companies_by_contact87388_c7_a_error.py` |

### client.companies.companies_get_associated_companies_from_activity_67_cdae40

- **Route**: `GET /api/activities/{activityId}/associated-companies`
- **Signature**: `def companies_get_associated_companies_from_activity_67_cdae40(activity_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `activity_id`
- **Params**: `activity_id` — path `activityId`
- **Returns (parsed)**: `list[ActWebApiModelsCompaniesCompany]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsCompaniesCompany], CompaniesGetAssociatedCompaniesFromActivity67Cdae40ErrorBody]`
- **Error**: `CompaniesGetAssociatedCompaniesFromActivity67Cdae40ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCompaniesCompany` | `act/models/act_web_api_models_companies_company.py` |
| `CompaniesGetAssociatedCompaniesFromActivity67Cdae40ErrorBody` | `act/errors/companies_get_associated_companies_from_activity67_cdae40_error.py` |

### client.companies.companies_get_associated_companies_from_custom_entity_86_bb9475

- **Route**: `GET /api/{entityName}/{id}/associated-companies`
- **Signature**: `def companies_get_associated_companies_from_custom_entity_86_bb9475(entity_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `entity_name`, `id_`
- **Params**: `entity_name` — path `entityName` · `id_` — path `id`
- **Returns (parsed)**: `list[ActWebApiModelsCompaniesCompany]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsCompaniesCompany], CompaniesGetAssociatedCompaniesFromCustomEntity86Bb9475ErrorBody]`
- **Error**: `CompaniesGetAssociatedCompaniesFromCustomEntity86Bb9475ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCompaniesCompany` | `act/models/act_web_api_models_companies_company.py` |
| `CompaniesGetAssociatedCompaniesFromCustomEntity86Bb9475ErrorBody` | `act/errors/companies_get_associated_companies_from_custom_entity86_bb9475_error.py` |

### client.companies.companies_get_associated_companies_from_opportunity_2_e5_b3_f85

- **Route**: `GET /api/opportunities/{opportunityId}/associated-companies`
- **Signature**: `def companies_get_associated_companies_from_opportunity_2_e5_b3_f85(opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId`
- **Returns (parsed)**: `list[ActWebApiModelsCompaniesCompany]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsCompaniesCompany], CompaniesGetAssociatedCompaniesFromOpportunity2E5B3F85ErrorBody]`
- **Error**: `CompaniesGetAssociatedCompaniesFromOpportunity2E5B3F85ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCompaniesCompany` | `act/models/act_web_api_models_companies_company.py` |
| `CompaniesGetAssociatedCompaniesFromOpportunity2E5B3F85ErrorBody` | `act/errors/companies_get_associated_companies_from_opportunity2_e5_b3_f85_error.py` |

### client.companies.companies_get_companies_bf3259_e6

- **Route**: `GET /api/companies`
- **Signature**: `def companies_get_companies_bf3259_e6(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsCompaniesCompany]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsCompaniesCompany], CompaniesGetCompaniesBf3259E6ErrorBody]`
- **Error**: `CompaniesGetCompaniesBf3259E6ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCompaniesCompany` | `act/models/act_web_api_models_companies_company.py` |
| `CompaniesGetCompaniesBf3259E6ErrorBody` | `act/errors/companies_get_companies_bf3259_e6_error.py` |

### client.companies.companies_get_company_access_level_bbd21_bbe

- **Route**: `GET /api/companies/{companyId}/access`
- **Signature**: `def companies_get_company_access_level_bbd21_bbe(company_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`
- **Params**: `company_id` — path `companyId`
- **Returns (parsed)**: `ActWebApiModelsContactsAccessLevel`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsAccessLevel, CompaniesGetCompanyAccessLevelBbd21BbeErrorBody]`
- **Error**: `CompaniesGetCompanyAccessLevelBbd21BbeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsAccessLevel` | `act/models/act_web_api_models_contacts_access_level.py` |
| `CompaniesGetCompanyAccessLevelBbd21BbeErrorBody` | `act/errors/companies_get_company_access_level_bbd21_bbe_error.py` |

### client.companies.companies_get_company_divisions_e369_e41_d

- **Route**: `GET /api/companies/{companyId}/divisions`
- **Signature**: `def companies_get_company_divisions_e369_e41_d(company_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`
- **Params**: `company_id` — path `companyId`
- **Returns (parsed)**: `list[ActWebApiModelsCompaniesSubCompany]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsCompaniesSubCompany], CompaniesGetCompanyDivisionsE369E41DErrorBody]`
- **Error**: `CompaniesGetCompanyDivisionsE369E41DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCompaniesSubCompany` | `act/models/act_web_api_models_companies_sub_company.py` |
| `CompaniesGetCompanyDivisionsE369E41DErrorBody` | `act/errors/companies_get_company_divisions_e369_e41_d_error.py` |

### client.companies.companies_get_company_web_info_45513234

- **Route**: `GET /api/companies/webinfo`
- **Signature**: `def companies_get_company_web_info_45513234(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsUsersWebInfo]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsUsersWebInfo], CompaniesGetCompanyWebInfo45513234ErrorBody]`
- **Error**: `CompaniesGetCompanyWebInfo45513234ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersWebInfo` | `act/models/act_web_api_models_users_web_info.py` |
| `CompaniesGetCompanyWebInfo45513234ErrorBody` | `act/errors/companies_get_company_web_info45513234_error.py` |

### client.companies.companies_get_company_ac884_df5

- **Route**: `GET /api/companies/{companyId}`
- **Signature**: `def companies_get_company_ac884_df5(company_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`
- **Params**: `company_id` — path `companyId`
- **Returns (parsed)**: `ActWebApiModelsCompaniesCompany`
- **Returns (raw)**: `ApiResult[ActWebApiModelsCompaniesCompany, CompaniesGetCompanyAc884Df5ErrorBody]`
- **Error**: `CompaniesGetCompanyAc884Df5ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCompaniesCompany` | `act/models/act_web_api_models_companies_company.py` |
| `CompaniesGetCompanyAc884Df5ErrorBody` | `act/errors/companies_get_company_ac884_df5_error.py` |

### client.companies.companies_patch_company_316_d8304

- **Route**: `PATCH /api/companies/{companyId}`
- **Signature**: `def companies_patch_company_316_d8304(company_id: str, *, id_: str | None = None, name: str | None = None, address: ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None = None, billing_address: ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None = None, description: str | None = None, division: str | None = None, fax: str | None = None, fax_extension: str | None = None, has_divisions: bool | None = None, hierarchy_level: int | None = None, id_status: str | None = None, import_date: RFC3339DateTime | None = None, industry: str | None = None, is_private: bool | None = None, acl: str | None = None, number_of_employees: int | None = None, root_parent_id: str | None = None, parent_id: str | None = None, phone: str | None = None, phone_extension: str | None = None, referred_by: str | None = None, region: str | None = None, revenue: float | None = None, shipping_address: ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None = None, sic_code: str | None = None, territory: str | None = None, ticker_symbol: str | None = None, toll_free_phone: str | None = None, toll_free_extension: str | None = None, website: str | None = None, record_manager_id: str | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`
- **Params**: `company_id` — path `companyId` · `id_` — form field `id` · `name` — form field · `address` — form field · `billing_address` — form field `billingAddress` · `description` — form field · `division` — form field · `fax` — form field · `fax_extension` — form field `faxExtension` · `has_divisions` — form field `hasDivisions` · `hierarchy_level` — form field `hierarchyLevel` · `id_status` — form field `idStatus` · `import_date` — form field `importDate` · `industry` — form field · `is_private` — form field `isPrivate` · `acl` — form field · `number_of_employees` — form field `numberOfEmployees` · `root_parent_id` — form field `rootParentID` · `parent_id` — form field `parentID` · `phone` — form field · `phone_extension` — form field `phoneExtension` · `referred_by` — form field `referredBy` · `region` — form field · `revenue` — form field · `shipping_address` — form field `shippingAddress` · `sic_code` — form field `sicCode` · `territory` — form field · `ticker_symbol` — form field `tickerSymbol` · `toll_free_phone` — form field `tollFreePhone` · `toll_free_extension` — form field `tollFreeExtension` · `website` — form field · `record_manager_id` — form field `recordManagerID` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsCompaniesCompany`
- **Returns (raw)**: `ApiResult[ActWebApiModelsCompaniesCompany, CompaniesPatchCompany316D8304ErrorBody]`
- **Error**: `CompaniesPatchCompany316D8304ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAddressVariantSuwimi` | `act/models/act_web_api_models_address_variant_suwimi.py` |
| `ActWebApiModelsAddressVariantSuwimiDict` | `act/models/act_web_api_models_address_variant_suwimi.py` |
| `ActWebApiModelsAddressVariantWxdvxv` | `act/models/act_web_api_models_address_variant_wxdvxv.py` |
| `ActWebApiModelsAddressVariantWxdvxvDict` | `act/models/act_web_api_models_address_variant_wxdvxv.py` |
| `ActWebApiModelsAddressVariantUbgfaa` | `act/models/act_web_api_models_address_variant_ubgfaa.py` |
| `ActWebApiModelsAddressVariantUbgfaaDict` | `act/models/act_web_api_models_address_variant_ubgfaa.py` |
| `ActWebApiModelsCompaniesCompany` | `act/models/act_web_api_models_companies_company.py` |
| `CompaniesPatchCompany316D8304ErrorBody` | `act/errors/companies_patch_company316_d8304_error.py` |

### client.companies.companies_post_company_6941_acd1

- **Route**: `POST /api/companies`
- **Signature**: `def companies_post_company_6941_acd1(*, id_: str | None = None, name: str | None = None, address: ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None = None, billing_address: ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None = None, description: str | None = None, division: str | None = None, fax: str | None = None, fax_extension: str | None = None, has_divisions: bool | None = None, hierarchy_level: int | None = None, id_status: str | None = None, import_date: RFC3339DateTime | None = None, industry: str | None = None, is_private: bool | None = None, acl: str | None = None, number_of_employees: int | None = None, root_parent_id: str | None = None, parent_id: str | None = None, phone: str | None = None, phone_extension: str | None = None, referred_by: str | None = None, region: str | None = None, revenue: float | None = None, shipping_address: ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None = None, sic_code: str | None = None, territory: str | None = None, ticker_symbol: str | None = None, toll_free_phone: str | None = None, toll_free_extension: str | None = None, website: str | None = None, record_manager_id: str | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `id_` — form field `id` · `name` — form field · `address` — form field · `billing_address` — form field `billingAddress` · `description` — form field · `division` — form field · `fax` — form field · `fax_extension` — form field `faxExtension` · `has_divisions` — form field `hasDivisions` · `hierarchy_level` — form field `hierarchyLevel` · `id_status` — form field `idStatus` · `import_date` — form field `importDate` · `industry` — form field · `is_private` — form field `isPrivate` · `acl` — form field · `number_of_employees` — form field `numberOfEmployees` · `root_parent_id` — form field `rootParentID` · `parent_id` — form field `parentID` · `phone` — form field · `phone_extension` — form field `phoneExtension` · `referred_by` — form field `referredBy` · `region` — form field · `revenue` — form field · `shipping_address` — form field `shippingAddress` · `sic_code` — form field `sicCode` · `territory` — form field · `ticker_symbol` — form field `tickerSymbol` · `toll_free_phone` — form field `tollFreePhone` · `toll_free_extension` — form field `tollFreeExtension` · `website` — form field · `record_manager_id` — form field `recordManagerID` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsCompaniesCompany`
- **Returns (raw)**: `ApiResult[ActWebApiModelsCompaniesCompany, CompaniesPostCompany6941Acd1ErrorBody]`
- **Error**: `CompaniesPostCompany6941Acd1ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAddressVariantSuwimi` | `act/models/act_web_api_models_address_variant_suwimi.py` |
| `ActWebApiModelsAddressVariantSuwimiDict` | `act/models/act_web_api_models_address_variant_suwimi.py` |
| `ActWebApiModelsAddressVariantWxdvxv` | `act/models/act_web_api_models_address_variant_wxdvxv.py` |
| `ActWebApiModelsAddressVariantWxdvxvDict` | `act/models/act_web_api_models_address_variant_wxdvxv.py` |
| `ActWebApiModelsAddressVariantUbgfaa` | `act/models/act_web_api_models_address_variant_ubgfaa.py` |
| `ActWebApiModelsAddressVariantUbgfaaDict` | `act/models/act_web_api_models_address_variant_ubgfaa.py` |
| `ActWebApiModelsCompaniesCompany` | `act/models/act_web_api_models_companies_company.py` |
| `CompaniesPostCompany6941Acd1ErrorBody` | `act/errors/companies_post_company6941_acd1_error.py` |

### client.companies.companies_put_associated_companies_to_contact_49_b35_db0

- **Route**: `PUT /api/contacts/{contactId}/associated-companies/{companyId}`
- **Signature**: `def companies_put_associated_companies_to_contact_49_b35_db0(contact_id: str, company_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`, `company_id`
- **Params**: `contact_id` — path `contactId` · `company_id` — path `companyId`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContact]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContact], CompaniesPutAssociatedCompaniesToContact49B35Db0ErrorBody]`
- **Error**: `CompaniesPutAssociatedCompaniesToContact49B35Db0ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContact` | `act/models/act_web_api_models_contacts_contact.py` |
| `CompaniesPutAssociatedCompaniesToContact49B35Db0ErrorBody` | `act/errors/companies_put_associated_companies_to_contact49_b35_db0_error.py` |

### client.companies.companies_put_associated_companies_to_contact_b13_f22_ef

- **Route**: `PUT /api/contacts/{contactId}/associated-companies`
- **Signature**: `def companies_put_associated_companies_to_contact_b13_f22_ef(contact_id: str, *, companies: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `companies` — form field
- **Returns (parsed)**: `list[ActWebApiModelsContactsContact]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContact], CompaniesPutAssociatedCompaniesToContactB13F22EfErrorBody]`
- **Error**: `CompaniesPutAssociatedCompaniesToContactB13F22EfErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContact` | `act/models/act_web_api_models_contacts_contact.py` |
| `CompaniesPutAssociatedCompaniesToContactB13F22EfErrorBody` | `act/errors/companies_put_associated_companies_to_contact_b13_f22_ef_error.py` |

### client.companies.companies_put_associated_companies_to_opportunity_d1_eda1_d2

- **Route**: `PUT /api/opportunities/{opportunityId}/associated-companies`
- **Signature**: `def companies_put_associated_companies_to_opportunity_d1_eda1_d2(opportunity_id: str, *, companies: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId` · `companies` — form field
- **Returns (parsed)**: `list[ActWebApiModelsContactsContact]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContact], CompaniesPutAssociatedCompaniesToOpportunityD1Eda1D2ErrorBody]`
- **Error**: `CompaniesPutAssociatedCompaniesToOpportunityD1Eda1D2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContact` | `act/models/act_web_api_models_contacts_contact.py` |
| `CompaniesPutAssociatedCompaniesToOpportunityD1Eda1D2ErrorBody` | `act/errors/companies_put_associated_companies_to_opportunity_d1_eda1_d2_error.py` |

### client.companies.companies_put_associated_companies_to_opportunity_d9_f284_c2

- **Route**: `PUT /api/opportunities/{opportunityId}/associated-companies/{companyId}`
- **Signature**: `def companies_put_associated_companies_to_opportunity_d9_f284_c2(opportunity_id: str, company_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`, `company_id`
- **Params**: `opportunity_id` — path `opportunityId` · `company_id` — path `companyId`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContact]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContact], CompaniesPutAssociatedCompaniesToOpportunityD9F284C2ErrorBody]`
- **Error**: `CompaniesPutAssociatedCompaniesToOpportunityD9F284C2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContact` | `act/models/act_web_api_models_contacts_contact.py` |
| `CompaniesPutAssociatedCompaniesToOpportunityD9F284C2ErrorBody` | `act/errors/companies_put_associated_companies_to_opportunity_d9_f284_c2_error.py` |

### client.companies.companies_put_company_accessors_f48_f95_ca

- **Route**: `PUT /api/companies/{companyId}/access`
- **Signature**: `def companies_put_company_accessors_f48_f95_ca(company_id: str, *, type_: TypeOrStr | None = None, accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`
- **Params**: `company_id` — path `companyId` · `type_` — form field `type` · `accessors` — form field
- **Returns (parsed)**: `ActWebApiModelsContactsAccessLevel`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsAccessLevel, CompaniesPutCompanyAccessorsF48F95CaErrorBody]`
- **Error**: `CompaniesPutCompanyAccessorsF48F95CaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TypeOrStr` | `act/models/enums/type.py` |
| `ActWebApiModelsUsersAccessor` | `act/models/act_web_api_models_users_accessor.py` |
| `ActWebApiModelsUsersAccessorDict` | `act/models/act_web_api_models_users_accessor.py` |
| `ActWebApiModelsContactsAccessLevel` | `act/models/act_web_api_models_contacts_access_level.py` |
| `CompaniesPutCompanyAccessorsF48F95CaErrorBody` | `act/errors/companies_put_company_accessors_f48_f95_ca_error.py` |

### client.companies.companies_put_company_web_info_3631_acf6

- **Route**: `PUT /api/companies/webinfo/{id}/HyperLink/{linkId}`
- **Signature**: `def companies_put_company_web_info_3631_acf6(id_template: str, link_id: str, *, id_: str | None = None, name: str | None = None, href: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`, `link_id`
- **Params**: `id_template` — path `id` · `link_id` — path `linkId` · `id_` — form field `id` · `name` — form field · `href` — form field
- **Returns (parsed)**: `ActWebApiModelsContactsAccessLevel`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsAccessLevel, CompaniesPutCompanyWebInfo3631Acf6ErrorBody]`
- **Error**: `CompaniesPutCompanyWebInfo3631Acf6ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsAccessLevel` | `act/models/act_web_api_models_contacts_access_level.py` |
| `CompaniesPutCompanyWebInfo3631Acf6ErrorBody` | `act/errors/companies_put_company_web_info3631_acf6_error.py` |

### client.companies.companies_put_company_a1350_c65

- **Route**: `PUT /api/companies/{companyId}`
- **Signature**: `def companies_put_company_a1350_c65(company_id: str, *, id_: str | None = None, name: str | None = None, address: ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None = None, billing_address: ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None = None, description: str | None = None, division: str | None = None, fax: str | None = None, fax_extension: str | None = None, has_divisions: bool | None = None, hierarchy_level: int | None = None, id_status: str | None = None, import_date: RFC3339DateTime | None = None, industry: str | None = None, is_private: bool | None = None, acl: str | None = None, number_of_employees: int | None = None, root_parent_id: str | None = None, parent_id: str | None = None, phone: str | None = None, phone_extension: str | None = None, referred_by: str | None = None, region: str | None = None, revenue: float | None = None, shipping_address: ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None = None, sic_code: str | None = None, territory: str | None = None, ticker_symbol: str | None = None, toll_free_phone: str | None = None, toll_free_extension: str | None = None, website: str | None = None, record_manager_id: str | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`
- **Params**: `company_id` — path `companyId` · `id_` — form field `id` · `name` — form field · `address` — form field · `billing_address` — form field `billingAddress` · `description` — form field · `division` — form field · `fax` — form field · `fax_extension` — form field `faxExtension` · `has_divisions` — form field `hasDivisions` · `hierarchy_level` — form field `hierarchyLevel` · `id_status` — form field `idStatus` · `import_date` — form field `importDate` · `industry` — form field · `is_private` — form field `isPrivate` · `acl` — form field · `number_of_employees` — form field `numberOfEmployees` · `root_parent_id` — form field `rootParentID` · `parent_id` — form field `parentID` · `phone` — form field · `phone_extension` — form field `phoneExtension` · `referred_by` — form field `referredBy` · `region` — form field · `revenue` — form field · `shipping_address` — form field `shippingAddress` · `sic_code` — form field `sicCode` · `territory` — form field · `ticker_symbol` — form field `tickerSymbol` · `toll_free_phone` — form field `tollFreePhone` · `toll_free_extension` — form field `tollFreeExtension` · `website` — form field · `record_manager_id` — form field `recordManagerID` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsCompaniesCompany`
- **Returns (raw)**: `ApiResult[ActWebApiModelsCompaniesCompany, CompaniesPutCompanyA1350C65ErrorBody]`
- **Error**: `CompaniesPutCompanyA1350C65ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAddressVariantSuwimi` | `act/models/act_web_api_models_address_variant_suwimi.py` |
| `ActWebApiModelsAddressVariantSuwimiDict` | `act/models/act_web_api_models_address_variant_suwimi.py` |
| `ActWebApiModelsAddressVariantWxdvxv` | `act/models/act_web_api_models_address_variant_wxdvxv.py` |
| `ActWebApiModelsAddressVariantWxdvxvDict` | `act/models/act_web_api_models_address_variant_wxdvxv.py` |
| `ActWebApiModelsAddressVariantUbgfaa` | `act/models/act_web_api_models_address_variant_ubgfaa.py` |
| `ActWebApiModelsAddressVariantUbgfaaDict` | `act/models/act_web_api_models_address_variant_ubgfaa.py` |
| `ActWebApiModelsCompaniesCompany` | `act/models/act_web_api_models_companies_company.py` |
| `CompaniesPutCompanyA1350C65ErrorBody` | `act/errors/companies_put_company_a1350_c65_error.py` |

