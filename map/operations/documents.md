<!-- Generated file — do not edit; regenerated with the SDK. -->

# Documents — operations

Accessor: `client.documents` · Source: `act/apis/documents.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.documents.documents_delete_279427_f5

- **Route**: `DELETE /api/Documents/{id}`
- **Signature**: `def documents_delete_279427_f5(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DocumentsDelete279427F5ErrorBody]`
- **Error**: `DocumentsDelete279427F5ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 423, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `DocumentsDelete279427F5ErrorBody` | `act/errors/documents_delete279427_f5_error.py` |

### client.documents.documents_get_by_company_c720909_d

- **Route**: `GET /api/companies/{id}/documents`
- **Signature**: `def documents_get_by_company_c720909_d(id_: str, *, show_for: ShowForOrStr | None = None, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `show_for` — query `showFor` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsHistoriesHistory]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsHistoriesHistory], DocumentsGetByCompanyC720909DErrorBody]`
- **Error**: `DocumentsGetByCompanyC720909DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ShowForOrStr` | `act/models/enums/show_for.py` |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `DocumentsGetByCompanyC720909DErrorBody` | `act/errors/documents_get_by_company_c720909_d_error.py` |

### client.documents.documents_get_by_contact_82_b4_a666

- **Route**: `GET /api/contacts/{id}/documents`
- **Signature**: `def documents_get_by_contact_82_b4_a666(id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsHistoriesHistory]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsHistoriesHistory], DocumentsGetByContact82B4A666ErrorBody]`
- **Error**: `DocumentsGetByContact82B4A666ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `DocumentsGetByContact82B4A666ErrorBody` | `act/errors/documents_get_by_contact82_b4_a666_error.py` |

### client.documents.documents_get_by_group_ee07_fd6_e

- **Route**: `GET /api/groups/{id}/documents`
- **Signature**: `def documents_get_by_group_ee07_fd6_e(id_: str, *, show_for: ShowForDocumentsGetByGroupEe07Fd6EOrStr | None = None, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `show_for` — query `showFor` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsHistoriesHistory]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsHistoriesHistory], DocumentsGetByGroupEe07Fd6EErrorBody]`
- **Error**: `DocumentsGetByGroupEe07Fd6EErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ShowForDocumentsGetByGroupEe07Fd6EOrStr` | `act/models/enums/show_for_documents_get_by_group_ee07_fd6_e.py` |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `DocumentsGetByGroupEe07Fd6EErrorBody` | `act/errors/documents_get_by_group_ee07_fd6_e_error.py` |

### client.documents.documents_get_by_opportunity_fcf404_d8

- **Route**: `GET /api/opportunities/{id}/documents`
- **Signature**: `def documents_get_by_opportunity_fcf404_d8(id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsHistoriesHistory]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsHistoriesHistory], DocumentsGetByOpportunityFcf404D8ErrorBody]`
- **Error**: `DocumentsGetByOpportunityFcf404D8ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `DocumentsGetByOpportunityFcf404D8ErrorBody` | `act/errors/documents_get_by_opportunity_fcf404_d8_error.py` |

### client.documents.documents_get_7_bf30_d0_c

- **Route**: `GET /api/Documents/{id}`
- **Signature**: `def documents_get_7_bf30_d0_c(id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `format_` — query `format`
- **Returns (parsed)**: `ActWebApiModelsHistoriesHistory`
- **Returns (raw)**: `ApiResult[ActWebApiModelsHistoriesHistory, DocumentsGet7Bf30D0CErrorBody]`
- **Error**: `DocumentsGet7Bf30D0CErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `DocumentsGet7Bf30D0CErrorBody` | `act/errors/documents_get7_bf30_d0_c_error.py` |

### client.documents.documents_get_b0_f423_df

- **Route**: `GET /api/Documents`
- **Signature**: `def documents_get_b0_f423_df(*, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsHistoriesHistory]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsHistoriesHistory], DocumentsGetB0F423DfErrorBody]`
- **Error**: `DocumentsGetB0F423DfErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsHistoriesHistory` | `act/models/act_web_api_models_histories_history.py` |
| `DocumentsGetB0F423DfErrorBody` | `act/errors/documents_get_b0_f423_df_error.py` |

