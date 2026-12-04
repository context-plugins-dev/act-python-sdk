<!-- Generated file — do not edit; regenerated with the SDK. -->

# Database — operations

Accessor: `client.database` · Source: `act/apis/database.py` · 13 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.database.database_delete_database_backup_13928_ffb

- **Route**: `DELETE /api/database/backups/{filename}`
- **Signature**: `def database_delete_database_backup_13928_ffb(filename: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `filename`
- **Params**: `filename` — path
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DatabaseDeleteDatabaseBackup13928FfbErrorBody]`
- **Error**: `DatabaseDeleteDatabaseBackup13928FfbErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `DatabaseDeleteDatabaseBackup13928FfbErrorBody` | `act/errors/database_delete_database_backup13928_ffb_error.py` |

### client.database.database_delete_demo_data_e0546_cc6

- **Route**: `DELETE /api/database/demo-data`
- **Signature**: `def database_delete_demo_data_e0546_cc6(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DatabaseDeleteDemoDataE0546Cc6ErrorBody]`
- **Error**: `DatabaseDeleteDemoDataE0546Cc6ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `DatabaseDeleteDemoDataE0546Cc6ErrorBody` | `act/errors/database_delete_demo_data_e0546_cc6_error.py` |

### client.database.database_get_database_backup_a1_f60887

