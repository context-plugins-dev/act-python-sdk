<!-- Generated file — do not edit; regenerated with the SDK. -->

# SupplementalFiles — operations

Accessor: `client.supplemental_files` · Source: `act/apis/supplemental_files.py` · 16 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.supplemental_files.supplemental_files_delete_by_activity_6_e842025

- **Route**: `DELETE /api/attachments/activities/{id}`
- **Signature**: `def supplemental_files_delete_by_activity_6_e842025(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SupplementalFilesDeleteByActivity6E842025ErrorBody]`
- **Error**: `SupplementalFilesDeleteByActivity6E842025ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 423, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `SupplementalFilesDeleteByActivity6E842025ErrorBody` | `act/errors/supplemental_files_delete_by_activity6_e842025_error.py` |

### client.supplemental_files.supplemental_files_delete_by_document_d3_d6_ec90

- **Route**: `DELETE /api/attachments/documents/{id}`
- **Signature**: `def supplemental_files_delete_by_document_d3_d6_ec90(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SupplementalFilesDeleteByDocumentD3D6Ec90ErrorBody]`
- **Error**: `SupplementalFilesDeleteByDocumentD3D6Ec90ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 423, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `SupplementalFilesDeleteByDocumentD3D6Ec90ErrorBody` | `act/errors/supplemental_files_delete_by_document_d3_d6_ec90_error.py` |

### client.supplemental_files.supplemental_files_delete_by_history_a660565_d

- **Route**: `DELETE /api/attachments/history/{id}`
- **Signature**: `def supplemental_files_delete_by_history_a660565_d(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SupplementalFilesDeleteByHistoryA660565DErrorBody]`
- **Error**: `SupplementalFilesDeleteByHistoryA660565DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `SupplementalFilesDeleteByHistoryA660565DErrorBody` | `act/errors/supplemental_files_delete_by_history_a660565_d_error.py` |

### client.supplemental_files.supplemental_files_delete_by_note_6_c96060_f

- **Route**: `DELETE /api/attachments/notes/{id}`
- **Signature**: `def supplemental_files_delete_by_note_6_c96060_f(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SupplementalFilesDeleteByNote6C96060FErrorBody]`
- **Error**: `SupplementalFilesDeleteByNote6C96060FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 423, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `SupplementalFilesDeleteByNote6C96060FErrorBody` | `act/errors/supplemental_files_delete_by_note6_c96060_f_error.py` |

### client.supplemental_files.supplemental_files_get_by_activity_cf24_b225

- **Route**: `GET /api/attachments/activities/{id}`
- **Signature**: `def supplemental_files_get_by_activity_cf24_b225(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SupplementalFilesGetByActivityCf24B225ErrorBody]`
- **Error**: `SupplementalFilesGetByActivityCf24B225ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `SupplementalFilesGetByActivityCf24B225ErrorBody` | `act/errors/supplemental_files_get_by_activity_cf24_b225_error.py` |

### client.supplemental_files.supplemental_files_get_by_document_969374_c4

- **Route**: `GET /api/attachments/documents/{id}`
- **Signature**: `def supplemental_files_get_by_document_969374_c4(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SupplementalFilesGetByDocument969374C4ErrorBody]`
- **Error**: `SupplementalFilesGetByDocument969374C4ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `SupplementalFilesGetByDocument969374C4ErrorBody` | `act/errors/supplemental_files_get_by_document969374_c4_error.py` |

### client.supplemental_files.supplemental_files_get_by_history_c6_fd6_d97

- **Route**: `GET /api/attachments/history/{id}`
- **Signature**: `def supplemental_files_get_by_history_c6_fd6_d97(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SupplementalFilesGetByHistoryC6Fd6D97ErrorBody]`
- **Error**: `SupplementalFilesGetByHistoryC6Fd6D97ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `SupplementalFilesGetByHistoryC6Fd6D97ErrorBody` | `act/errors/supplemental_files_get_by_history_c6_fd6_d97_error.py` |

### client.supplemental_files.supplemental_files_get_by_note_e6495_e1_b

- **Route**: `GET /api/attachments/notes/{id}`
- **Signature**: `def supplemental_files_get_by_note_e6495_e1_b(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SupplementalFilesGetByNoteE6495E1BErrorBody]`
- **Error**: `SupplementalFilesGetByNoteE6495E1BErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `SupplementalFilesGetByNoteE6495E1BErrorBody` | `act/errors/supplemental_files_get_by_note_e6495_e1_b_error.py` |

### client.supplemental_files.supplemental_files_get_layout_definition_b202_bfc9