### client.documents.documents_post_eff22_da1

- **Route**: `POST /api/Documents`
- **Signature**: `def documents_post_eff22_da1(*, format_: FormatOrStr | None = None, id_: str | None = None, record_manager_id: str | None = None, record_manager: str | None = None, create_user_id: str | None = None, create_user_name: str | None = None, edit_user_id: str | None = None, edit_user_name: str | None = None, contact_email: str | None = None, contact_phone: str | None = None, contact_phone_ext: str | None = None, contact_company: str | None = None, is_private: bool | None = None, details: str | None = None, regarding: str | None = None, duration: str | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, outlook_id: str | None = None, history_type_id: int | None = None, history_type: ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantCzfkdr | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — query `format` · `id_` — form field `id` · `record_manager_id` — form field `recordManagerID` · `record_manager` — form field `recordManager` · `create_user_id` — form field `createUserID` · `create_user_name` — form field `createUserName` · `edit_user_id` — form field `editUserID` · `edit_user_name` — form field `editUserName` · `contact_email` — form field `contactEmail` · `contact_phone` — form field `contactPhone` · `contact_phone_ext` — form field `contactPhoneExt` · `contact_company` — form field `contactCompany` · `is_private` — form field `isPrivate` · `details` — form field · `regarding` — form field · `duration` — form field · `start_time` — form field `startTime` · `end_time` — form field `endTime` · `outlook_id` — form field `outlookID` · `history_type_id` — form field `historyTypeID` · `history_type` — form field `historyType` · `created` — form field · `edited` — form field · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field · `attachment` — form field
- **Returns (parsed)**: `ActWebApiModelsHistoriesHistory`
- **Returns (raw)**: `ApiResult[ActWebApiModelsHistoriesHistory, DocumentsPostEff22Da1ErrorBody]`
- **Error**: `DocumentsPostEff22Da1ErrorBody` — **Case A (typed)**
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
| `DocumentsPostEff22Da1ErrorBody` | `act/errors/documents_post_eff22_da1_error.py` |

### client.documents.documents_put_33_a1_cd5_b

- **Route**: `PUT /api/Documents/{id}`
- **Signature**: `def documents_put_33_a1_cd5_b(id_template: str, *, format_: FormatOrStr | None = None, id_: str | None = None, record_manager_id: str | None = None, record_manager: str | None = None, create_user_id: str | None = None, create_user_name: str | None = None, edit_user_id: str | None = None, edit_user_name: str | None = None, contact_email: str | None = None, contact_phone: str | None = None, contact_phone_ext: str | None = None, contact_company: str | None = None, is_private: bool | None = None, details: str | None = None, regarding: str | None = None, duration: str | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, outlook_id: str | None = None, history_type_id: int | None = None, history_type: ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantCzfkdr | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`
- **Params**: `id_template` — path `id` · `format_` — query `format` · `id_` — form field `id` · `record_manager_id` — form field `recordManagerID` · `record_manager` — form field `recordManager` · `create_user_id` — form field `createUserID` · `create_user_name` — form field `createUserName` · `edit_user_id` — form field `editUserID` · `edit_user_name` — form field `editUserName` · `contact_email` — form field `contactEmail` · `contact_phone` — form field `contactPhone` · `contact_phone_ext` — form field `contactPhoneExt` · `contact_company` — form field `contactCompany` · `is_private` — form field `isPrivate` · `details` — form field · `regarding` — form field · `duration` — form field · `start_time` — form field `startTime` · `end_time` — form field `endTime` · `outlook_id` — form field `outlookID` · `history_type_id` — form field `historyTypeID` · `history_type` — form field `historyType` · `created` — form field · `edited` — form field · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field · `attachment` — form field
- **Returns (parsed)**: `ActWebApiModelsHistoriesHistory`
- **Returns (raw)**: `ApiResult[ActWebApiModelsHistoriesHistory, DocumentsPut33A1Cd5BErrorBody]`
- **Error**: `DocumentsPut33A1Cd5BErrorBody` — **Case A (typed)**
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
| `DocumentsPut33A1Cd5BErrorBody` | `act/errors/documents_put33_a1_cd5_b_error.py` |

