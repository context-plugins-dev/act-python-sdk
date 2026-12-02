<!-- Generated file — do not edit; regenerated with the SDK. -->

# HistoryTypes — operations

Accessor: `client.history_types` · Source: `act/apis/history_types.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.history_types.history_types_get_deprecated_history_type_by_name_3232927_f

- **Route**: `GET /api/historytypes/{name}`
- **Signature**: `def history_types_get_deprecated_history_type_by_name_3232927_f(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path
- **Returns (parsed)**: `list[ActWebApiModelsMetaDataTypeCodesActivityType]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsMetaDataTypeCodesActivityType], HistoryTypesGetDeprecatedHistoryTypeByName3232927FErrorBody]`
- **Error**: `HistoryTypesGetDeprecatedHistoryTypeByName3232927FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataTypeCodesActivityType` | `act/models/act_web_api_models_meta_data_type_codes_activity_type.py` |
| `HistoryTypesGetDeprecatedHistoryTypeByName3232927FErrorBody` | `act/errors/history_types_get_deprecated_history_type_by_name3232927_f_error.py` |

### client.history_types.history_types_get_deprecated_history_types_76_f493_ab

- **Route**: `GET /api/historytypes`
- **Signature**: `def history_types_get_deprecated_history_types_76_f493_ab(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsMetaDataTypeCodesHistoryType]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsMetaDataTypeCodesHistoryType], HistoryTypesGetDeprecatedHistoryTypes76F493AbErrorBody]`
- **Error**: `HistoryTypesGetDeprecatedHistoryTypes76F493AbErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataTypeCodesHistoryType` | `act/models/act_web_api_models_meta_data_type_codes_history_type.py` |
| `HistoryTypesGetDeprecatedHistoryTypes76F493AbErrorBody` | `act/errors/history_types_get_deprecated_history_types76_f493_ab_error.py` |

### client.history_types.history_types_get_history_type_by_id_4_e0_af16_e

- **Route**: `GET /api/history-types/{id}`
- **Signature**: `def history_types_get_history_type_by_id_4_e0_af16_e(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsMetaDataTypeCodesHistoryType`
- **Returns (raw)**: `ApiResult[ActWebApiModelsMetaDataTypeCodesHistoryType, HistoryTypesGetHistoryTypeById4E0Af16EErrorBody]`
- **Error**: `HistoryTypesGetHistoryTypeById4E0Af16EErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataTypeCodesHistoryType` | `act/models/act_web_api_models_meta_data_type_codes_history_type.py` |
| `HistoryTypesGetHistoryTypeById4E0Af16EErrorBody` | `act/errors/history_types_get_history_type_by_id4_e0_af16_e_error.py` |

### client.history_types.history_types_get_history_types_by_task_type_id_c004_badf

- **Route**: `GET /api/task-types/{id}/history-types`
- **Signature**: `def history_types_get_history_types_by_task_type_id_c004_badf(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `list[ActWebApiModelsMetaDataTypeCodesHistoryType]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsMetaDataTypeCodesHistoryType], HistoryTypesGetHistoryTypesByTaskTypeIdC004BadfErrorBody]`
- **Error**: `HistoryTypesGetHistoryTypesByTaskTypeIdC004BadfErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataTypeCodesHistoryType` | `act/models/act_web_api_models_meta_data_type_codes_history_type.py` |
| `HistoryTypesGetHistoryTypesByTaskTypeIdC004BadfErrorBody` | `act/errors/history_types_get_history_types_by_task_type_id_c004_badf_error.py` |

### client.history_types.history_types_get_history_types_2691_b741

- **Route**: `GET /api/history-types`
- **Signature**: `def history_types_get_history_types_2691_b741(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsMetaDataTypeCodesHistoryType]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsMetaDataTypeCodesHistoryType], HistoryTypesGetHistoryTypes2691B741ErrorBody]`
- **Error**: `HistoryTypesGetHistoryTypes2691B741ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataTypeCodesHistoryType` | `act/models/act_web_api_models_meta_data_type_codes_history_type.py` |
| `HistoryTypesGetHistoryTypes2691B741ErrorBody` | `act/errors/history_types_get_history_types2691_b741_error.py` |

