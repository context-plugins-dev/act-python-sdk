<!-- Generated file — do not edit; regenerated with the SDK. -->

# MetadataInfo — operations

Accessor: `client.metadata_info` · Source: `act/apis/metadata_info.py` · 22 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.metadata_info.metadata_info_delete_drop_down_list_796_d9_b2_d

- **Route**: `DELETE /api/metadata/drop-down/lists/{id}`
- **Signature**: `def metadata_info_delete_drop_down_list_796_d9_b2_d(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], MetadataInfoDeleteDropDownList796D9B2DErrorBody]`
- **Error**: `MetadataInfoDeleteDropDownList796D9B2DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `MetadataInfoDeleteDropDownList796D9B2DErrorBody` | `act/errors/metadata_info_delete_drop_down_list796_d9_b2_d_error.py` |

### client.metadata_info.metadata_info_delete_field_96_acdbd0

- **Route**: `DELETE /api/metadata/{recordType}/fields/{id}`
- **Signature**: `def metadata_info_delete_field_96_acdbd0(record_type: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type`, `id_`
- **Params**: `record_type` — path `recordType` · `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], MetadataInfoDeleteField96Acdbd0ErrorBody]`
- **Error**: `MetadataInfoDeleteField96Acdbd0ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `MetadataInfoDeleteField96Acdbd0ErrorBody` | `act/errors/metadata_info_delete_field96_acdbd0_error.py` |

### client.metadata_info.metadata_info_delete_table_98_a5268_e

- **Route**: `DELETE /api/metadata/entities/{recordType}`
- **Signature**: `def metadata_info_delete_table_98_a5268_e(record_type: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type`
- **Params**: `record_type` — path `recordType`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], MetadataInfoDeleteTable98A5268EErrorBody]`
- **Error**: `MetadataInfoDeleteTable98A5268EErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `MetadataInfoDeleteTable98A5268EErrorBody` | `act/errors/metadata_info_delete_table98_a5268_e_error.py` |

### client.metadata_info.metadata_info_get_allowed_data_types_c0_bd5_f64

- **Route**: `GET /api/metadata/datatypes`
- **Signature**: `def metadata_info_get_allowed_data_types_c0_bd5_f64(*, record_type: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `record_type` — query `recordType`
- **Returns (parsed)**: `list[ActWebApiModelsMetaDataTypeCodesEnumTypes]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsMetaDataTypeCodesEnumTypes], MetadataInfoGetAllowedDataTypesC0Bd5F64ErrorBody]`
- **Error**: `MetadataInfoGetAllowedDataTypesC0Bd5F64ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataTypeCodesEnumTypes` | `act/models/act_web_api_models_meta_data_type_codes_enum_types.py` |
| `MetadataInfoGetAllowedDataTypesC0Bd5F64ErrorBody` | `act/errors/metadata_info_get_allowed_data_types_c0_bd5_f64_error.py` |

### client.metadata_info.metadata_info_get_cache_refresh_2_b36_a257

- **Route**: `GET /api/cache-refresh`
- **Signature**: `def metadata_info_get_cache_refresh_2_b36_a257(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, MetadataInfoGetCacheRefresh2B36A257ErrorBody]`
- **Error**: `MetadataInfoGetCacheRefresh2B36A257ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `MetadataInfoGetCacheRefresh2B36A257ErrorBody` | `act/errors/metadata_info_get_cache_refresh2_b36_a257_error.py` |

### client.metadata_info.metadata_info_get_drop_down_list_e02_b587_d

- **Route**: `GET /api/metadata/drop-down/lists/{id}`
- **Signature**: `def metadata_info_get_drop_down_list_e02_b587_d(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsMetaDataPicklistsDropDownList`
- **Returns (raw)**: `ApiResult[ActWebApiModelsMetaDataPicklistsDropDownList, MetadataInfoGetDropDownListE02B587DErrorBody]`
- **Error**: `MetadataInfoGetDropDownListE02B587DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataPicklistsDropDownList` | `act/models/act_web_api_models_meta_data_picklists_drop_down_list.py` |
| `MetadataInfoGetDropDownListE02B587DErrorBody` | `act/errors/metadata_info_get_drop_down_list_e02_b587_d_error.py` |

