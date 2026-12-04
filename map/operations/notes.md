<!-- Generated file — do not edit; regenerated with the SDK. -->

# Notes — operations

Accessor: `client.notes` · Source: `act/apis/notes.py` · 16 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.notes.notes_deprecate_disassociate_note_from_contact_a08_a29_ee

- **Route**: `POST /api/notes/{id}/contacts/{contactId}`
- **Signature**: `def notes_deprecate_disassociate_note_from_contact_a08_a29_ee(id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `contact_id`
- **Params**: `id_` — path `id` · `contact_id` — path `contactId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], NotesDeprecateDisassociateNoteFromContactA08A29EeErrorBody]`
- **Error**: `NotesDeprecateDisassociateNoteFromContactA08A29EeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `NotesDeprecateDisassociateNoteFromContactA08A29EeErrorBody` | `act/errors/notes_deprecate_disassociate_note_from_contact_a08_a29_ee_error.py` |

### client.notes.notes_delete_note_from_contact_285_bfdc0

- **Route**: `DELETE /api/contacts/{contactId}/notes/{id}`
- **Signature**: `def notes_delete_note_from_contact_285_bfdc0(id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `contact_id`
- **Params**: `id_` — path `id` · `contact_id` — path `contactId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], NotesDeleteNoteFromContact285Bfdc0ErrorBody]`
- **Error**: `NotesDeleteNoteFromContact285Bfdc0ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `NotesDeleteNoteFromContact285Bfdc0ErrorBody` | `act/errors/notes_delete_note_from_contact285_bfdc0_error.py` |

### client.notes.notes_delete_158_a8476

- **Route**: `DELETE /api/notes/{id}`
- **Signature**: `def notes_delete_158_a8476(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], NotesDelete158A8476ErrorBody]`
- **Error**: `NotesDelete158A8476ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `NotesDelete158A8476ErrorBody` | `act/errors/notes_delete158_a8476_error.py` |

### client.notes.notes_disassociate_note_from_contact_8_feb308_d

- **Route**: `DELETE /api/notes/{id}/contacts/{contactId}`
- **Signature**: `def notes_disassociate_note_from_contact_8_feb308_d(id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `contact_id`
- **Params**: `id_` — path `id` · `contact_id` — path `contactId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], NotesDisassociateNoteFromContact8Feb308DErrorBody]`
- **Error**: `NotesDisassociateNoteFromContact8Feb308DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `NotesDisassociateNoteFromContact8Feb308DErrorBody` | `act/errors/notes_disassociate_note_from_contact8_feb308_d_error.py` |

### client.notes.notes_get_by_companies_afa93_dff

- **Route**: `GET /api/companies/{id}/notes`
- **Signature**: `def notes_get_by_companies_afa93_dff(id_: str, *, show_for: ShowForOrStr | None = None, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `show_for` — query `showFor` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsNotesNote]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsNotesNote], NotesGetByCompaniesAfa93DffErrorBody]`
- **Error**: `NotesGetByCompaniesAfa93DffErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ShowForOrStr` | `act/models/enums/show_for.py` |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsNotesNote` | `act/models/act_web_api_models_notes_note.py` |
| `NotesGetByCompaniesAfa93DffErrorBody` | `act/errors/notes_get_by_companies_afa93_dff_error.py` |

### client.notes.notes_get_by_contact_0_ecbdd59

- **Route**: `GET /api/contacts/{id}/notes`
- **Signature**: `def notes_get_by_contact_0_ecbdd59(id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsNotesNote]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsNotesNote], NotesGetByContact0Ecbdd59ErrorBody]`
- **Error**: `NotesGetByContact0Ecbdd59ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsNotesNote` | `act/models/act_web_api_models_notes_note.py` |
| `NotesGetByContact0Ecbdd59ErrorBody` | `act/errors/notes_get_by_contact0_ecbdd59_error.py` |

### client.notes.notes_get_by_group_dep_998_be8_ab

- **Route**: `GET /api/group/{id}/notes`
- **Signature**: `def notes_get_by_group_dep_998_be8_ab(id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsNotesNote]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsNotesNote], NotesGetByGroupDep998Be8AbErrorBody]`
- **Error**: `NotesGetByGroupDep998Be8AbErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsNotesNote` | `act/models/act_web_api_models_notes_note.py` |
| `NotesGetByGroupDep998Be8AbErrorBody` | `act/errors/notes_get_by_group_dep998_be8_ab_error.py` |

### client.notes.notes_get_by_group_032215_ff