- **Route**: `GET /api/layouts/{filename}`
- **Signature**: `def supplemental_files_get_layout_definition_b202_bfc9(filename: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `filename`
- **Params**: `filename` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SupplementalFilesGetLayoutDefinitionB202Bfc9ErrorBody]`
- **Error**: `SupplementalFilesGetLayoutDefinitionB202Bfc9ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `SupplementalFilesGetLayoutDefinitionB202Bfc9ErrorBody` | `act/errors/supplemental_files_get_layout_definition_b202_bfc9_error.py` |

### client.supplemental_files.supplemental_files_get_layout_definitions_a76_a2_fac

- **Route**: `GET /api/layouts`
- **Signature**: `def supplemental_files_get_layout_definitions_a76_a2_fac(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsSupplementalFilesLayout]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsSupplementalFilesLayout], SupplementalFilesGetLayoutDefinitionsA76A2FacErrorBody]`
- **Error**: `SupplementalFilesGetLayoutDefinitionsA76A2FacErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsSupplementalFilesLayout` | `act/models/act_web_api_models_supplemental_files_layout.py` |
| `SupplementalFilesGetLayoutDefinitionsA76A2FacErrorBody` | `act/errors/supplemental_files_get_layout_definitions_a76_a2_fac_error.py` |

### client.supplemental_files.supplemental_files_get_upload_status_a24_af9_d4

- **Route**: `GET /api/attachments/{id}/upload-status`
- **Signature**: `def supplemental_files_get_upload_status_a24_af9_d4(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SupplementalFilesGetUploadStatusA24Af9D4ErrorBody]`
- **Error**: `SupplementalFilesGetUploadStatusA24Af9D4ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, anything unmapped]

| Type | Source |
| --- | --- |
| `SupplementalFilesGetUploadStatusA24Af9D4ErrorBody` | `act/errors/supplemental_files_get_upload_status_a24_af9_d4_error.py` |

### client.supplemental_files.supplemental_files_post_activity_attachment_1_e201089

- **Route**: `POST /api/attachments/activities/{id}`
- **Signature**: `def supplemental_files_post_activity_attachment_1_e201089(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsAttachmentsAttachment`
- **Returns (raw)**: `ApiResult[ActWebApiModelsAttachmentsAttachment, SupplementalFilesPostActivityAttachment1E201089ErrorBody]`
- **Error**: `SupplementalFilesPostActivityAttachment1E201089ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 409, 415, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAttachmentsAttachment` | `act/models/act_web_api_models_attachments_attachment.py` |
| `SupplementalFilesPostActivityAttachment1E201089ErrorBody` | `act/errors/supplemental_files_post_activity_attachment1_e201089_error.py` |

### client.supplemental_files.supplemental_files_post_document_attachments_32_fdfb20

- **Route**: `POST /api/attachments/documents/{id}`
- **Signature**: `def supplemental_files_post_document_attachments_32_fdfb20(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsAttachmentsAttachment`
- **Returns (raw)**: `ApiResult[ActWebApiModelsAttachmentsAttachment, SupplementalFilesPostDocumentAttachments32Fdfb20ErrorBody]`
- **Error**: `SupplementalFilesPostDocumentAttachments32Fdfb20ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 409, 415, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAttachmentsAttachment` | `act/models/act_web_api_models_attachments_attachment.py` |
| `SupplementalFilesPostDocumentAttachments32Fdfb20ErrorBody` | `act/errors/supplemental_files_post_document_attachments32_fdfb20_error.py` |

### client.supplemental_files.supplemental_files_post_history_attachments_b509_af9_d

- **Route**: `POST /api/attachments/history/{id}`
- **Signature**: `def supplemental_files_post_history_attachments_b509_af9_d(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsAttachmentsAttachment`
- **Returns (raw)**: `ApiResult[ActWebApiModelsAttachmentsAttachment, SupplementalFilesPostHistoryAttachmentsB509Af9DErrorBody]`
- **Error**: `SupplementalFilesPostHistoryAttachmentsB509Af9DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 409, 415, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAttachmentsAttachment` | `act/models/act_web_api_models_attachments_attachment.py` |
| `SupplementalFilesPostHistoryAttachmentsB509Af9DErrorBody` | `act/errors/supplemental_files_post_history_attachments_b509_af9_d_error.py` |

### client.supplemental_files.supplemental_files_post_note_attachments_acc89468

- **Route**: `POST /api/attachments/notes/{id}`
- **Signature**: `def supplemental_files_post_note_attachments_acc89468(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsAttachmentsAttachment`
- **Returns (raw)**: `ApiResult[ActWebApiModelsAttachmentsAttachment, SupplementalFilesPostNoteAttachmentsAcc89468ErrorBody]`
- **Error**: `SupplementalFilesPostNoteAttachmentsAcc89468ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 409, 415, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAttachmentsAttachment` | `act/models/act_web_api_models_attachments_attachment.py` |
| `SupplementalFilesPostNoteAttachmentsAcc89468ErrorBody` | `act/errors/supplemental_files_post_note_attachments_acc89468_error.py` |

### client.supplemental_files.supplemental_files_post_templates_e92_ab914

- **Route**: `POST /api/templates`
- **Signature**: `def supplemental_files_post_templates_e92_ab914(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsAttachmentsAttachment`
- **Returns (raw)**: `ApiResult[ActWebApiModelsAttachmentsAttachment, SupplementalFilesPostTemplatesE92Ab914ErrorBody]`
- **Error**: `SupplementalFilesPostTemplatesE92Ab914ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 409, 415, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAttachmentsAttachment` | `act/models/act_web_api_models_attachments_attachment.py` |
| `SupplementalFilesPostTemplatesE92Ab914ErrorBody` | `act/errors/supplemental_files_post_templates_e92_ab914_error.py` |