- **Route**: `GET /api/database/backups/{filename}`
- **Signature**: `def database_get_database_backup_a1_f60887(filename: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `filename`
- **Params**: `filename` — path
- **Returns (parsed)**: `ActWebApiModelsDatabaseDatabaseBackupInfo`
- **Returns (raw)**: `ApiResult[ActWebApiModelsDatabaseDatabaseBackupInfo, DatabaseGetDatabaseBackupA1F60887ErrorBody]`
- **Error**: `DatabaseGetDatabaseBackupA1F60887ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsDatabaseDatabaseBackupInfo` | `act/models/act_web_api_models_database_database_backup_info.py` |
| `DatabaseGetDatabaseBackupA1F60887ErrorBody` | `act/errors/database_get_database_backup_a1_f60887_error.py` |

### client.database.database_get_database_backups_202_fe0_bb

- **Route**: `GET /api/database/backups`
- **Signature**: `def database_get_database_backups_202_fe0_bb(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsDatabaseDatabaseBackupInfo`
- **Returns (raw)**: `ApiResult[ActWebApiModelsDatabaseDatabaseBackupInfo, DatabaseGetDatabaseBackups202Fe0BbErrorBody]`
- **Error**: `DatabaseGetDatabaseBackups202Fe0BbErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsDatabaseDatabaseBackupInfo` | `act/models/act_web_api_models_database_database_backup_info.py` |
| `DatabaseGetDatabaseBackups202Fe0BbErrorBody` | `act/errors/database_get_database_backups202_fe0_bb_error.py` |

### client.database.database_get_demo_data_status_d1_cd9_d1_f

- **Route**: `GET /api/database/demo-data-status`
- **Signature**: `def database_get_demo_data_status_d1_cd9_d1_f(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DatabaseGetDemoDataStatusD1Cd9D1FErrorBody]`
- **Error**: `DatabaseGetDemoDataStatusD1Cd9D1FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `DatabaseGetDemoDataStatusD1Cd9D1FErrorBody` | `act/errors/database_get_demo_data_status_d1_cd9_d1_f_error.py` |

### client.database.database_get_lock_1_b68_f9_f3

- **Route**: `GET /api/database/maintenance/lock`
- **Signature**: `def database_get_lock_1_b68_f9_f3(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DatabaseGetLock1B68F9F3ErrorBody]`
- **Error**: `DatabaseGetLock1B68F9F3ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `DatabaseGetLock1B68F9F3ErrorBody` | `act/errors/database_get_lock1_b68_f9_f3_error.py` |

### client.database.database_get_open_sessions_e10_d6976

- **Route**: `GET /api/opened/sessions`
- **Signature**: `def database_get_open_sessions_e10_d6976(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DatabaseGetOpenSessionsE10D6976ErrorBody]`
- **Error**: `DatabaseGetOpenSessionsE10D6976ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `DatabaseGetOpenSessionsE10D6976ErrorBody` | `act/errors/database_get_open_sessions_e10_d6976_error.py` |

### client.database.database_post_database_backup_c5_ec02_be

- **Route**: `POST /api/database/backups`
- **Signature**: `def database_post_database_backup_c5_ec02_be(*, username: str | None = None, password: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `username` — form field · `password` — form field
- **Returns (parsed)**: `ActWebApiModelsDatabaseDatabaseBackupUser`
- **Returns (raw)**: `ApiResult[ActWebApiModelsDatabaseDatabaseBackupUser, DatabasePostDatabaseBackupC5Ec02BeErrorBody]`
- **Error**: `DatabasePostDatabaseBackupC5Ec02BeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsDatabaseDatabaseBackupUser` | `act/models/act_web_api_models_database_database_backup_user.py` |
| `DatabasePostDatabaseBackupC5Ec02BeErrorBody` | `act/errors/database_post_database_backup_c5_ec02_be_error.py` |

### client.database.database_post_database_2_ebcd826

- **Route**: `POST /api/database`
- **Signature**: `def database_post_database_2_ebcd826(database_name: str, username: str, password: str, *, shared: bool | None = None, currency: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `database_name`, `username`, `password`
- **Params**: `database_name` — form field `databaseName` · `username` — form field · `password` — form field · `shared` — form field · `currency` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DatabasePostDatabase2Ebcd826ErrorBody]`
- **Error**: `DatabasePostDatabase2Ebcd826ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `DatabasePostDatabase2Ebcd826ErrorBody` | `act/errors/database_post_database2_ebcd826_error.py` |

### client.database.database_post_demo_data_8_bc3_a811

- **Route**: `POST /api/database/demo-data`
- **Signature**: `def database_post_demo_data_8_bc3_a811(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DatabasePostDemoData8Bc3A811ErrorBody]`
- **Error**: `DatabasePostDemoData8Bc3A811ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `DatabasePostDemoData8Bc3A811ErrorBody` | `act/errors/database_post_demo_data8_bc3_a811_error.py` |

### client.database.database_post_lock_59_b1_c239

- **Route**: `POST /api/database/maintenance/lock`
- **Signature**: `def database_post_lock_59_b1_c239(*, comments: str | None = None, delay_until_lock: int | None = None, reason: ReasonOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `comments` — form field · `delay_until_lock` — form field `delayUntilLock` · `reason` — form field
- **Returns (parsed)**: `ActWebApiModelsDatabaseLockResult`
- **Returns (raw)**: `ApiResult[ActWebApiModelsDatabaseLockResult, DatabasePostLock59B1C239ErrorBody]`
- **Error**: `DatabasePostLock59B1C239ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ReasonOrStr` | `act/models/enums/reason.py` |
| `ActWebApiModelsDatabaseLockResult` | `act/models/act_web_api_models_database_lock_result.py` |
| `DatabasePostLock59B1C239ErrorBody` | `act/errors/database_post_lock59_b1_c239_error.py` |

### client.database.database_post_unlock_2_cd3_dc88

- **Route**: `POST /api/database/maintenance/unlock`
- **Signature**: `def database_post_unlock_2_cd3_dc88(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DatabasePostUnlock2Cd3Dc88ErrorBody]`
- **Error**: `DatabasePostUnlock2Cd3Dc88ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `DatabasePostUnlock2Cd3Dc88ErrorBody` | `act/errors/database_post_unlock2_cd3_dc88_error.py` |

### client.database.database_put_database_backup_7_e76_a423

- **Route**: `PUT /api/database/backups`
- **Signature**: `def database_put_database_backup_7_e76_a423(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsDatabaseDatabaseBackupUser`
- **Returns (raw)**: `ApiResult[ActWebApiModelsDatabaseDatabaseBackupUser, DatabasePutDatabaseBackup7E76A423ErrorBody]`
- **Error**: `DatabasePutDatabaseBackup7E76A423ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsDatabaseDatabaseBackupUser` | `act/models/act_web_api_models_database_database_backup_user.py` |
| `DatabasePutDatabaseBackup7E76A423ErrorBody` | `act/errors/database_put_database_backup7_e76_a423_error.py` |

