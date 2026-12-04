<!-- Generated file — do not edit; regenerated with the SDK. -->

# TaskTypes — operations

Accessor: `client.task_types` · Source: `act/apis/task_types.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.task_types.task_types_delete_aa10_e002

- **Route**: `DELETE /api/task-types/{id}`
- **Signature**: `def task_types_delete_aa10_e002(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TaskTypesDeleteAa10E002ErrorBody]`
- **Error**: `TaskTypesDeleteAa10E002ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TaskTypesDeleteAa10E002ErrorBody` | `act/errors/task_types_delete_aa10_e002_error.py` |

### client.task_types.task_types_get_by_id_82_b0_e217

- **Route**: `GET /api/task-types/{id}`
- **Signature**: `def task_types_get_by_id_82_b0_e217(id_: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsTaskTypesTaskType`
- **Returns (raw)**: `ApiResult[ActWebApiModelsTaskTypesTaskType, TaskTypesGetById82B0E217ErrorBody]`
- **Error**: `TaskTypesGetById82B0E217ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsTaskTypesTaskType` | `act/models/act_web_api_models_task_types_task_type.py` |
| `TaskTypesGetById82B0E217ErrorBody` | `act/errors/task_types_get_by_id82_b0_e217_error.py` |

### client.task_types.task_types_get_regarding_dropdown_list_9668_d3_e9

- **Route**: `GET /api/task-types/{taskTypeId}/regarding-dropdown`
- **Signature**: `def task_types_get_regarding_dropdown_list_9668_d3_e9(task_type_id: int, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_type_id`
- **Params**: `task_type_id` — path `taskTypeId`
- **Returns (parsed)**: `list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem], TaskTypesGetRegardingDropdownList9668D3E9ErrorBody]`
- **Error**: `TaskTypesGetRegardingDropdownList9668D3E9ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataPicklistsDropDownPickListItem` | `act/models/act_web_api_models_meta_data_picklists_drop_down_pick_list_item.py` |
| `TaskTypesGetRegardingDropdownList9668D3E9ErrorBody` | `act/errors/task_types_get_regarding_dropdown_list9668_d3_e9_error.py` |

### client.task_types.task_types_get_ca70_dd31

- **Route**: `GET /api/task-types`
- **Signature**: `def task_types_get_ca70_dd31(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsTaskTypesTaskType]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsTaskTypesTaskType], TaskTypesGetCa70Dd31ErrorBody]`
- **Error**: `TaskTypesGetCa70Dd31ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsTaskTypesTaskType` | `act/models/act_web_api_models_task_types_task_type.py` |
| `TaskTypesGetCa70Dd31ErrorBody` | `act/errors/task_types_get_ca70_dd31_error.py` |

### client.task_types.task_types_patch_update_batch_of_activity_tasks_de61_ffcd

- **Route**: `PATCH /api/task-types/batch`
- **Signature**: `def task_types_patch_update_batch_of_activity_tasks_de61_ffcd(body: list[ActWebApiModelsTaskTypesTaskType | ActWebApiModelsTaskTypesTaskTypeDict], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `list[ActWebApiModelsTaskTypesTaskType]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsTaskTypesTaskType], TaskTypesPatchUpdateBatchOfActivityTasksDe61FfcdErrorBody]`
- **Error**: `TaskTypesPatchUpdateBatchOfActivityTasksDe61FfcdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsTaskTypesTaskType` | `act/models/act_web_api_models_task_types_task_type.py` |
| `ActWebApiModelsTaskTypesTaskTypeDict` | `act/models/act_web_api_models_task_types_task_type.py` |
| `TaskTypesPatchUpdateBatchOfActivityTasksDe61FfcdErrorBody` | `act/errors/task_types_patch_update_batch_of_activity_tasks_de61_ffcd_error.py` |

### client.task_types.task_types_patch_c3_e0417_b

- **Route**: `PATCH /api/task-types/{id}`
- **Signature**: `def task_types_patch_c3_e0417_b(id_template: int, *, id_: int | None = None, name: str | None = None, description: str | None = None, is_active: bool | None = None, is_custom: bool | None = None, is_deletable: bool | None = None, task_type_guid: str | None = None, history_types: list[ActWebApiModelsTaskTypesTaskTypesHistoryType | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict] | None = None, default_preferences: ActWebApiModelsPreferencesTaskDefaultPreferences | ActWebApiModelsPreferencesTaskDefaultPreferencesDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`
- **Params**: `id_template` — path `id` · `id_` — form field `id` · `name` — form field · `description` — form field · `is_active` — form field `isActive` · `is_custom` — form field `isCustom` · `is_deletable` — form field `isDeletable` · `task_type_guid` — form field `taskTypeGuid` · `history_types` — form field `historyTypes` · `default_preferences` — form field `defaultPreferences`
- **Returns (parsed)**: `ActWebApiModelsTaskTypesTaskType`
- **Returns (raw)**: `ApiResult[ActWebApiModelsTaskTypesTaskType, TaskTypesPatchC3E0417BErrorBody]`
- **Error**: `TaskTypesPatchC3E0417BErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsTaskTypesTaskTypesHistoryType` | `act/models/act_web_api_models_task_types_task_types_history_type.py` |
| `ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict` | `act/models/act_web_api_models_task_types_task_types_history_type.py` |
| `ActWebApiModelsPreferencesTaskDefaultPreferences` | `act/models/act_web_api_models_preferences_task_default_preferences.py` |
| `ActWebApiModelsPreferencesTaskDefaultPreferencesDict` | `act/models/act_web_api_models_preferences_task_default_preferences.py` |
| `ActWebApiModelsTaskTypesTaskType` | `act/models/act_web_api_models_task_types_task_type.py` |
| `TaskTypesPatchC3E0417BErrorBody` | `act/errors/task_types_patch_c3_e0417_b_error.py` |

### client.task_types.task_types_post_49_d8_fca6

- **Route**: `POST /api/task-types`
- **Signature**: `def task_types_post_49_d8_fca6(*, id_: int | None = None, name: str | None = None, description: str | None = None, is_active: bool | None = None, is_custom: bool | None = None, is_deletable: bool | None = None, task_type_guid: str | None = None, history_types: list[ActWebApiModelsTaskTypesTaskTypesHistoryType | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict] | None = None, default_preferences: ActWebApiModelsPreferencesTaskDefaultPreferences | ActWebApiModelsPreferencesTaskDefaultPreferencesDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `id_` — form field `id` · `name` — form field · `description` — form field · `is_active` — form field `isActive` · `is_custom` — form field `isCustom` · `is_deletable` — form field `isDeletable` · `task_type_guid` — form field `taskTypeGuid` · `history_types` — form field `historyTypes` · `default_preferences` — form field `defaultPreferences`
- **Returns (parsed)**: `ActWebApiModelsTaskTypesTaskType`
- **Returns (raw)**: `ApiResult[ActWebApiModelsTaskTypesTaskType, TaskTypesPost49D8Fca6ErrorBody]`
- **Error**: `TaskTypesPost49D8Fca6ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsTaskTypesTaskTypesHistoryType` | `act/models/act_web_api_models_task_types_task_types_history_type.py` |
| `ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict` | `act/models/act_web_api_models_task_types_task_types_history_type.py` |
| `ActWebApiModelsPreferencesTaskDefaultPreferences` | `act/models/act_web_api_models_preferences_task_default_preferences.py` |
| `ActWebApiModelsPreferencesTaskDefaultPreferencesDict` | `act/models/act_web_api_models_preferences_task_default_preferences.py` |
| `ActWebApiModelsTaskTypesTaskType` | `act/models/act_web_api_models_task_types_task_type.py` |
| `TaskTypesPost49D8Fca6ErrorBody` | `act/errors/task_types_post49_d8_fca6_error.py` |

### client.task_types.task_types_put_85_cd258_c

- **Route**: `PUT /api/task-types/{id}`
- **Signature**: `def task_types_put_85_cd258_c(id_template: int, *, id_: int | None = None, name: str | None = None, description: str | None = None, is_active: bool | None = None, is_custom: bool | None = None, is_deletable: bool | None = None, task_type_guid: str | None = None, history_types: list[ActWebApiModelsTaskTypesTaskTypesHistoryType | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict] | None = None, default_preferences: ActWebApiModelsPreferencesTaskDefaultPreferences | ActWebApiModelsPreferencesTaskDefaultPreferencesDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`
- **Params**: `id_template` — path `id` · `id_` — form field `id` · `name` — form field · `description` — form field · `is_active` — form field `isActive` · `is_custom` — form field `isCustom` · `is_deletable` — form field `isDeletable` · `task_type_guid` — form field `taskTypeGuid` · `history_types` — form field `historyTypes` · `default_preferences` — form field `defaultPreferences`
- **Returns (parsed)**: `ActWebApiModelsTaskTypesTaskType`
- **Returns (raw)**: `ApiResult[ActWebApiModelsTaskTypesTaskType, TaskTypesPut85Cd258CErrorBody]`
- **Error**: `TaskTypesPut85Cd258CErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsTaskTypesTaskTypesHistoryType` | `act/models/act_web_api_models_task_types_task_types_history_type.py` |
| `ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict` | `act/models/act_web_api_models_task_types_task_types_history_type.py` |
| `ActWebApiModelsPreferencesTaskDefaultPreferences` | `act/models/act_web_api_models_preferences_task_default_preferences.py` |
| `ActWebApiModelsPreferencesTaskDefaultPreferencesDict` | `act/models/act_web_api_models_preferences_task_default_preferences.py` |
| `ActWebApiModelsTaskTypesTaskType` | `act/models/act_web_api_models_task_types_task_type.py` |
| `TaskTypesPut85Cd258CErrorBody` | `act/errors/task_types_put85_cd258_c_error.py` |

