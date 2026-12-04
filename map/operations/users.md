<!-- Generated file — do not edit; regenerated with the SDK. -->

# Users — operations

Accessor: `client.users` · Source: `act/apis/users.py` · 17 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.users.users_delete_analytic_configuration_view_definitions_bde9_ad07

- **Route**: `DELETE /api/users/analytics/configurations/view-definitions/{id}`
- **Signature**: `def users_delete_analytic_configuration_view_definitions_bde9_ad07(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UsersDeleteAnalyticConfigurationViewDefinitionsBde9Ad07ErrorBody]`
- **Error**: `UsersDeleteAnalyticConfigurationViewDefinitionsBde9Ad07ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `UsersDeleteAnalyticConfigurationViewDefinitionsBde9Ad07ErrorBody` | `act/errors/users_delete_analytic_configuration_view_definitions_bde9_ad07_error.py` |

### client.users.users_delete_and_contact_6643_f4_aa

- **Route**: `DELETE /api/users/{id}/contact-info`
- **Signature**: `def users_delete_and_contact_6643_f4_aa(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UsersDeleteAndContact6643F4AaErrorBody]`
- **Error**: `UsersDeleteAndContact6643F4AaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `UsersDeleteAndContact6643F4AaErrorBody` | `act/errors/users_delete_and_contact6643_f4_aa_error.py` |

### client.users.users_delete_3_c7_f08_ed

