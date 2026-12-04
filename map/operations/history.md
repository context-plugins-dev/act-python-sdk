<!-- Generated file — do not edit; regenerated with the SDK. -->

# History — operations

Accessor: `client.history` · Source: `act/apis/history.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.history.history_delete_contact_20_f52_d44

- **Route**: `DELETE /api/history/{id}/contacts/{contactId}`
- **Signature**: `def history_delete_contact_20_f52_d44(id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `contact_id`
- **Params**: `id_` — path `id` · `contact_id` — path `contactId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], HistoryDeleteContact20F52D44ErrorBody]`
- **Error**: `HistoryDeleteContact20F52D44ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `HistoryDeleteContact20F52D44ErrorBody` | `act/errors/history_delete_contact20_f52_d44_error.py` |

### client.history.history_delete_bd3_b55_a2

- **Route**: `DELETE /api/History/{id}`
- **Signature**: `def history_delete_bd3_b55_a2(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], HistoryDeleteBd3B55A2ErrorBody]`
- **Error**: `HistoryDeleteBd3B55A2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `HistoryDeleteBd3B55A2ErrorBody` | `act/errors/history_delete_bd3_b55_a2_error.py` |

### client.history.history_get_by_activity_18775420

- **Route**: `GET /api/activities/{id}/history`
- **Signature**: `def history_get_by_activity_18775420(id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsHistoriesHistory]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetByActivity18775420ErrorBody]`
- **Error**: `HistoryGetByActivity18775420ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `HistoryGetByActivity18775420ErrorBody` | `act/errors/history_get_by_activity18775420_error.py` |

### client.history.history_get_by_company_d8603_d38

- **Route**: `GET /api/companies/{id}/history`
- **Signature**: `def history_get_by_company_d8603_d38(id_: str, *, show_for: ShowForOrStr | None = None, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `show_for` — query `showFor` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsHistoriesHistory]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetByCompanyD8603D38ErrorBody]`
- **Error**: `HistoryGetByCompanyD8603D38ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ShowForOrStr` | `act/models/enums/show_for.py` |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `HistoryGetByCompanyD8603D38ErrorBody` | `act/errors/history_get_by_company_d8603_d38_error.py` |

### client.history.history_get_by_contact_6664_d670

- **Route**: `GET /api/contacts/{id}/history`
- **Signature**: `def history_get_by_contact_6664_d670(id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsHistoriesHistory]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetByContact6664D670ErrorBody]`
- **Error**: `HistoryGetByContact6664D670ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `HistoryGetByContact6664D670ErrorBody` | `act/errors/history_get_by_contact6664_d670_error.py` |

### client.history.history_get_by_group_b093613_f

- **Route**: `GET /api/groups/{id}/history`
- **Signature**: `def history_get_by_group_b093613_f(id_: str, *, show_for: ShowForHistoryGetByGroupB093613FOrStr | None = None, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `show_for` — query `showFor` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsHistoriesHistory]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetByGroupB093613FErrorBody]`
- **Error**: `HistoryGetByGroupB093613FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ShowForHistoryGetByGroupB093613FOrStr` | `act/models/enums/show_for_history_get_by_group_b093613_f.py` |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `HistoryGetByGroupB093613FErrorBody` | `act/errors/history_get_by_group_b093613_f_error.py` |

### client.history.history_get_by_opportunity_bc00064_d

- **Route**: `GET /api/opportunities/{id}/history`
- **Signature**: `def history_get_by_opportunity_bc00064_d(id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsHistoriesHistory]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetByOpportunityBc00064DErrorBody]`
- **Error**: `HistoryGetByOpportunityBc00064DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `HistoryGetByOpportunityBc00064DErrorBody` | `act/errors/history_get_by_opportunity_bc00064_d_error.py` |

### client.history.history_get_e89_efec9

- **Route**: `GET /api/History/{id}`
- **Signature**: `def history_get_e89_efec9(id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `format_` — query `format`
- **Returns (parsed)**: `ActWebApiModelsHistoriesHistory`
- **Returns (raw)**: `ApiResult[ActWebApiModelsHistoriesHistory, HistoryGetE89Efec9ErrorBody]`
- **Error**: `HistoryGetE89Efec9ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `HistoryGetE89Efec9ErrorBody` | `act/errors/history_get_e89_efec9_error.py` |

### client.history.history_get_f9_fa0741

- **Route**: `GET /api/History`
- **Signature**: `def history_get_f9_fa0741(*, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsHistoriesHistory]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetF9Fa0741ErrorBody]`
- **Error**: `HistoryGetF9Fa0741ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `HistoryGetF9Fa0741ErrorBody` | `act/errors/history_get_f9_fa0741_error.py` |

