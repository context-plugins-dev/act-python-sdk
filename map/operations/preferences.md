<!-- Generated file — do not edit; regenerated with the SDK. -->

# Preferences — operations

Accessor: `client.preferences` · Source: `act/apis/preferences.py` · 12 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.preferences.preferences_delete_preferences_dac20_ccd

- **Route**: `DELETE /api/preferences/{id}`
- **Signature**: `def preferences_delete_preferences_dac20_ccd(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], PreferencesDeletePreferencesDac20CcdErrorBody]`
- **Error**: `PreferencesDeletePreferencesDac20CcdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PreferencesDeletePreferencesDac20CcdErrorBody` | `act/errors/preferences_delete_preferences_dac20_ccd_error.py` |

### client.preferences.preferences_get_color_palette_cd5_a7_dac

- **Route**: `GET /api/preferences/tasks/color-palette`
- **Signature**: `def preferences_get_color_palette_cd5_a7_dac(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsPreferencesCalendarColorPalette]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsPreferencesCalendarColorPalette], PreferencesGetColorPaletteCd5A7DacErrorBody]`
- **Error**: `PreferencesGetColorPaletteCd5A7DacErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsPreferencesCalendarColorPalette` | `act/models/act_web_api_models_preferences_calendar_color_palette.py` |
| `PreferencesGetColorPaletteCd5A7DacErrorBody` | `act/errors/preferences_get_color_palette_cd5_a7_dac_error.py` |

### client.preferences.preferences_get_contact_salutation_preferences_2_c8_e9_c92

- **Route**: `GET /api/preferences/contact/salutation-and-names`
- **Signature**: `def preferences_get_contact_salutation_preferences_2_c8_e9_c92(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsPreferencesSalutationNamePreferences`
- **Returns (raw)**: `ApiResult[ActWebApiModelsPreferencesSalutationNamePreferences, PreferencesGetContactSalutationPreferences2C8E9C92ErrorBody]`
- **Error**: `PreferencesGetContactSalutationPreferences2C8E9C92ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsPreferencesSalutationNamePreferences` | `act/models/act_web_api_models_preferences_salutation_name_preferences.py` |
| `PreferencesGetContactSalutationPreferences2C8E9C92ErrorBody` | `act/errors/preferences_get_contact_salutation_preferences2_c8_e9_c92_error.py` |

### client.preferences.preferences_get_contacts_duplicates_settings_35_c0_db85

- **Route**: `GET /api/preferences/duplicates-checking/{recordType}`
- **Signature**: `def preferences_get_contacts_duplicates_settings_35_c0_db85(record_type: RecordTypeActWebApiPreferencesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type`
- **Params**: `record_type` — path `recordType`
- **Returns (parsed)**: `ActWebApiModelsPreferencesDuplicatesPreferences`
- **Returns (raw)**: `ApiResult[ActWebApiModelsPreferencesDuplicatesPreferences, PreferencesGetContactsDuplicatesSettings35C0Db85ErrorBody]`
- **Error**: `PreferencesGetContactsDuplicatesSettings35C0Db85ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `RecordTypeActWebApiPreferencesApiOrStr` | `act/models/enums/record_type_act_web_api_preferences_api.py` |
| `ActWebApiModelsPreferencesDuplicatesPreferences` | `act/models/act_web_api_models_preferences_duplicates_preferences.py` |
| `PreferencesGetContactsDuplicatesSettings35C0Db85ErrorBody` | `act/errors/preferences_get_contacts_duplicates_settings35_c0_db85_error.py` |

### client.preferences.preferences_get_duplicate_fields_d08_c6_e56

- **Route**: `GET /api/preferences/duplicates-checking/{recordType}/fields`
- **Signature**: `def preferences_get_duplicate_fields_d08_c6_e56(record_type: RecordTypeActWebApiPreferencesApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type`
- **Params**: `record_type` — path `recordType`
- **Returns (parsed)**: `list[ActWebApiModelsPreferencesDuplicatesField]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsPreferencesDuplicatesField], PreferencesGetDuplicateFieldsD08C6E56ErrorBody]`
- **Error**: `PreferencesGetDuplicateFieldsD08C6E56ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `RecordTypeActWebApiPreferencesApiOrStr` | `act/models/enums/record_type_act_web_api_preferences_api.py` |
| `ActWebApiModelsPreferencesDuplicatesField` | `act/models/act_web_api_models_preferences_duplicates_field.py` |
| `PreferencesGetDuplicateFieldsD08C6E56ErrorBody` | `act/errors/preferences_get_duplicate_fields_d08_c6_e56_error.py` |

