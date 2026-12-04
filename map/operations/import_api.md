<!-- Generated file — do not edit; regenerated with the SDK. -->

# ImportApi — operations

Accessor: `client.import_api` · Source: `act/apis/import_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.import_api.import_get_import_result_0_bf82_a0_a

- **Route**: `GET /api/s3-import/{id}`
- **Signature**: `def import_get_import_result_0_bf82_a0_a(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsImportImportResult`
- **Returns (raw)**: `ApiResult[ActWebApiModelsImportImportResult, ImportGetImportResult0Bf82A0AErrorBody]`
- **Error**: `ImportGetImportResult0Bf82A0AErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsImportImportResult` | `act/models/act_web_api_models_import_import_result.py` |
| `ImportGetImportResult0Bf82A0AErrorBody` | `act/errors/import_get_import_result0_bf82_a0_a_error.py` |

### client.import_api.import_post_import_mapping_c381049_d

- **Route**: `POST /api/import/mapping/{entityType}`
- **Signature**: `def import_post_import_mapping_c381049_d(entity_type: EntityTypeOrStr, *, headers: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `entity_type`
- **Params**: `entity_type` — path `entityType` · `headers` — form field
- **Returns (parsed)**: `ActWebApiModelsImportMappingData`
- **Returns (raw)**: `ApiResult[ActWebApiModelsImportMappingData, ImportPostImportMappingC381049DErrorBody]`
- **Error**: `ImportPostImportMappingC381049DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `EntityTypeOrStr` | `act/models/enums/entity_type.py` |
| `ActWebApiModelsImportMappingData` | `act/models/act_web_api_models_import_mapping_data.py` |
| `ImportPostImportMappingC381049DErrorBody` | `act/errors/import_post_import_mapping_c381049_d_error.py` |

### client.import_api.import_post_import_ff1_f73_f5

- **Route**: `POST /api/s3-import`
- **Signature**: `def import_post_import_ff1_f73_f5(*, mappings: list[ActWebApiModelsImportResolvedMapping | ActWebApiModelsImportResolvedMappingDict] | None = None, has_headers: bool | None = None, content_type: str | None = None, entity_type: EntityTypeOrStr | None = None, temp_file_path: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `mappings` — form field · `has_headers` — form field `hasHeaders` · `content_type` — form field `contentType` · `entity_type` — form field `entityType` · `temp_file_path` — form field `tempFilePath`
- **Returns (parsed)**: `ActWebApiModelsImportGenerateImport`
- **Returns (raw)**: `ApiResult[ActWebApiModelsImportGenerateImport, ImportPostImportFf1F73F5ErrorBody]`
- **Error**: `ImportPostImportFf1F73F5ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsImportResolvedMapping` | `act/models/act_web_api_models_import_resolved_mapping.py` |
| `ActWebApiModelsImportResolvedMappingDict` | `act/models/act_web_api_models_import_resolved_mapping.py` |
| `EntityTypeOrStr` | `act/models/enums/entity_type.py` |
| `ActWebApiModelsImportGenerateImport` | `act/models/act_web_api_models_import_generate_import.py` |
| `ImportPostImportFf1F73F5ErrorBody` | `act/errors/import_post_import_ff1_f73_f5_error.py` |

### client.import_api.import_post_start_import_39_edcfd5

- **Route**: `POST /api/s3-import/{id}`
- **Signature**: `def import_post_start_import_39_edcfd5(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ImportPostStartImport39Edcfd5ErrorBody]`
- **Error**: `ImportPostStartImport39Edcfd5ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ImportPostStartImport39Edcfd5ErrorBody` | `act/errors/import_post_start_import39_edcfd5_error.py` |