### client.metadata_info.metadata_info_get_drop_down_lists_1_c3_e17_d1

- **Route**: `GET /api/metadata/drop-down/lists`
- **Signature**: `def metadata_info_get_drop_down_lists_1_c3_e17_d1(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsMetaDataPicklistsDropDownList]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsMetaDataPicklistsDropDownList], MetadataInfoGetDropDownLists1C3E17D1ErrorBody]`
- **Error**: `MetadataInfoGetDropDownLists1C3E17D1ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataPicklistsDropDownList` | `act/models/act_web_api_models_meta_data_picklists_drop_down_list.py` |
| `MetadataInfoGetDropDownLists1C3E17D1ErrorBody` | `act/errors/metadata_info_get_drop_down_lists1_c3_e17_d1_error.py` |

### client.metadata_info.metadata_info_get_drop_down_pick_list_item_c1_e8_e2_a4

- **Route**: `GET /api/metadata/drop-down/lists/{list}/items/{item}`
- **Signature**: `def metadata_info_get_drop_down_pick_list_item_c1_e8_e2_a4(list_: str, item: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `list_`, `item`
- **Params**: `list_` — path `list` · `item` — path
- **Returns (parsed)**: `ActWebApiModelsMetaDataPicklistsDropDownPickListItem`
- **Returns (raw)**: `ApiResult[ActWebApiModelsMetaDataPicklistsDropDownPickListItem, MetadataInfoGetDropDownPickListItemC1E8E2A4ErrorBody]`
- **Error**: `MetadataInfoGetDropDownPickListItemC1E8E2A4ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataPicklistsDropDownPickListItem` | `act/models/act_web_api_models_meta_data_picklists_drop_down_pick_list_item.py` |
| `MetadataInfoGetDropDownPickListItemC1E8E2A4ErrorBody` | `act/errors/metadata_info_get_drop_down_pick_list_item_c1_e8_e2_a4_error.py` |

### client.metadata_info.metadata_info_get_drop_down_pick_list_items_452_a074_f

- **Route**: `GET /api/metadata/drop-down/lists/{list}/items`
- **Signature**: `def metadata_info_get_drop_down_pick_list_items_452_a074_f(list_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `list_`
- **Params**: `list_` — path `list`
- **Returns (parsed)**: `list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem], MetadataInfoGetDropDownPickListItems452A074FErrorBody]`
- **Error**: `MetadataInfoGetDropDownPickListItems452A074FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataPicklistsDropDownPickListItem` | `act/models/act_web_api_models_meta_data_picklists_drop_down_pick_list_item.py` |
| `MetadataInfoGetDropDownPickListItems452A074FErrorBody` | `act/errors/metadata_info_get_drop_down_pick_list_items452_a074_f_error.py` |

### client.metadata_info.metadata_info_get_entities_76_edef77

- **Route**: `GET /api/metadata/entities`
- **Signature**: `def metadata_info_get_entities_76_edef77(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsMetaDataSchemaColumn]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsMetaDataSchemaColumn], MetadataInfoGetEntities76Edef77ErrorBody]`
- **Error**: `MetadataInfoGetEntities76Edef77ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataSchemaColumn` | `act/models/act_web_api_models_meta_data_schema_column.py` |
| `MetadataInfoGetEntities76Edef77ErrorBody` | `act/errors/metadata_info_get_entities76_edef77_error.py` |

### client.metadata_info.metadata_info_get_field_43_a47_ef1

- **Route**: `GET /api/metadata/{recordType}/fields/{id}`
- **Signature**: `def metadata_info_get_field_43_a47_ef1(record_type: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type`, `id_`
- **Params**: `record_type` — path `recordType` · `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsMetaDataSchemaColumn`
- **Returns (raw)**: `ApiResult[ActWebApiModelsMetaDataSchemaColumn, MetadataInfoGetField43A47Ef1ErrorBody]`
- **Error**: `MetadataInfoGetField43A47Ef1ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataSchemaColumn` | `act/models/act_web_api_models_meta_data_schema_column.py` |
| `MetadataInfoGetField43A47Ef1ErrorBody` | `act/errors/metadata_info_get_field43_a47_ef1_error.py` |

### client.metadata_info.metadata_info_get_field_76332063

- **Route**: `GET /api/metadata/fields`
- **Signature**: `def metadata_info_get_field_76332063(*, show_all: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `show_all` — query `showAll`
- **Returns (parsed)**: `ActWebApiModelsMetaDataSchemaColumn`
- **Returns (raw)**: `ApiResult[ActWebApiModelsMetaDataSchemaColumn, MetadataInfoGetField76332063ErrorBody]`
- **Error**: `MetadataInfoGetField76332063ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataSchemaColumn` | `act/models/act_web_api_models_meta_data_schema_column.py` |
| `MetadataInfoGetField76332063ErrorBody` | `act/errors/metadata_info_get_field76332063_error.py` |

### client.metadata_info.metadata_info_get_field_92_e2951_a

- **Route**: `GET /api/metadata/fields/{id}`
- **Signature**: `def metadata_info_get_field_92_e2951_a(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsMetaDataSchemaColumn`
- **Returns (raw)**: `ApiResult[ActWebApiModelsMetaDataSchemaColumn, MetadataInfoGetField92E2951AErrorBody]`
- **Error**: `MetadataInfoGetField92E2951AErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataSchemaColumn` | `act/models/act_web_api_models_meta_data_schema_column.py` |
| `MetadataInfoGetField92E2951AErrorBody` | `act/errors/metadata_info_get_field92_e2951_a_error.py` |

### client.metadata_info.metadata_info_get_fields_387_ca408

- **Route**: `GET /api/metadata/{recordType}/fields`
- **Signature**: `def metadata_info_get_fields_387_ca408(record_type: str, *, show_all: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type`
- **Params**: `record_type` — path `recordType` · `show_all` — query `showAll`
- **Returns (parsed)**: `list[ActWebApiModelsMetaDataSchemaColumn]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsMetaDataSchemaColumn], MetadataInfoGetFields387Ca408ErrorBody]`
- **Error**: `MetadataInfoGetFields387Ca408ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataSchemaColumn` | `act/models/act_web_api_models_meta_data_schema_column.py` |
| `MetadataInfoGetFields387Ca408ErrorBody` | `act/errors/metadata_info_get_fields387_ca408_error.py` |

### client.metadata_info.metadata_info_get_picklist_0_eaac225

- **Route**: `GET /api/metadata/{recordType}/picklists/{id}`
- **Signature**: `def metadata_info_get_picklist_0_eaac225(id_: str, record_type: str, *, show_all: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `record_type`
- **Params**: `id_` — path `id` · `record_type` — path `recordType` · `show_all` — query `showAll`
- **Returns (parsed)**: `ActWebApiModelsMetaDataPicklistsPickList`
- **Returns (raw)**: `ApiResult[ActWebApiModelsMetaDataPicklistsPickList, MetadataInfoGetPicklist0Eaac225ErrorBody]`
- **Error**: `MetadataInfoGetPicklist0Eaac225ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataPicklistsPickList` | `act/models/act_web_api_models_meta_data_picklists_pick_list.py` |
| `MetadataInfoGetPicklist0Eaac225ErrorBody` | `act/errors/metadata_info_get_picklist0_eaac225_error.py` |

### client.metadata_info.metadata_info_get_picklists_8295_bdc6

- **Route**: `GET /api/metadata/{recordType}/picklists`
- **Signature**: `def metadata_info_get_picklists_8295_bdc6(record_type: str, *, show_all: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type`
- **Params**: `record_type` — path `recordType` · `show_all` — query `showAll`
- **Returns (parsed)**: `list[ActWebApiModelsMetaDataPicklistsPickList]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsMetaDataPicklistsPickList], MetadataInfoGetPicklists8295Bdc6ErrorBody]`
- **Error**: `MetadataInfoGetPicklists8295Bdc6ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataPicklistsPickList` | `act/models/act_web_api_models_meta_data_picklists_pick_list.py` |
| `MetadataInfoGetPicklists8295Bdc6ErrorBody` | `act/errors/metadata_info_get_picklists8295_bdc6_error.py` |

### client.metadata_info.metadata_info_post_cache_refresh_d813_a0_e2

- **Route**: `POST /api/cache-refresh`
- **Signature**: `def metadata_info_post_cache_refresh_d813_a0_e2(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, MetadataInfoPostCacheRefreshD813A0E2ErrorBody]`
- **Error**: `MetadataInfoPostCacheRefreshD813A0E2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `MetadataInfoPostCacheRefreshD813A0E2ErrorBody` | `act/errors/metadata_info_post_cache_refresh_d813_a0_e2_error.py` |

### client.metadata_info.metadata_info_post_drop_down_list_15_b36751

- **Route**: `POST /api/metadata/drop-down/lists`
- **Signature**: `def metadata_info_post_drop_down_list_15_b36751(name: str, type_: TypeActWebApiMetadataInfoApiOrStr, *, description: str | None = None, is_editable: bool | None = None, is_auto_insert: bool | None = None, items: list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem | ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`, `type_`
- **Params**: `name` — form field · `type_` — form field `type` · `description` — form field · `is_editable` — form field `isEditable` · `is_auto_insert` — form field `isAutoInsert` · `items` — form field
- **Returns (parsed)**: `ActWebApiModelsMetaDataPicklistsDropDownList`
- **Returns (raw)**: `ApiResult[ActWebApiModelsMetaDataPicklistsDropDownList, MetadataInfoPostDropDownList15B36751ErrorBody]`
- **Error**: `MetadataInfoPostDropDownList15B36751ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TypeActWebApiMetadataInfoApiOrStr` | `act/models/enums/type_act_web_api_metadata_info_api.py` |
| `ActWebApiModelsMetaDataPicklistsDropDownPickListItem` | `act/models/act_web_api_models_meta_data_picklists_drop_down_pick_list_item.py` |
| `ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict` | `act/models/act_web_api_models_meta_data_picklists_drop_down_pick_list_item.py` |
| `ActWebApiModelsMetaDataPicklistsDropDownList` | `act/models/act_web_api_models_meta_data_picklists_drop_down_list.py` |
| `MetadataInfoPostDropDownList15B36751ErrorBody` | `act/errors/metadata_info_post_drop_down_list15_b36751_error.py` |

### client.metadata_info.metadata_info_post_field_ad1_fa9_c5

- **Route**: `POST /api/metadata/{recordType}/fields`
- **Signature**: `def metadata_info_post_field_ad1_fa9_c5(record_type: str, name: str, type_: TypeYesNoOrStr, *, length: int | None = None, precision: int | None = None, scale: int | None = None, default_value: str | None = None, field_format: str | None = None, is_primary: bool | None = None, is_allow_blank: bool | None = None, is_tracked: bool | None = None, change_event: str | None = None, enter_event: str | None = None, leave_event: str | None = None, picklist: ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdf | ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdfDict | None = None, calculated: ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkw | ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkwDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type`, `name`, `type_`
- **Params**: `record_type` — path `recordType` · `name` — form field · `type_` — form field `type` · `length` — form field · `precision` — form field · `scale` — form field · `default_value` — form field `defaultValue` · `field_format` — form field `fieldFormat` · `is_primary` — form field `isPrimary` · `is_allow_blank` — form field `isAllowBlank` · `is_tracked` — form field `isTracked` · `change_event` — form field `changeEvent` · `enter_event` — form field `enterEvent` · `leave_event` — form field `leaveEvent` · `picklist` — form field · `calculated` — form field
- **Returns (parsed)**: `ActWebApiModelsMetaDataSchemaNewColumn`
- **Returns (raw)**: `ApiResult[ActWebApiModelsMetaDataSchemaNewColumn, MetadataInfoPostFieldAd1Fa9C5ErrorBody]`
- **Error**: `MetadataInfoPostFieldAd1Fa9C5ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TypeYesNoOrStr` | `act/models/enums/type_yes_no.py` |
| `ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdf` | `act/models/act_web_api_models_meta_data_schema_assign_picklist_variant_atrbdf.py` |
| `ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdfDict` | `act/models/act_web_api_models_meta_data_schema_assign_picklist_variant_atrbdf.py` |
| `ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkw` | `act/models/act_web_api_models_meta_data_schema_field_behavior_variant_qglvkw.py` |
| `ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkwDict` | `act/models/act_web_api_models_meta_data_schema_field_behavior_variant_qglvkw.py` |
| `ActWebApiModelsMetaDataSchemaNewColumn` | `act/models/act_web_api_models_meta_data_schema_new_column.py` |
| `MetadataInfoPostFieldAd1Fa9C5ErrorBody` | `act/errors/metadata_info_post_field_ad1_fa9_c5_error.py` |

### client.metadata_info.metadata_info_post_table_6_abdbd3_a

- **Route**: `POST /api/metadata/entities`
- **Signature**: `def metadata_info_post_table_6_abdbd3_a(name: str, display_name: str, *, description: str | None = None, is_define_field: bool | None = None, parent_entities: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`, `display_name`
- **Params**: `name` — form field · `display_name` — form field `displayName` · `description` — form field · `is_define_field` — form field `isDefineField` · `parent_entities` — form field `parentEntities`
- **Returns (parsed)**: `ActWebApiModelsMetaDataSchemaEntity`
- **Returns (raw)**: `ApiResult[ActWebApiModelsMetaDataSchemaEntity, MetadataInfoPostTable6Abdbd3AErrorBody]`
- **Error**: `MetadataInfoPostTable6Abdbd3AErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataSchemaEntity` | `act/models/act_web_api_models_meta_data_schema_entity.py` |
| `MetadataInfoPostTable6Abdbd3AErrorBody` | `act/errors/metadata_info_post_table6_abdbd3_a_error.py` |

### client.metadata_info.metadata_info_put_drop_down_list_235230_b0

- **Route**: `PUT /api/metadata/drop-down/lists/{id}`
- **Signature**: `def metadata_info_put_drop_down_list_235230_b0(id_template: str, *, id_: str | None = None, name: str | None = None, type_: str | None = None, is_editable: bool | None = None, is_auto_insert: bool | None = None, description: str | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, items: list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem | ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`
- **Params**: `id_template` — path `id` · `id_` — form field `id` · `name` — form field · `type_` — form field `type` · `is_editable` — form field `isEditable` · `is_auto_insert` — form field `isAutoInsert` · `description` — form field · `created` — form field · `edited` — form field · `items` — form field
- **Returns (parsed)**: `ActWebApiModelsMetaDataPicklistsDropDownList`
- **Returns (raw)**: `ApiResult[ActWebApiModelsMetaDataPicklistsDropDownList, MetadataInfoPutDropDownList235230B0ErrorBody]`
- **Error**: `MetadataInfoPutDropDownList235230B0ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataPicklistsDropDownPickListItem` | `act/models/act_web_api_models_meta_data_picklists_drop_down_pick_list_item.py` |
| `ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict` | `act/models/act_web_api_models_meta_data_picklists_drop_down_pick_list_item.py` |
| `ActWebApiModelsMetaDataPicklistsDropDownList` | `act/models/act_web_api_models_meta_data_picklists_drop_down_list.py` |
| `MetadataInfoPutDropDownList235230B0ErrorBody` | `act/errors/metadata_info_put_drop_down_list235230_b0_error.py` |

### client.metadata_info.metadata_info_put_field_e8_fc57_ab

- **Route**: `PUT /api/metadata/{recordType}/fields/{id}`
- **Signature**: `def metadata_info_put_field_e8_fc57_ab(id_template: str, record_type_template: str, *, id_: str | None = None, name: str | None = None, column_name: str | None = None, record_type: str | None = None, alias_name: str | None = None, column_type: str | None = None, display_name: str | None = None, table_name: str | None = None, type_: str | None = None, data_type: str | None = None, virtual_id: str | None = None, virtual_type: str | None = None, virtual_object: str | None = None, virtual_field: str | None = None, length: int | None = None, minimum_length: int | None = None, precision: int | None = None, scale: int | None = None, min_value: str | None = None, max_value: str | None = None, default_value: str | None = None, field_format: str | None = None, formula: str | None = None, calc_display: str | None = None, is_allow_blank: bool | None = None, is_custom: bool | None = None, is_defined_field: bool | None = None, is_displayed: bool | None = None, is_nullable: bool | None = None, is_primary: bool | None = None, is_protected: bool | None = None, is_read_only: bool | None = None, is_tracked: bool | None = None, is_virtual: bool | None = None, create_date: RFC3339DateTime | None = None, edit_date: RFC3339DateTime | None = None, change_event: str | None = None, enter_event: str | None = None, leave_event: str | None = None, picklist: ActWebApiModelsMetaDataSchemaPickListInfo | ActWebApiModelsMetaDataSchemaPickListInfoDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`, `record_type_template`
- **Params**: `id_template` — path `id` · `record_type_template` — path `recordType` · `id_` — form field `id` · `name` — form field · `column_name` — form field `columnName` · `record_type` — form field `recordType` · `alias_name` — form field `aliasName` · `column_type` — form field `columnType` · `display_name` — form field `displayName` · `table_name` — form field `tableName` · `type_` — form field `type` · `data_type` — form field `dataType` · `virtual_id` — form field `virtualId` · `virtual_type` — form field `virtualType` · `virtual_object` — form field `virtualObject` · `virtual_field` — form field `virtualField` · `length` — form field · `minimum_length` — form field `minimumLength` · `precision` — form field · `scale` — form field · `min_value` — form field `minValue` · `max_value` — form field `maxValue` · `default_value` — form field `defaultValue` · `field_format` — form field `fieldFormat` · `formula` — form field · `calc_display` — form field `calcDisplay` · `is_allow_blank` — form field `isAllowBlank` · `is_custom` — form field `isCustom` · `is_defined_field` — form field `isDefinedField` · `is_displayed` — form field `isDisplayed` · `is_nullable` — form field `isNullable` · `is_primary` — form field `isPrimary` · `is_protected` — form field `isProtected` · `is_read_only` — form field `isReadOnly` · `is_tracked` — form field `isTracked` · `is_virtual` — form field `isVirtual` · `create_date` — form field `createDate` · `edit_date` — form field `editDate` · `change_event` — form field `changeEvent` · `enter_event` — form field `enterEvent` · `leave_event` — form field `leaveEvent` · `picklist` — form field
- **Returns (parsed)**: `ActWebApiModelsMetaDataSchemaColumn`
- **Returns (raw)**: `ApiResult[ActWebApiModelsMetaDataSchemaColumn, MetadataInfoPutFieldE8Fc57AbErrorBody]`
- **Error**: `MetadataInfoPutFieldE8Fc57AbErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMetaDataSchemaPickListInfo` | `act/models/act_web_api_models_meta_data_schema_pick_list_info.py` |
| `ActWebApiModelsMetaDataSchemaPickListInfoDict` | `act/models/act_web_api_models_meta_data_schema_pick_list_info.py` |
| `ActWebApiModelsMetaDataSchemaColumn` | `act/models/act_web_api_models_meta_data_schema_column.py` |
| `MetadataInfoPutFieldE8Fc57AbErrorBody` | `act/errors/metadata_info_put_field_e8_fc57_ab_error.py` |