### client.history.history_patch_b2_b2_dd81

- **Route**: `PATCH /api/History/{id}`
- **Signature**: `def history_patch_b2_b2_dd81(id_template: str, *, format_: FormatOrStr | None = None, id_: str | None = None, record_manager_id: str | None = None, record_manager: str | None = None, create_user_id: str | None = None, create_user_name: str | None = None, edit_user_id: str | None = None, edit_user_name: str | None = None, contact_email: str | None = None, contact_phone: str | None = None, contact_phone_ext: str | None = None, contact_company: str | None = None, is_private: bool | None = None, details: str | None = None, regarding: str | None = None, duration: str | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, outlook_id: str | None = None, history_type_id: int | None = None, history_type: ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantCzfkdr | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`
- **Params**: `id_template` — path `id` · `format_` — query `format` · `id_` — form field `id` · `record_manager_id` — form field `recordManagerID` · `record_manager` — form field `recordManager` · `create_user_id` — form field `createUserID` · `create_user_name` — form field `createUserName` · `edit_user_id` — form field `editUserID` · `edit_user_name` — form field `editUserName` · `contact_email` — form field `contactEmail` · `contact_phone` — form field `contactPhone` · `contact_phone_ext` — form field `contactPhoneExt` · `contact_company` — form field `contactCompany` · `is_private` — form field `isPrivate` · `details` — form field · `regarding` — form field · `duration` — form field · `start_time` — form field `startTime` · `end_time` — form field `endTime` · `outlook_id` — form field `outlookID` · `history_type_id` — form field `historyTypeID` · `history_type` — form field `historyType` · `created` — form field · `edited` — form field · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field · `attachment` — form field
- **Returns (parsed)**: `ActWebApiModelsHistoriesHistory`
- **Returns (raw)**: `ApiResult[ActWebApiModelsHistoriesHistory, HistoryPatchB2B2Dd81ErrorBody]`
- **Error**: `HistoryPatchB2B2Dd81ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsHistoriesHistoryType` | `act/models/act_web_api_models_histories_history_type.py` |
| `ActWebApiModelsHistoriesHistoryTypeDict` | `act/models/act_web_api_models_histories_history_type.py` |
| `ActWebApiModelsCompaniesEmbeddedCompany` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsCompaniesEmbeddedCompanyDict` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsContactsEmbeddedContact` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsContactsEmbeddedContactDict` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsGroupsEmbeddedGroup` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsGroupsEmbeddedGroupDict` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunity` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunityDict` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantCzfkdr` | `act/models/act_web_api_models_attachments_attachment_variant_czfkdr.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict` | `act/models/act_web_api_models_attachments_attachment_variant_czfkdr.py` |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `HistoryPatchB2B2Dd81ErrorBody` | `act/errors/history_patch_b2_b2_dd81_error.py` |

### client.history.history_post_e2_b6_cabd

