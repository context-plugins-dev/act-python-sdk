<!-- Generated file — do not edit; regenerated with the SDK. -->

# CustomEntities — operations

Accessor: `client.custom_entities` · Source: `act/apis/custom_entities.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.custom_entities.custom_entities_delete_b426_ab4_b

- **Route**: `DELETE /api/custom/entities/{entityName}/{id}`
- **Signature**: `def custom_entities_delete_b426_ab4_b(entity_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `entity_name`, `id_`
- **Params**: `entity_name` — path `entityName` · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CustomEntitiesDeleteB426Ab4BErrorBody]`
- **Error**: `CustomEntitiesDeleteB426Ab4BErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `CustomEntitiesDeleteB426Ab4BErrorBody` | `act/errors/custom_entities_delete_b426_ab4_b_error.py` |

### client.custom_entities.custom_entities_get_534_e3316

- **Route**: `GET /api/custom/entities/{entityName}`
- **Signature**: `def custom_entities_get_534_e3316(entity_name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `entity_name`
- **Params**: `entity_name` — path `entityName`
- **Returns (parsed)**: `list[ActWebApiModelsCustomEntity]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsCustomEntity], CustomEntitiesGet534E3316ErrorBody]`
- **Error**: `CustomEntitiesGet534E3316ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCustomEntity` | `act/models/act_web_api_models_custom_entity.py` |
| `CustomEntitiesGet534E3316ErrorBody` | `act/errors/custom_entities_get534_e3316_error.py` |

### client.custom_entities.custom_entities_get_e50407_cc

- **Route**: `GET /api/custom/entities/{entityName}/{id}`
- **Signature**: `def custom_entities_get_e50407_cc(entity_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `entity_name`, `id_`
- **Params**: `entity_name` — path `entityName` · `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsCustomEntity`
- **Returns (raw)**: `ApiResult[ActWebApiModelsCustomEntity, CustomEntitiesGetE50407CcErrorBody]`
- **Error**: `CustomEntitiesGetE50407CcErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCustomEntity` | `act/models/act_web_api_models_custom_entity.py` |
| `CustomEntitiesGetE50407CcErrorBody` | `act/errors/custom_entities_get_e50407_cc_error.py` |

### client.custom_entities.custom_entities_post_4_be499_f1

- **Route**: `POST /api/custom/entities/{entityName}`
- **Signature**: `def custom_entities_post_4_be499_f1(entity_name: str, body: dict[str, dict[str, Any]], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `entity_name`, `body`
- **Params**: `entity_name` — path `entityName` · `body` — JSON body
- **Returns (parsed)**: `ActWebApiModelsCustomEntity`
- **Returns (raw)**: `ApiResult[ActWebApiModelsCustomEntity, CustomEntitiesPost4Be499F1ErrorBody]`
- **Error**: `CustomEntitiesPost4Be499F1ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCustomEntity` | `act/models/act_web_api_models_custom_entity.py` |
| `CustomEntitiesPost4Be499F1ErrorBody` | `act/errors/custom_entities_post4_be499_f1_error.py` |

### client.custom_entities.custom_entities_put_e2_ee1_d22

- **Route**: `PUT /api/custom/entities/{entityName}/{id}`
- **Signature**: `def custom_entities_put_e2_ee1_d22(entity_name: str, id_: str, body: dict[str, dict[str, Any]], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `entity_name`, `id_`, `body`
- **Params**: `entity_name` — path `entityName` · `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `ActWebApiModelsCustomEntity`
- **Returns (raw)**: `ApiResult[ActWebApiModelsCustomEntity, CustomEntitiesPutE2Ee1D22ErrorBody]`
- **Error**: `CustomEntitiesPutE2Ee1D22ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCustomEntity` | `act/models/act_web_api_models_custom_entity.py` |
| `CustomEntitiesPutE2Ee1D22ErrorBody` | `act/errors/custom_entities_put_e2_ee1_d22_error.py` |

