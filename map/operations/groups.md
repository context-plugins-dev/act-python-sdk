<!-- Generated file — do not edit; regenerated with the SDK. -->

# Groups — operations

Accessor: `client.groups` · Source: `act/apis/groups.py` · 29 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.groups.groups_delete_associated_groups_from_contact_cfef8_edf

- **Route**: `DELETE /api/contacts/{contactId}/associated-groups`
- **Signature**: `def groups_delete_associated_groups_from_contact_cfef8_edf(contact_id: str, *, groups: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `groups` — form field
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GroupsDeleteAssociatedGroupsFromContactCfef8EdfErrorBody]`
- **Error**: `GroupsDeleteAssociatedGroupsFromContactCfef8EdfErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `GroupsDeleteAssociatedGroupsFromContactCfef8EdfErrorBody` | `act/errors/groups_delete_associated_groups_from_contact_cfef8_edf_error.py` |

### client.groups.groups_delete_associated_groups_from_contact_d64_a54_e1

- **Route**: `DELETE /api/contacts/{contactId}/associated-groups/{groupId}`
- **Signature**: `def groups_delete_associated_groups_from_contact_d64_a54_e1(contact_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`, `group_id`
- **Params**: `contact_id` — path `contactId` · `group_id` — path `groupId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GroupsDeleteAssociatedGroupsFromContactD64A54E1ErrorBody]`
- **Error**: `GroupsDeleteAssociatedGroupsFromContactD64A54E1ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `GroupsDeleteAssociatedGroupsFromContactD64A54E1ErrorBody` | `act/errors/groups_delete_associated_groups_from_contact_d64_a54_e1_error.py` |

### client.groups.groups_delete_associated_groups_from_opportunity_4_a000_b6_e

- **Route**: `DELETE /api/opportunities/{opportunityId}/associated-groups`
- **Signature**: `def groups_delete_associated_groups_from_opportunity_4_a000_b6_e(opportunity_id: str, *, groups: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId` · `groups` — form field
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GroupsDeleteAssociatedGroupsFromOpportunity4A000B6EErrorBody]`
- **Error**: `GroupsDeleteAssociatedGroupsFromOpportunity4A000B6EErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `GroupsDeleteAssociatedGroupsFromOpportunity4A000B6EErrorBody` | `act/errors/groups_delete_associated_groups_from_opportunity4_a000_b6_e_error.py` |

### client.groups.groups_delete_associated_groups_from_opportunity_678469_a3

- **Route**: `DELETE /api/opportunities/{opportunityId}/associated-groups/{groupId}`
- **Signature**: `def groups_delete_associated_groups_from_opportunity_678469_a3(opportunity_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`, `group_id`
- **Params**: `opportunity_id` — path `opportunityId` · `group_id` — path `groupId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GroupsDeleteAssociatedGroupsFromOpportunity678469A3ErrorBody]`
- **Error**: `GroupsDeleteAssociatedGroupsFromOpportunity678469A3ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `GroupsDeleteAssociatedGroupsFromOpportunity678469A3ErrorBody` | `act/errors/groups_delete_associated_groups_from_opportunity678469_a3_error.py` |

### client.groups.groups_delete_group_26_d17601

- **Route**: `DELETE /api/groups/{groupId}`
- **Signature**: `def groups_delete_group_26_d17601(group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], GroupsDeleteGroup26D17601ErrorBody]`
- **Error**: `GroupsDeleteGroup26D17601ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `GroupsDeleteGroup26D17601ErrorBody` | `act/errors/groups_delete_group26_d17601_error.py` |

### client.groups.groups_get_associated_groups_from_contact_584_d5498

- **Route**: `GET /api/contacts/{contactId}/associated-groups`
- **Signature**: `def groups_get_associated_groups_from_contact_584_d5498(contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId`
- **Returns (parsed)**: `list[ActWebApiModelsGroupsGroup]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsGroupsGroup], GroupsGetAssociatedGroupsFromContact584D5498ErrorBody]`
- **Error**: `GroupsGetAssociatedGroupsFromContact584D5498ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsGroupsGroup` | `act/models/act_web_api_models_groups_group.py` |
| `GroupsGetAssociatedGroupsFromContact584D5498ErrorBody` | `act/errors/groups_get_associated_groups_from_contact584_d5498_error.py` |

### client.groups.groups_get_associated_groups_from_custom_entity_2_b27_d8_f3