- **Route**: `POST /api/History`
- **Signature**: `def history_post_e2_b6_cabd(*, format_: FormatOrStr | None = None, id_: str | None = None, record_manager_id: str | None = None, record_manager: str | None = None, create_user_id: str | None = None, create_user_name: str | None = None, edit_user_id: str | None = None, edit_user_name: str | None = None, contact_email: str | None = None, contact_phone: str | None = None, contact_phone_ext: str | None = None, contact_company: str | None = None, is_private: bool | None = None, details: str | None = None, regarding: str | None = None, duration: str | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, outlook_id: str | None = None, history_type_id: int | None = None, history_type: ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantCzfkdr | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — query `format` · `id_` — form field `id` · `record_manager_id` — form field `recordManagerID` · `record_manager` — form field `recordManager` · `create_user_id` — form field `createUserID` · `create_user_name` — form field `createUserName` · `edit_user_id` — form field `editUserID` · `edit_user_name` — form field `editUserName` · `contact_email` — form field `contactEmail` · `contact_phone` — form field `contactPhone` · `contact_phone_ext` — form field `contactPhoneExt` · `contact_company` — form field `contactCompany` · `is_private` — form field `isPrivate` · `details` — form field · `regarding` — form field · `duration` — form field · `start_time` — form field `startTime` · `end_time` — form field `endTime` · `outlook_id` — form field `outlookID` · `history_type_id` — form field `historyTypeID` · `history_type` — form field `historyType` · `created` — form field · `edited` — form field · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field · `attachment` — form field
- **Returns (parsed)**: `ActWebApiModelsHistoriesHistory`
- **Returns (raw)**: `ApiResult[ActWebApiModelsHistoriesHistory, HistoryPostE2B6CabdErrorBody]`
- **Error**: `HistoryPostE2B6CabdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsHistoriesHistoryType` | `act/models/act_web_api_models_histories_history_type.py` |
| `ActWebApiModelsHistoriesHistoryTypeDict` | `act/models/act_web_api_models_histories_history_type.py` |
| `ActWebApiModelsCompaniesEmbeddedCompany` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsCompaniesEmbeddedCompanyDict` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsContactsEmbeddedContact` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsContactsEmbeddedContactDict` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsGroupsEmbeddedGroup` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsGroupsEmbeddedGroupDict` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunity` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunityDict` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantCzfkdr` | `act/models/act_web_api_models_attachments_attachment_variant_czfkdr.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict` | `act/models/act_web_api_models_attachments_attachment_variant_czfkdr.py` |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `HistoryPostE2B6CabdErrorBody` | `act/errors/history_post_e2_b6_cabd_error.py` |

### client.history.history_put_contact_in_history_59_f6_f097

- **Route**: `PUT /api/history/{id}/contacts/{contactId}`
- **Signature**: `def history_put_contact_in_history_59_f6_f097(id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `contact_id`
- **Params**: `id_` — path `id` · `contact_id` — path `contactId`
- **Returns (parsed)**: `ActWebApiModelsHistoriesHistory`
- **Returns (raw)**: `ApiResult[ActWebApiModelsHistoriesHistory, HistoryPutContactInHistory59F6F097ErrorBody]`
- **Error**: `HistoryPutContactInHistory59F6F097ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `HistoryPutContactInHistory59F6F097ErrorBody` | `act/errors/history_put_contact_in_history59_f6_f097_error.py` |

### client.history.history_put_5_ef99_b3_d

- **Route**: `PUT /api/History/{id}`
- **Signature**: `def history_put_5_ef99_b3_d(id_template: str, *, format_: FormatOrStr | None = None, id_: str | None = None, record_manager_id: str | None = None, record_manager: str | None = None, create_user_id: str | None = None, create_user_name: str | None = None, edit_user_id: str | None = None, edit_user_name: str | None = None, contact_email: str | None = None, contact_phone: str | None = None, contact_phone_ext: str | None = None, contact_company: str | None = None, is_private: bool | None = None, details: str | None = None, regarding: str | None = None, duration: str | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, outlook_id: str | None = None, history_type_id: int | None = None, history_type: ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantCzfkdr | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`
- **Params**: `id_template` — path `id` · `format_` — query `format` · `id_` — form field `id` · `record_manager_id` — form field `recordManagerID` · `record_manager` — form field `recordManager` · `create_user_id` — form field `createUserID` · `create_user_name` — form field `createUserName` · `edit_user_id` — form field `editUserID` · `edit_user_name` — form field `editUserName` · `contact_email` — form field `contactEmail` · `contact_phone` — form field `contactPhone` · `contact_phone_ext` — form field `contactPhoneExt` · `contact_company` — form field `contactCompany` · `is_private` — form field `isPrivate` · `details` — form field · `regarding` — form field · `duration` — form field · `start_time` — form field `startTime` · `end_time` — form field `endTime` · `outlook_id` — form field `outlookID` · `history_type_id` — form field `historyTypeID` · `history_type` — form field `historyType` · `created` — form field · `edited` — form field · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field · `attachment` — form field
- **Returns (parsed)**: `ActWebApiModelsHistoriesHistory`
- **Returns (raw)**: `ApiResult[ActWebApiModelsHistoriesHistory, HistoryPut5Ef99B3DErrorBody]`
- **Error**: `HistoryPut5Ef99B3DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsHistoriesHistoryType` | `act/models/act_web_api_models_histories_history_type.py` |
| `ActWebApiModelsHistoriesHistoryTypeDict` | `act/models/act_web_api_models_histories_history_type.py` |
| `ActWebApiModelsCompaniesEmbeddedCompany` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsCompaniesEmbeddedCompanyDict` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsContactsEmbeddedContact` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsContactsEmbeddedContactDict` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsGroupsEmbeddedGroup` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsGroupsEmbeddedGroupDict` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunity` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunityDict` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantCzfkdr` | `act/models/act_web_api_models_attachments_attachment_variant_czfkdr.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict` | `act/models/act_web_api_models_attachments_attachment_variant_czfkdr.py` |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `HistoryPut5Ef99B3DErrorBody` | `act/errors/history_put5_ef99_b3_d_error.py` |