- **Route**: `GET /api/groups/{id}/notes`
- **Signature**: `def notes_get_by_group_032215_ff(id_: str, *, show_for: ShowForNotesGetByGroup032215FfOrStr | None = None, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `show_for` — query `showFor` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsNotesNote]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsNotesNote], NotesGetByGroup032215FfErrorBody]`
- **Error**: `NotesGetByGroup032215FfErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ShowForNotesGetByGroup032215FfOrStr` | `act/models/enums/show_for_notes_get_by_group032215_ff.py` |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsNotesNote` | `act/models/act_web_api_models_notes_note.py` |
| `NotesGetByGroup032215FfErrorBody` | `act/errors/notes_get_by_group032215_ff_error.py` |

### client.notes.notes_get_by_opportunity_deprecated_8998_bfa6

- **Route**: `GET /api/opportunity/{id}/notes`
- **Signature**: `def notes_get_by_opportunity_deprecated_8998_bfa6(id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsNotesNote]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsNotesNote], NotesGetByOpportunityDeprecated8998Bfa6ErrorBody]`
- **Error**: `NotesGetByOpportunityDeprecated8998Bfa6ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsNotesNote` | `act/models/act_web_api_models_notes_note.py` |
| `NotesGetByOpportunityDeprecated8998Bfa6ErrorBody` | `act/errors/notes_get_by_opportunity_deprecated8998_bfa6_error.py` |

### client.notes.notes_get_by_opportunity_db8_ccf05

- **Route**: `GET /api/opportunities/{id}/notes`
- **Signature**: `def notes_get_by_opportunity_db8_ccf05(id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsNotesNote]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsNotesNote], NotesGetByOpportunityDb8Ccf05ErrorBody]`
- **Error**: `NotesGetByOpportunityDb8Ccf05ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsNotesNote` | `act/models/act_web_api_models_notes_note.py` |
| `NotesGetByOpportunityDb8Ccf05ErrorBody` | `act/errors/notes_get_by_opportunity_db8_ccf05_error.py` |

### client.notes.notes_get_2_c9_bcb52

- **Route**: `GET /api/notes/{id}`
- **Signature**: `def notes_get_2_c9_bcb52(id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `format_` — query `format`
- **Returns (parsed)**: `ActWebApiModelsNotesNote`
- **Returns (raw)**: `ApiResult[ActWebApiModelsNotesNote, NotesGet2C9Bcb52ErrorBody]`
- **Error**: `NotesGet2C9Bcb52ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsNotesNote` | `act/models/act_web_api_models_notes_note.py` |
| `NotesGet2C9Bcb52ErrorBody` | `act/errors/notes_get2_c9_bcb52_error.py` |

### client.notes.notes_get_82_ba5566

- **Route**: `GET /api/notes`
- **Signature**: `def notes_get_82_ba5566(*, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsNotesNote]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsNotesNote], NotesGet82Ba5566ErrorBody]`
- **Error**: `NotesGet82Ba5566ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsNotesNote` | `act/models/act_web_api_models_notes_note.py` |
| `NotesGet82Ba5566ErrorBody` | `act/errors/notes_get82_ba5566_error.py` |

### client.notes.notes_patch_5_f3_a0_f8_f

- **Route**: `PATCH /api/notes/{id}`
- **Signature**: `def notes_patch_5_f3_a0_f8_f(id_template: str, *, format_: FormatOrStr | None = None, id_: str | None = None, record_manager: str | None = None, record_manager_id: str | None = None, create_user_id: str | None = None, is_private: bool | None = None, note_text: str | None = None, note_type_id: int | None = None, display_date: RFC3339DateTime | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantEvjgva | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`
- **Params**: `id_template` — path `id` · `format_` — query `format` · `id_` — form field `id` · `record_manager` — form field `recordManager` · `record_manager_id` — form field `recordManagerID` · `create_user_id` — form field `createUserID` · `is_private` — form field `isPrivate` · `note_text` — form field `noteText` · `note_type_id` — form field `noteTypeID` · `display_date` — form field `displayDate` · `created` — form field · `edited` — form field · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field · `attachment` — form field
- **Returns (parsed)**: `ActWebApiModelsNotesNote`
- **Returns (raw)**: `ApiResult[ActWebApiModelsNotesNote, NotesPatch5F3A0F8FErrorBody]`
- **Error**: `NotesPatch5F3A0F8FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsCompaniesEmbeddedCompany` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsCompaniesEmbeddedCompanyDict` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsContactsEmbeddedContact` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsContactsEmbeddedContactDict` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsGroupsEmbeddedGroup` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsGroupsEmbeddedGroupDict` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunity` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunityDict` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgva` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsNotesNote` | `act/models/act_web_api_models_notes_note.py` |
| `NotesPatch5F3A0F8FErrorBody` | `act/errors/notes_patch5_f3_a0_f8_f_error.py` |

### client.notes.notes_post_de6_d7616

- **Route**: `POST /api/notes`
- **Signature**: `def notes_post_de6_d7616(*, format_: FormatOrStr | None = None, id_: str | None = None, record_manager: str | None = None, record_manager_id: str | None = None, create_user_id: str | None = None, is_private: bool | None = None, note_text: str | None = None, note_type_id: int | None = None, display_date: RFC3339DateTime | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantEvjgva | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — query `format` · `id_` — form field `id` · `record_manager` — form field `recordManager` · `record_manager_id` — form field `recordManagerID` · `create_user_id` — form field `createUserID` · `is_private` — form field `isPrivate` · `note_text` — form field `noteText` · `note_type_id` — form field `noteTypeID` · `display_date` — form field `displayDate` · `created` — form field · `edited` — form field · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field · `attachment` — form field
- **Returns (parsed)**: `ActWebApiModelsNotesNote`
- **Returns (raw)**: `ApiResult[ActWebApiModelsNotesNote, NotesPostDe6D7616ErrorBody]`
- **Error**: `NotesPostDe6D7616ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsCompaniesEmbeddedCompany` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsCompaniesEmbeddedCompanyDict` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsContactsEmbeddedContact` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsContactsEmbeddedContactDict` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsGroupsEmbeddedGroup` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsGroupsEmbeddedGroupDict` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunity` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunityDict` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgva` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsNotesNote` | `act/models/act_web_api_models_notes_note.py` |
| `NotesPostDe6D7616ErrorBody` | `act/errors/notes_post_de6_d7616_error.py` |

### client.notes.notes_put_contact_in_note_e698_d4_d1

- **Route**: `PUT /api/notes/{id}/contacts/{contactId}`
- **Signature**: `def notes_put_contact_in_note_e698_d4_d1(id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `contact_id`
- **Params**: `id_` — path `id` · `contact_id` — path `contactId`
- **Returns (parsed)**: `ActWebApiModelsNotesNote`
- **Returns (raw)**: `ApiResult[ActWebApiModelsNotesNote, NotesPutContactInNoteE698D4D1ErrorBody]`
- **Error**: `NotesPutContactInNoteE698D4D1ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsNotesNote` | `act/models/act_web_api_models_notes_note.py` |
| `NotesPutContactInNoteE698D4D1ErrorBody` | `act/errors/notes_put_contact_in_note_e698_d4_d1_error.py` |

### client.notes.notes_put_3281_df1_b

- **Route**: `PUT /api/notes/{id}`
- **Signature**: `def notes_put_3281_df1_b(id_template: str, *, format_: FormatOrStr | None = None, id_: str | None = None, record_manager: str | None = None, record_manager_id: str | None = None, create_user_id: str | None = None, is_private: bool | None = None, note_text: str | None = None, note_type_id: int | None = None, display_date: RFC3339DateTime | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantEvjgva | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`
- **Params**: `id_template` — path `id` · `format_` — query `format` · `id_` — form field `id` · `record_manager` — form field `recordManager` · `record_manager_id` — form field `recordManagerID` · `create_user_id` — form field `createUserID` · `is_private` — form field `isPrivate` · `note_text` — form field `noteText` · `note_type_id` — form field `noteTypeID` · `display_date` — form field `displayDate` · `created` — form field · `edited` — form field · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field · `attachment` — form field
- **Returns (parsed)**: `ActWebApiModelsNotesNote`
- **Returns (raw)**: `ApiResult[ActWebApiModelsNotesNote, NotesPut3281Df1BErrorBody]`
- **Error**: `NotesPut3281Df1BErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsCompaniesEmbeddedCompany` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsCompaniesEmbeddedCompanyDict` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsContactsEmbeddedContact` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsContactsEmbeddedContactDict` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsGroupsEmbeddedGroup` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsGroupsEmbeddedGroupDict` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunity` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunityDict` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgva` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsNotesNote` | `act/models/act_web_api_models_notes_note.py` |
| `NotesPut3281Df1BErrorBody` | `act/errors/notes_put3281_df1_b_error.py` |