- **Route**: `DELETE /api/users/{id}`
- **Signature**: `def users_delete_3_c7_f08_ed(id_: str, *, reassign_to: str | None = None, remove_contact: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `reassign_to` — query `reassignTo` · `remove_contact` — query `removeContact`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UsersDelete3C7F08EdErrorBody]`
- **Error**: `UsersDelete3C7F08EdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `UsersDelete3C7F08EdErrorBody` | `act/errors/users_delete3_c7_f08_ed_error.py` |

### client.users.users_get_accessors_17298_fe5

- **Route**: `GET /api/accessors`
- **Signature**: `def users_get_accessors_17298_fe5(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsUsersAccessor]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsUsersAccessor], UsersGetAccessors17298Fe5ErrorBody]`
- **Error**: `UsersGetAccessors17298Fe5ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersAccessor` | `act/models/act_web_api_models_users_accessor.py` |
| `UsersGetAccessors17298Fe5ErrorBody` | `act/errors/users_get_accessors17298_fe5_error.py` |

### client.users.users_get_analytic_configuration_view_definitions_3800_da22

- **Route**: `GET /api/users/analytics/configurations/view-definitions`
- **Signature**: `def users_get_analytic_configuration_view_definitions_3800_da22(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsConfigurationConfigurationDefinition`
- **Returns (raw)**: `ApiResult[ActWebApiModelsConfigurationConfigurationDefinition, UsersGetAnalyticConfigurationViewDefinitions3800Da22ErrorBody]`
- **Error**: `UsersGetAnalyticConfigurationViewDefinitions3800Da22ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsConfigurationConfigurationDefinition` | `act/models/act_web_api_models_configuration_configuration_definition.py` |
| `UsersGetAnalyticConfigurationViewDefinitions3800Da22ErrorBody` | `act/errors/users_get_analytic_configuration_view_definitions3800_da22_error.py` |

### client.users.users_get_available_permissions_784083_af

- **Route**: `GET /api/users/permissions`
- **Signature**: `def users_get_available_permissions_784083_af(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsUsersPermission`
- **Returns (raw)**: `ApiResult[ActWebApiModelsUsersPermission, UsersGetAvailablePermissions784083AfErrorBody]`
- **Error**: `UsersGetAvailablePermissions784083AfErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersPermission` | `act/models/act_web_api_models_users_permission.py` |
| `UsersGetAvailablePermissions784083AfErrorBody` | `act/errors/users_get_available_permissions784083_af_error.py` |

### client.users.users_get_opportunity_pipeline_view_settings_c69_f11_a7

- **Route**: `GET /api/users/analytics/configurations/opportunity-pipeline`
- **Signature**: `def users_get_opportunity_pipeline_view_settings_c69_f11_a7(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsUsersOpportunityPipelineViewSettings`
- **Returns (raw)**: `ApiResult[ActWebApiModelsUsersOpportunityPipelineViewSettings, UsersGetOpportunityPipelineViewSettingsC69F11A7ErrorBody]`
- **Error**: `UsersGetOpportunityPipelineViewSettingsC69F11A7ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersOpportunityPipelineViewSettings` | `act/models/act_web_api_models_users_opportunity_pipeline_view_settings.py` |
| `UsersGetOpportunityPipelineViewSettingsC69F11A7ErrorBody` | `act/errors/users_get_opportunity_pipeline_view_settings_c69_f11_a7_error.py` |

### client.users.users_get_permissions_b71_a17_b9

- **Route**: `GET /api/permissions/{id}`
- **Signature**: `def users_get_permissions_b71_a17_b9(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsUsersFeature`
- **Returns (raw)**: `ApiResult[ActWebApiModelsUsersFeature, UsersGetPermissionsB71A17B9ErrorBody]`
- **Error**: `UsersGetPermissionsB71A17B9ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersFeature` | `act/models/act_web_api_models_users_feature.py` |
| `UsersGetPermissionsB71A17B9ErrorBody` | `act/errors/users_get_permissions_b71_a17_b9_error.py` |

### client.users.users_get_permissions_bb6_d4_d6_b

- **Route**: `GET /api/users/{userId}/permissions`
- **Signature**: `def users_get_permissions_bb6_d4_d6_b(user_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`
- **Params**: `user_id` — path `userId`
- **Returns (parsed)**: `list[ActWebApiModelsUsersFeature]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsUsersFeature], UsersGetPermissionsBb6D4D6BErrorBody]`
- **Error**: `UsersGetPermissionsBb6D4D6BErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersFeature` | `act/models/act_web_api_models_users_feature.py` |
| `UsersGetPermissionsBb6D4D6BErrorBody` | `act/errors/users_get_permissions_bb6_d4_d6_b_error.py` |

### client.users.users_get_permissions_dd385_b36

- **Route**: `GET /api/permissions`
- **Signature**: `def users_get_permissions_dd385_b36(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsUsersFeature]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsUsersFeature], UsersGetPermissionsDd385B36ErrorBody]`
- **Error**: `UsersGetPermissionsDd385B36ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersFeature` | `act/models/act_web_api_models_users_feature.py` |
| `UsersGetPermissionsDd385B36ErrorBody` | `act/errors/users_get_permissions_dd385_b36_error.py` |

### client.users.users_get_permissions_fae9_ef9_c

- **Route**: `GET /api/users/{userId}/permissions/{id}`
- **Signature**: `def users_get_permissions_fae9_ef9_c(user_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`, `id_`
- **Params**: `user_id` — path `userId` · `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsUsersFeature`
- **Returns (raw)**: `ApiResult[ActWebApiModelsUsersFeature, UsersGetPermissionsFae9Ef9CErrorBody]`
- **Error**: `UsersGetPermissionsFae9Ef9CErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersFeature` | `act/models/act_web_api_models_users_feature.py` |
| `UsersGetPermissionsFae9Ef9CErrorBody` | `act/errors/users_get_permissions_fae9_ef9_c_error.py` |

### client.users.users_get_8564_c547

- **Route**: `GET /api/users/{id}`
- **Signature**: `def users_get_8564_c547(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsUsersUserInfo`
- **Returns (raw)**: `ApiResult[ActWebApiModelsUsersUserInfo, UsersGet8564C547ErrorBody]`
- **Error**: `UsersGet8564C547ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersUserInfo` | `act/models/act_web_api_models_users_user_info.py` |
| `UsersGet8564C547ErrorBody` | `act/errors/users_get8564_c547_error.py` |

### client.users.users_get_bf8_bffda

- **Route**: `GET /api/users`
- **Signature**: `def users_get_bf8_bffda(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsUsersUserInfo]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsUsersUserInfo], UsersGetBf8BffdaErrorBody]`
- **Error**: `UsersGetBf8BffdaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersUserInfo` | `act/models/act_web_api_models_users_user_info.py` |
| `UsersGetBf8BffdaErrorBody` | `act/errors/users_get_bf8_bffda_error.py` |

### client.users.users_post_0_f04839_d

- **Route**: `POST /api/users`
- **Signature**: `def users_post_0_f04839_d(*, username: str | None = None, password: str | None = None, first_name: str | None = None, middle_name: str | None = None, last_name: str | None = None, name_prefix: str | None = None, name_suffix: str | None = None, full_name: str | None = None, salutation: str | None = None, role_name: str | None = None, status: StatusActWebApiUsersApiOrStr | None = None, must_change_password: bool | None = None, can_change_password: bool | None = None, password_expires: bool | None = None, permissions: list[ActWebApiModelsUsersPermission | ActWebApiModelsUsersPermissionDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `username` — form field · `password` — form field · `first_name` — form field `firstName` · `middle_name` — form field `middleName` · `last_name` — form field `lastName` · `name_prefix` — form field `namePrefix` · `name_suffix` — form field `nameSuffix` · `full_name` — form field `fullName` · `salutation` — form field · `role_name` — form field `roleName` · `status` — form field · `must_change_password` — form field `mustChangePassword` · `can_change_password` — form field `canChangePassword` · `password_expires` — form field `passwordExpires` · `permissions` — form field
- **Returns (parsed)**: `ActWebApiModelsUsersUserInfo`
- **Returns (raw)**: `ApiResult[ActWebApiModelsUsersUserInfo, UsersPost0F04839DErrorBody]`
- **Error**: `UsersPost0F04839DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `StatusActWebApiUsersApiOrStr` | `act/models/enums/status_act_web_api_users_api.py` |
| `ActWebApiModelsUsersPermission` | `act/models/act_web_api_models_users_permission.py` |
| `ActWebApiModelsUsersPermissionDict` | `act/models/act_web_api_models_users_permission.py` |
| `ActWebApiModelsUsersUserInfo` | `act/models/act_web_api_models_users_user_info.py` |
| `UsersPost0F04839DErrorBody` | `act/errors/users_post0_f04839_d_error.py` |

### client.users.users_post_3_cf6457_e

- **Route**: `POST /api/contacts/{id}/users`
- **Signature**: `def users_post_3_cf6457_e(id_: str, *, username: str | None = None, password: str | None = None, role_name: str | None = None, status: StatusActWebApiUsersApiOrStr | None = None, must_change_password: bool | None = None, can_change_password: bool | None = None, password_expires: bool | None = None, permissions: list[ActWebApiModelsUsersPermission | ActWebApiModelsUsersPermissionDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `username` — form field · `password` — form field · `role_name` — form field `roleName` · `status` — form field · `must_change_password` — form field `mustChangePassword` · `can_change_password` — form field `canChangePassword` · `password_expires` — form field `passwordExpires` · `permissions` — form field
- **Returns (parsed)**: `ActWebApiModelsUsersUserInfo`
- **Returns (raw)**: `ApiResult[ActWebApiModelsUsersUserInfo, UsersPost3Cf6457EErrorBody]`
- **Error**: `UsersPost3Cf6457EErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `StatusActWebApiUsersApiOrStr` | `act/models/enums/status_act_web_api_users_api.py` |
| `ActWebApiModelsUsersPermission` | `act/models/act_web_api_models_users_permission.py` |
| `ActWebApiModelsUsersPermissionDict` | `act/models/act_web_api_models_users_permission.py` |
| `ActWebApiModelsUsersUserInfo` | `act/models/act_web_api_models_users_user_info.py` |
| `UsersPost3Cf6457EErrorBody` | `act/errors/users_post3_cf6457_e_error.py` |

### client.users.users_put_analytic_configuration_view_definitions_676_a59_fa

- **Route**: `PUT /api/users/analytics/configurations/view-definitions/{id}`
- **Signature**: `def users_put_analytic_configuration_view_definitions_676_a59_fa(id_: str, *, user_id: str | None = None, definition: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `user_id` — form field `userId` · `definition` — form field
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UsersPutAnalyticConfigurationViewDefinitions676A59FaErrorBody]`
- **Error**: `UsersPutAnalyticConfigurationViewDefinitions676A59FaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `UsersPutAnalyticConfigurationViewDefinitions676A59FaErrorBody` | `act/errors/users_put_analytic_configuration_view_definitions676_a59_fa_error.py` |

### client.users.users_put_opportunity_pipeline_view_settings_cb26_e079

- **Route**: `PUT /api/users/analytics/configurations/opportunity-pipeline/{userId}`
- **Signature**: `def users_put_opportunity_pipeline_view_settings_cb26_e079(user_id_template: str, *, user_id: str | None = None, settings_definition: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id_template`
- **Params**: `user_id_template` — path `userId` · `user_id` — form field `userId` · `settings_definition` — form field `settingsDefinition`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], UsersPutOpportunityPipelineViewSettingsCb26E079ErrorBody]`
- **Error**: `UsersPutOpportunityPipelineViewSettingsCb26E079ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `UsersPutOpportunityPipelineViewSettingsCb26E079ErrorBody` | `act/errors/users_put_opportunity_pipeline_view_settings_cb26_e079_error.py` |