### client.preferences.preferences_get_preferences_1_be4_a240

- **Route**: `GET /api/preferences`
- **Signature**: `def preferences_get_preferences_1_be4_a240(*, search: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `search` — query
- **Returns (parsed)**: `ActWebApiModelsUsersPreference`
- **Returns (raw)**: `ApiResult[ActWebApiModelsUsersPreference, PreferencesGetPreferences1Be4A240ErrorBody]`
- **Error**: `PreferencesGetPreferences1Be4A240ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersPreference` | `act/models/act_web_api_models_users_preference.py` |
| `PreferencesGetPreferences1Be4A240ErrorBody` | `act/errors/preferences_get_preferences1_be4_a240_error.py` |

### client.preferences.preferences_get_tasks_preferences_0_d5_d4992

- **Route**: `GET /api/preferences/tasks`
- **Signature**: `def preferences_get_tasks_preferences_0_d5_d4992(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsPreferencesTaskPreferences`
- **Returns (raw)**: `ApiResult[ActWebApiModelsPreferencesTaskPreferences, PreferencesGetTasksPreferences0D5D4992ErrorBody]`
- **Error**: `PreferencesGetTasksPreferences0D5D4992ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsPreferencesTaskPreferences` | `act/models/act_web_api_models_preferences_task_preferences.py` |
| `PreferencesGetTasksPreferences0D5D4992ErrorBody` | `act/errors/preferences_get_tasks_preferences0_d5_d4992_error.py` |

### client.preferences.preferences_post_preferences_ac8_ae5_e2

- **Route**: `POST /api/preferences`
- **Signature**: `def preferences_post_preferences_ac8_ae5_e2(*, id_: str | None = None, name: str | None = None, value: dict[str, Any] | None = None, is_admin: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `id_` — form field `id` · `name` — form field · `value` — form field · `is_admin` — form field `isAdmin`
- **Returns (parsed)**: `ActWebApiModelsUsersPreference`
- **Returns (raw)**: `ApiResult[ActWebApiModelsUsersPreference, PreferencesPostPreferencesAc8Ae5E2ErrorBody]`
- **Error**: `PreferencesPostPreferencesAc8Ae5E2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersPreference` | `act/models/act_web_api_models_users_preference.py` |
| `PreferencesPostPreferencesAc8Ae5E2ErrorBody` | `act/errors/preferences_post_preferences_ac8_ae5_e2_error.py` |

### client.preferences.preferences_put_contact_salutation_preferences_610_e1_a3_f

- **Route**: `PUT /api/preferences/contact/salutation-and-names`
- **Signature**: `def preferences_put_contact_salutation_preferences_610_e1_a3_f(*, name_affix_settings: list[ActWebApiModelsPreferencesNameAffixSetting | ActWebApiModelsPreferencesNameAffixSettingDict] | None = None, salutation_settings: list[ActWebApiModelsPreferencesSalutationSetting | ActWebApiModelsPreferencesSalutationSettingDict] | None = None, auto_show_dialog: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `name_affix_settings` — form field `nameAffixSettings` · `salutation_settings` — form field `salutationSettings` · `auto_show_dialog` — form field `autoShowDialog`
- **Returns (parsed)**: `ActWebApiModelsPreferencesSalutationNamePreferences`
- **Returns (raw)**: `ApiResult[ActWebApiModelsPreferencesSalutationNamePreferences, PreferencesPutContactSalutationPreferences610E1A3FErrorBody]`
- **Error**: `PreferencesPutContactSalutationPreferences610E1A3FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsPreferencesNameAffixSetting` | `act/models/act_web_api_models_preferences_name_affix_setting.py` |
| `ActWebApiModelsPreferencesNameAffixSettingDict` | `act/models/act_web_api_models_preferences_name_affix_setting.py` |
| `ActWebApiModelsPreferencesSalutationSetting` | `act/models/act_web_api_models_preferences_salutation_setting.py` |
| `ActWebApiModelsPreferencesSalutationSettingDict` | `act/models/act_web_api_models_preferences_salutation_setting.py` |
| `ActWebApiModelsPreferencesSalutationNamePreferences` | `act/models/act_web_api_models_preferences_salutation_name_preferences.py` |
| `PreferencesPutContactSalutationPreferences610E1A3FErrorBody` | `act/errors/preferences_put_contact_salutation_preferences610_e1_a3_f_error.py` |

### client.preferences.preferences_put_contacts_duplicates_settings_331_ae30_f

- **Route**: `PUT /api/preferences/duplicates-checking/{recordType}`
- **Signature**: `def preferences_put_contacts_duplicates_settings_331_ae30_f(record_type: RecordTypeActWebApiPreferencesApiOrStr, *, fields: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `record_type`
- **Params**: `record_type` — path `recordType` · `fields` — form field
- **Returns (parsed)**: `ActWebApiModelsPreferencesDuplicatesPreferences`
- **Returns (raw)**: `ApiResult[ActWebApiModelsPreferencesDuplicatesPreferences, PreferencesPutContactsDuplicatesSettings331Ae30FErrorBody]`
- **Error**: `PreferencesPutContactsDuplicatesSettings331Ae30FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `RecordTypeActWebApiPreferencesApiOrStr` | `act/models/enums/record_type_act_web_api_preferences_api.py` |
| `ActWebApiModelsPreferencesDuplicatesPreferences` | `act/models/act_web_api_models_preferences_duplicates_preferences.py` |
| `PreferencesPutContactsDuplicatesSettings331Ae30FErrorBody` | `act/errors/preferences_put_contacts_duplicates_settings331_ae30_f_error.py` |

### client.preferences.preferences_put_preferences_6_dbb04_e0

- **Route**: `PUT /api/preferences/{id}`
- **Signature**: `def preferences_put_preferences_6_dbb04_e0(id_template: str, *, id_: str | None = None, name: str | None = None, value: dict[str, Any] | None = None, is_admin: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`
- **Params**: `id_template` — path `id` · `id_` — form field `id` · `name` — form field · `value` — form field · `is_admin` — form field `isAdmin`
- **Returns (parsed)**: `ActWebApiModelsUsersPreference`
- **Returns (raw)**: `ApiResult[ActWebApiModelsUsersPreference, PreferencesPutPreferences6Dbb04E0ErrorBody]`
- **Error**: `PreferencesPutPreferences6Dbb04E0ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersPreference` | `act/models/act_web_api_models_users_preference.py` |
| `PreferencesPutPreferences6Dbb04E0ErrorBody` | `act/errors/preferences_put_preferences6_dbb04_e0_error.py` |

### client.preferences.preferences_put_tasks_preferences_33_bb4_f54

- **Route**: `PUT /api/preferences/tasks`
- **Signature**: `def preferences_put_tasks_preferences_33_bb4_f54(*, clearing_tasks: ClearingTasksOrStr | None = None, task_conflict_checking: bool | None = None, make_new_task_public: bool | None = None, scheduling_separate_tasks: bool | None = None, schedule_task_for_new_contact: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `clearing_tasks` — form field `clearingTasks` · `task_conflict_checking` — form field `taskConflictChecking` · `make_new_task_public` — form field `makeNewTaskPublic` · `scheduling_separate_tasks` — form field `schedulingSeparateTasks` · `schedule_task_for_new_contact` — form field `scheduleTaskForNewContact`
- **Returns (parsed)**: `ActWebApiModelsPreferencesTaskPreferences`
- **Returns (raw)**: `ApiResult[ActWebApiModelsPreferencesTaskPreferences, PreferencesPutTasksPreferences33Bb4F54ErrorBody]`
- **Error**: `PreferencesPutTasksPreferences33Bb4F54ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ClearingTasksOrStr` | `act/models/enums/clearing_tasks.py` |
| `ActWebApiModelsPreferencesTaskPreferences` | `act/models/act_web_api_models_preferences_task_preferences.py` |
| `PreferencesPutTasksPreferences33Bb4F54ErrorBody` | `act/errors/preferences_put_tasks_preferences33_bb4_f54_error.py` |