- **Route**: `GET /api/{entityName}/{id}/associated-groups`
- **Signature**: `def groups_get_associated_groups_from_custom_entity_2_b27_d8_f3(entity_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `entity_name`, `id_`
- **Params**: `entity_name` — path `entityName` · `id_` — path `id`
- **Returns (parsed)**: `list[ActWebApiModelsGroupsGroup]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsGroupsGroup], GroupsGetAssociatedGroupsFromCustomEntity2B27D8F3ErrorBody]`
- **Error**: `GroupsGetAssociatedGroupsFromCustomEntity2B27D8F3ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsGroupsGroup` | `act/models/act_web_api_models_groups_group.py` |
| `GroupsGetAssociatedGroupsFromCustomEntity2B27D8F3ErrorBody` | `act/errors/groups_get_associated_groups_from_custom_entity2_b27_d8_f3_error.py` |

### client.groups.groups_get_associated_groups_from_group_163_d567_e

- **Route**: `GET /api/groups/{groupId}/associated-groups`
- **Signature**: `def groups_get_associated_groups_from_group_163_d567_e(group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupId`
- **Returns (parsed)**: `list[ActWebApiModelsGroupsGroup]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsGroupsGroup], GroupsGetAssociatedGroupsFromGroup163D567EErrorBody]`
- **Error**: `GroupsGetAssociatedGroupsFromGroup163D567EErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsGroupsGroup` | `act/models/act_web_api_models_groups_group.py` |
| `GroupsGetAssociatedGroupsFromGroup163D567EErrorBody` | `act/errors/groups_get_associated_groups_from_group163_d567_e_error.py` |

### client.groups.groups_get_associated_groups_from_opportunity_b7851_ae9

- **Route**: `GET /api/opportunities/{opportunityId}/associated-groups`
- **Signature**: `def groups_get_associated_groups_from_opportunity_b7851_ae9(opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId`
- **Returns (parsed)**: `list[ActWebApiModelsGroupsGroup]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsGroupsGroup], GroupsGetAssociatedGroupsFromOpportunityB7851Ae9ErrorBody]`
- **Error**: `GroupsGetAssociatedGroupsFromOpportunityB7851Ae9ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsGroupsGroup` | `act/models/act_web_api_models_groups_group.py` |
| `GroupsGetAssociatedGroupsFromOpportunityB7851Ae9ErrorBody` | `act/errors/groups_get_associated_groups_from_opportunity_b7851_ae9_error.py` |

### client.groups.groups_get_dynamic_list_criteria_metadata_5_f31_c879

- **Route**: `GET /api/dynamic-list/metadata`
- **Signature**: `def groups_get_dynamic_list_criteria_metadata_5_f31_c879(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsListsDynamicListMetadata]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsListsDynamicListMetadata], GroupsGetDynamicListCriteriaMetadata5F31C879ErrorBody]`
- **Error**: `GroupsGetDynamicListCriteriaMetadata5F31C879ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsListsDynamicListMetadata` | `act/models/act_web_api_models_lists_dynamic_list_metadata.py` |
| `GroupsGetDynamicListCriteriaMetadata5F31C879ErrorBody` | `act/errors/groups_get_dynamic_list_criteria_metadata5_f31_c879_error.py` |

### client.groups.groups_get_dynamic_list_criteria_operators_199_db107

- **Route**: `GET /api/dynamic-list/operators`
- **Signature**: `def groups_get_dynamic_list_criteria_operators_199_db107(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[dict[str, Any]]`
- **Returns (raw)**: `ApiResult[list[dict[str, Any]], GroupsGetDynamicListCriteriaOperators199Db107ErrorBody]`
- **Error**: `GroupsGetDynamicListCriteriaOperators199Db107ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `GroupsGetDynamicListCriteriaOperators199Db107ErrorBody` | `act/errors/groups_get_dynamic_list_criteria_operators199_db107_error.py` |

### client.groups.groups_get_dynamic_list_criteria_02_b7_b98_d

- **Route**: `GET /api/lists/{listId}/dynamic-criteria`
- **Signature**: `def groups_get_dynamic_list_criteria_02_b7_b98_d(list_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `list_id`
- **Params**: `list_id` — path `listId`
- **Returns (parsed)**: `list[ActWebApiModelsListsCriteria]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsListsCriteria], GroupsGetDynamicListCriteria02B7B98DErrorBody]`
- **Error**: `GroupsGetDynamicListCriteria02B7B98DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsListsCriteria` | `act/models/act_web_api_models_lists_criteria.py` |
| `GroupsGetDynamicListCriteria02B7B98DErrorBody` | `act/errors/groups_get_dynamic_list_criteria02_b7_b98_d_error.py` |

### client.groups.groups_get_group_access_level_907_b2362

- **Route**: `GET /api/groups/{groupId}/access`
- **Signature**: `def groups_get_group_access_level_907_b2362(group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupId`
- **Returns (parsed)**: `ActWebApiModelsContactsAccessLevel`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsAccessLevel, GroupsGetGroupAccessLevel907B2362ErrorBody]`
- **Error**: `GroupsGetGroupAccessLevel907B2362ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsAccessLevel` | `act/models/act_web_api_models_contacts_access_level.py` |
| `GroupsGetGroupAccessLevel907B2362ErrorBody` | `act/errors/groups_get_group_access_level907_b2362_error.py` |

### client.groups.groups_get_groups_99_bf0_a48

- **Route**: `GET /api/groups/{groupId}`
- **Signature**: `def groups_get_groups_99_bf0_a48(group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupId`
- **Returns (parsed)**: `ActWebApiModelsGroupsGroup`
- **Returns (raw)**: `ApiResult[ActWebApiModelsGroupsGroup, GroupsGetGroups99Bf0A48ErrorBody]`
- **Error**: `GroupsGetGroups99Bf0A48ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsGroupsGroup` | `act/models/act_web_api_models_groups_group.py` |
| `GroupsGetGroups99Bf0A48ErrorBody` | `act/errors/groups_get_groups99_bf0_a48_error.py` |

### client.groups.groups_get_groups_dd9_b20_f4

- **Route**: `GET /api/groups`
- **Signature**: `def groups_get_groups_dd9_b20_f4(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsGroupsGroup]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsGroupsGroup], GroupsGetGroupsDd9B20F4ErrorBody]`
- **Error**: `GroupsGetGroupsDd9B20F4ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsGroupsGroup` | `act/models/act_web_api_models_groups_group.py` |
| `GroupsGetGroupsDd9B20F4ErrorBody` | `act/errors/groups_get_groups_dd9_b20_f4_error.py` |

### client.groups.groups_patch_group_f19_e7730

- **Route**: `PATCH /api/groups/{groupId}`
- **Signature**: `def groups_patch_group_f19_e7730(group_id: str, *, id_: str | None = None, name: str | None = None, description: str | None = None, contacts: int | None = None, parent_id: str | None = None, has_subgroups: bool | None = None, hierarchy_level: int | None = None, is_private: bool | None = None, acl: str | None = None, import_date: RFC3339DateTime | None = None, address: ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None = None, record_manager_id: str | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupId` · `id_` — form field `id` · `name` — form field · `description` — form field · `contacts` — form field · `parent_id` — form field `parentID` · `has_subgroups` — form field `hasSubgroups` · `hierarchy_level` — form field `hierarchyLevel` · `is_private` — form field `isPrivate` · `acl` — form field · `import_date` — form field `importDate` · `address` — form field · `record_manager_id` — form field `recordManagerID` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsGroupsGroup`
- **Returns (raw)**: `ApiResult[ActWebApiModelsGroupsGroup, GroupsPatchGroupF19E7730ErrorBody]`
- **Error**: `GroupsPatchGroupF19E7730ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAddressVariantQsmirv` | `act/models/act_web_api_models_address_variant_qsmirv.py` |
| `ActWebApiModelsAddressVariantQsmirvDict` | `act/models/act_web_api_models_address_variant_qsmirv.py` |
| `ActWebApiModelsGroupsGroup` | `act/models/act_web_api_models_groups_group.py` |
| `GroupsPatchGroupF19E7730ErrorBody` | `act/errors/groups_patch_group_f19_e7730_error.py` |

### client.groups.groups_post_dynamic_list_criteria_company_preview_192_bfb76

- **Route**: `POST /api/dynamic-list/company-preview`
- **Signature**: `def groups_post_dynamic_list_criteria_company_preview_192_bfb76(*, include_private: bool | None = None, date_format: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `include_private` — query `includePrivate` · `date_format` — query `dateFormat`
- **Returns (parsed)**: `list[ActWebApiModelsCompaniesCompanyActWebApiGroupsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsCompaniesCompanyActWebApiGroupsApi], GroupsPostDynamicListCriteriaCompanyPreview192Bfb76ErrorBody]`
- **Error**: `GroupsPostDynamicListCriteriaCompanyPreview192Bfb76ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCompaniesCompanyActWebApiGroupsApi` | `act/models/act_web_api_models_companies_company_act_web_api_groups_api.py` |
| `GroupsPostDynamicListCriteriaCompanyPreview192Bfb76ErrorBody` | `act/errors/groups_post_dynamic_list_criteria_company_preview192_bfb76_error.py` |

### client.groups.groups_post_dynamic_list_criteria_contact_preview_04388_db5

- **Route**: `POST /api/dynamic-list/contact-preview`
- **Signature**: `def groups_post_dynamic_list_criteria_contact_preview_04388_db5(*, include_private: bool | None = None, include_users: bool | None = None, date_format: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `include_private` — query `includePrivate` · `include_users` — query `includeUsers` · `date_format` — query `dateFormat`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiGroupsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiGroupsApi], GroupsPostDynamicListCriteriaContactPreview04388Db5ErrorBody]`
- **Error**: `GroupsPostDynamicListCriteriaContactPreview04388Db5ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContactActWebApiGroupsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_groups_api.py` |
| `GroupsPostDynamicListCriteriaContactPreview04388Db5ErrorBody` | `act/errors/groups_post_dynamic_list_criteria_contact_preview04388_db5_error.py` |

### client.groups.groups_post_dynamic_list_criteria_group_preview_c2843_be4

- **Route**: `POST /api/dynamic-list/group-preview`
- **Signature**: `def groups_post_dynamic_list_criteria_group_preview_c2843_be4(*, include_private: bool | None = None, date_format: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `include_private` — query `includePrivate` · `date_format` — query `dateFormat`
- **Returns (parsed)**: `list[ActWebApiModelsGroupsGroup]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsGroupsGroup], GroupsPostDynamicListCriteriaGroupPreviewC2843Be4ErrorBody]`
- **Error**: `GroupsPostDynamicListCriteriaGroupPreviewC2843Be4ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsGroupsGroup` | `act/models/act_web_api_models_groups_group.py` |
| `GroupsPostDynamicListCriteriaGroupPreviewC2843Be4ErrorBody` | `act/errors/groups_post_dynamic_list_criteria_group_preview_c2843_be4_error.py` |

### client.groups.groups_post_dynamic_list_criteria_opportunity_preview_29303_f6_d

- **Route**: `POST /api/dynamic-list/opportunity-preview`
- **Signature**: `def groups_post_dynamic_list_criteria_opportunity_preview_29303_f6_d(*, include_private: bool | None = None, date_format: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `include_private` — query `includePrivate` · `date_format` — query `dateFormat`
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesOpportunity]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesOpportunity], GroupsPostDynamicListCriteriaOpportunityPreview29303F6DErrorBody]`
- **Error**: `GroupsPostDynamicListCriteriaOpportunityPreview29303F6DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunity` | `act/models/act_web_api_models_opportunities_opportunity.py` |
| `GroupsPostDynamicListCriteriaOpportunityPreview29303F6DErrorBody` | `act/errors/groups_post_dynamic_list_criteria_opportunity_preview29303_f6_d_error.py` |

### client.groups.groups_post_dynamic_list_criteria_preview_c5992_d65

- **Route**: `POST /api/dynamic-list/preview`
- **Signature**: `def groups_post_dynamic_list_criteria_preview_c5992_d65(*, include_private: bool | None = None, include_users: bool | None = None, date_format: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `include_private` — query `includePrivate` · `include_users` — query `includeUsers` · `date_format` — query `dateFormat`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiGroupsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiGroupsApi], GroupsPostDynamicListCriteriaPreviewC5992D65ErrorBody]`
- **Error**: `GroupsPostDynamicListCriteriaPreviewC5992D65ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContactActWebApiGroupsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_groups_api.py` |
| `GroupsPostDynamicListCriteriaPreviewC5992D65ErrorBody` | `act/errors/groups_post_dynamic_list_criteria_preview_c5992_d65_error.py` |

### client.groups.groups_post_group_22_c1_ba27

- **Route**: `POST /api/groups`
- **Signature**: `def groups_post_group_22_c1_ba27(*, id_: str | None = None, name: str | None = None, description: str | None = None, contacts: int | None = None, parent_id: str | None = None, has_subgroups: bool | None = None, hierarchy_level: int | None = None, is_private: bool | None = None, acl: str | None = None, import_date: RFC3339DateTime | None = None, address: ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None = None, record_manager_id: str | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `id_` — form field `id` · `name` — form field · `description` — form field · `contacts` — form field · `parent_id` — form field `parentID` · `has_subgroups` — form field `hasSubgroups` · `hierarchy_level` — form field `hierarchyLevel` · `is_private` — form field `isPrivate` · `acl` — form field · `import_date` — form field `importDate` · `address` — form field · `record_manager_id` — form field `recordManagerID` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsGroupsGroup`
- **Returns (raw)**: `ApiResult[ActWebApiModelsGroupsGroup, GroupsPostGroup22C1Ba27ErrorBody]`
- **Error**: `GroupsPostGroup22C1Ba27ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAddressVariantQsmirv` | `act/models/act_web_api_models_address_variant_qsmirv.py` |
| `ActWebApiModelsAddressVariantQsmirvDict` | `act/models/act_web_api_models_address_variant_qsmirv.py` |
| `ActWebApiModelsGroupsGroup` | `act/models/act_web_api_models_groups_group.py` |
| `GroupsPostGroup22C1Ba27ErrorBody` | `act/errors/groups_post_group22_c1_ba27_error.py` |

### client.groups.groups_put_associated_groups_to_contact_a219_addd

- **Route**: `PUT /api/contacts/{contactId}/associated-groups`
- **Signature**: `def groups_put_associated_groups_to_contact_a219_addd(contact_id: str, *, groups: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `groups` — form field
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiGroupsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiGroupsApi], GroupsPutAssociatedGroupsToContactA219AdddErrorBody]`
- **Error**: `GroupsPutAssociatedGroupsToContactA219AdddErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContactActWebApiGroupsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_groups_api.py` |
| `GroupsPutAssociatedGroupsToContactA219AdddErrorBody` | `act/errors/groups_put_associated_groups_to_contact_a219_addd_error.py` |

### client.groups.groups_put_associated_groups_to_contact_f74551_da

- **Route**: `PUT /api/contacts/{contactId}/associated-groups/{groupId}`
- **Signature**: `def groups_put_associated_groups_to_contact_f74551_da(contact_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`, `group_id`
- **Params**: `contact_id` — path `contactId` · `group_id` — path `groupId`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiGroupsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiGroupsApi], GroupsPutAssociatedGroupsToContactF74551DaErrorBody]`
- **Error**: `GroupsPutAssociatedGroupsToContactF74551DaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContactActWebApiGroupsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_groups_api.py` |
| `GroupsPutAssociatedGroupsToContactF74551DaErrorBody` | `act/errors/groups_put_associated_groups_to_contact_f74551_da_error.py` |

### client.groups.groups_put_associated_groups_to_opportunity_4_ad8_aa6_a

- **Route**: `PUT /api/opportunities/{opportunityId}/associated-groups/{groupId}`
- **Signature**: `def groups_put_associated_groups_to_opportunity_4_ad8_aa6_a(opportunity_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`, `group_id`
- **Params**: `opportunity_id` — path `opportunityId` · `group_id` — path `groupId`
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiGroupsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiGroupsApi], GroupsPutAssociatedGroupsToOpportunity4Ad8Aa6AErrorBody]`
- **Error**: `GroupsPutAssociatedGroupsToOpportunity4Ad8Aa6AErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContactActWebApiGroupsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_groups_api.py` |
| `GroupsPutAssociatedGroupsToOpportunity4Ad8Aa6AErrorBody` | `act/errors/groups_put_associated_groups_to_opportunity4_ad8_aa6_a_error.py` |

### client.groups.groups_put_associated_groups_to_opportunity_7_bca2_fde

- **Route**: `PUT /api/opportunities/{opportunityId}/associated-groups`
- **Signature**: `def groups_put_associated_groups_to_opportunity_7_bca2_fde(opportunity_id: str, *, groups: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId` · `groups` — form field
- **Returns (parsed)**: `list[ActWebApiModelsContactsContactActWebApiGroupsApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsContactsContactActWebApiGroupsApi], GroupsPutAssociatedGroupsToOpportunity7Bca2FdeErrorBody]`
- **Error**: `GroupsPutAssociatedGroupsToOpportunity7Bca2FdeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsContactActWebApiGroupsApi` | `act/models/act_web_api_models_contacts_contact_act_web_api_groups_api.py` |
| `GroupsPutAssociatedGroupsToOpportunity7Bca2FdeErrorBody` | `act/errors/groups_put_associated_groups_to_opportunity7_bca2_fde_error.py` |

### client.groups.groups_put_dynamic_list_criteria_1_d93_bfeb

- **Route**: `PUT /api/lists/{listId}/dynamic-criteria`
- **Signature**: `def groups_put_dynamic_list_criteria_1_d93_bfeb(list_id: str, body: list[ActWebApiModelsListsCriteria | ActWebApiModelsListsCriteriaDict], *, date_format: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `list_id`, `body`
- **Params**: `list_id` — path `listId` · `date_format` — query `dateFormat` · `body` — JSON body
- **Returns (parsed)**: `list[ActWebApiModelsListsCriteria]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsListsCriteria], GroupsPutDynamicListCriteria1D93BfebErrorBody]`
- **Error**: `GroupsPutDynamicListCriteria1D93BfebErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsListsCriteria` | `act/models/act_web_api_models_lists_criteria.py` |
| `ActWebApiModelsListsCriteriaDict` | `act/models/act_web_api_models_lists_criteria.py` |
| `GroupsPutDynamicListCriteria1D93BfebErrorBody` | `act/errors/groups_put_dynamic_list_criteria1_d93_bfeb_error.py` |

### client.groups.groups_put_group_accessors_2_d0_dd7_fe

- **Route**: `PUT /api/groups/{groupId}/access`
- **Signature**: `def groups_put_group_accessors_2_d0_dd7_fe(group_id: str, *, type_: TypeOrStr | None = None, accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupId` · `type_` — form field `type` · `accessors` — form field
- **Returns (parsed)**: `ActWebApiModelsContactsAccessLevel`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsAccessLevel, GroupsPutGroupAccessors2D0Dd7FeErrorBody]`
- **Error**: `GroupsPutGroupAccessors2D0Dd7FeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TypeOrStr` | `act/models/enums/type.py` |
| `ActWebApiModelsUsersAccessor` | `act/models/act_web_api_models_users_accessor.py` |
| `ActWebApiModelsUsersAccessorDict` | `act/models/act_web_api_models_users_accessor.py` |
| `ActWebApiModelsContactsAccessLevel` | `act/models/act_web_api_models_contacts_access_level.py` |
| `GroupsPutGroupAccessors2D0Dd7FeErrorBody` | `act/errors/groups_put_group_accessors2_d0_dd7_fe_error.py` |

### client.groups.groups_put_group_feb23_d37

- **Route**: `PUT /api/groups/{groupId}`
- **Signature**: `def groups_put_group_feb23_d37(group_id: str, *, id_: str | None = None, name: str | None = None, description: str | None = None, contacts: int | None = None, parent_id: str | None = None, has_subgroups: bool | None = None, hierarchy_level: int | None = None, is_private: bool | None = None, acl: str | None = None, import_date: RFC3339DateTime | None = None, address: ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None = None, record_manager_id: str | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupId` · `id_` — form field `id` · `name` — form field · `description` — form field · `contacts` — form field · `parent_id` — form field `parentID` · `has_subgroups` — form field `hasSubgroups` · `hierarchy_level` — form field `hierarchyLevel` · `is_private` — form field `isPrivate` · `acl` — form field · `import_date` — form field `importDate` · `address` — form field · `record_manager_id` — form field `recordManagerID` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsGroupsGroup`
- **Returns (raw)**: `ApiResult[ActWebApiModelsGroupsGroup, GroupsPutGroupFeb23D37ErrorBody]`
- **Error**: `GroupsPutGroupFeb23D37ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAddressVariantQsmirv` | `act/models/act_web_api_models_address_variant_qsmirv.py` |
| `ActWebApiModelsAddressVariantQsmirvDict` | `act/models/act_web_api_models_address_variant_qsmirv.py` |
| `ActWebApiModelsGroupsGroup` | `act/models/act_web_api_models_groups_group.py` |
| `GroupsPutGroupFeb23D37ErrorBody` | `act/errors/groups_put_group_feb23_d37_error.py` |

