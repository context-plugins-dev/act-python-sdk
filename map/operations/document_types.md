<!-- Generated file — do not edit; regenerated with the SDK. -->

# DocumentTypes — operations

Accessor: `client.document_types` · Source: `act/apis/document_types.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.document_types.document_types_get_history_types_by_document_type_82_e4_f41_a

- **Route**: `GET /api/documents/history-types/{name}`
- **Signature**: `def document_types_get_history_types_by_document_type_82_e4_f41_a(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path
- **Returns (parsed)**: `ActWebApiModelsMetaDataTypeCodesHistoryType`
- **Returns (raw)**: `ApiResult[ActWebApiModelsMetaDataTypeCodesHistoryType, DocumentTypesGetHistoryTypesByDocumentType82E4F41AErrorBody]`
- **Error**: `DocumentTypesGetHistoryTypesByDocumentType82E4F41AErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataTypeCodesHistoryType` | `act/models/act_web_api_models_meta_data_type_codes_history_type.py` |
| `DocumentTypesGetHistoryTypesByDocumentType82E4F41AErrorBody` | `act/errors/document_types_get_history_types_by_document_type82_e4_f41_a_error.py` |

### client.document_types.document_types_get_history_types_by_document_types_9824_c3_ca

- **Route**: `GET /api/documents/history-types`
- **Signature**: `def document_types_get_history_types_by_document_types_9824_c3_ca(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsMetaDataTypeCodesHistoryType]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsMetaDataTypeCodesHistoryType], DocumentTypesGetHistoryTypesByDocumentTypes9824C3CaErrorBody]`
- **Error**: `DocumentTypesGetHistoryTypesByDocumentTypes9824C3CaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataTypeCodesHistoryType` | `act/models/act_web_api_models_meta_data_type_codes_history_type.py` |
| `DocumentTypesGetHistoryTypesByDocumentTypes9824C3CaErrorBody` | `act/errors/document_types_get_history_types_by_document_types9824_c3_ca_error.py` |

### client.document_types.document_types_get_library_document_history_type_by_name_59_c45724

- **Route**: `GET /api/documents/historytypes/{name}`
- **Signature**: `def document_types_get_library_document_history_type_by_name_59_c45724(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path
- **Returns (parsed)**: `list[ActWebApiModelsMetaDataTypeCodesActivityType]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsMetaDataTypeCodesActivityType], DocumentTypesGetLibraryDocumentHistoryTypeByName59C45724ErrorBody]`
- **Error**: `DocumentTypesGetLibraryDocumentHistoryTypeByName59C45724ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataTypeCodesActivityType` | `act/models/act_web_api_models_meta_data_type_codes_activity_type.py` |
| `DocumentTypesGetLibraryDocumentHistoryTypeByName59C45724ErrorBody` | `act/errors/document_types_get_library_document_history_type_by_name59_c45724_error.py` |

### client.document_types.document_types_get_library_document_history_types_51035_bb4

- **Route**: `GET /api/documents/historytypes`
- **Signature**: `def document_types_get_library_document_history_types_51035_bb4(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsMetaDataTypeCodesHistoryType]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsMetaDataTypeCodesHistoryType], DocumentTypesGetLibraryDocumentHistoryTypes51035Bb4ErrorBody]`
- **Error**: `DocumentTypesGetLibraryDocumentHistoryTypes51035Bb4ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataTypeCodesHistoryType` | `act/models/act_web_api_models_meta_data_type_codes_history_type.py` |
| `DocumentTypesGetLibraryDocumentHistoryTypes51035Bb4ErrorBody` | `act/errors/document_types_get_library_document_history_types51035_bb4_error.py` |

