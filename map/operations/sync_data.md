<!-- Generated file — do not edit; regenerated with the SDK. -->

# SyncData — operations

Accessor: `client.sync_data` · Source: `act/apis/sync_data.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.sync_data.sync_data_post_refresh_email_integarion_cache_480299_e9

- **Route**: `POST /api/email-integration-cache-refresh`
- **Signature**: `def sync_data_post_refresh_email_integarion_cache_480299_e9(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], SyncDataPostRefreshEmailIntegarionCache480299E9ErrorBody]`
- **Error**: `SyncDataPostRefreshEmailIntegarionCache480299E9ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `SyncDataPostRefreshEmailIntegarionCache480299E9ErrorBody` | `act/errors/sync_data_post_refresh_email_integarion_cache480299_e9_error.py` |

### client.sync_data.sync_data_post_search_contacts_by_business_email_094_fd90_d

- **Route**: `POST /api/sync-data/search-contacts-by-business-email`
- **Signature**: `def sync_data_post_search_contacts_by_business_email_094_fd90_d(body: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `dict[str, str]`
- **Returns (raw)**: `ApiResult[dict[str, str], SyncDataPostSearchContactsByBusinessEmail094Fd90DErrorBody]`
- **Error**: `SyncDataPostSearchContactsByBusinessEmail094Fd90DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `SyncDataPostSearchContactsByBusinessEmail094Fd90DErrorBody` | `act/errors/sync_data_post_search_contacts_by_business_email094_fd90_d_error.py` |

### client.sync_data.sync_data_post_search_synced_calendar_uids_ac7119_f4

- **Route**: `POST /api/sync-data/search-synced-calendar-uids`
- **Signature**: `def sync_data_post_search_synced_calendar_uids_ac7119_f4(body: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `list[ActWebApiModelsSyncDataActivitySyncInfo]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsSyncDataActivitySyncInfo], SyncDataPostSearchSyncedCalendarUidsAc7119F4ErrorBody]`
- **Error**: `SyncDataPostSearchSyncedCalendarUidsAc7119F4ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsSyncDataActivitySyncInfo` | `act/models/act_web_api_models_sync_data_activity_sync_info.py` |
| `SyncDataPostSearchSyncedCalendarUidsAc7119F4ErrorBody` | `act/errors/sync_data_post_search_synced_calendar_uids_ac7119_f4_error.py` |

### client.sync_data.sync_data_post_search_synced_external_id_8_f2_c702_d

- **Route**: `POST /api/sync-data/search-synced-external-ids`
- **Signature**: `def sync_data_post_search_synced_external_id_8_f2_c702_d(body: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `list[str]`
- **Returns (raw)**: `ApiResult[list[str], SyncDataPostSearchSyncedExternalId8F2C702DErrorBody]`
- **Error**: `SyncDataPostSearchSyncedExternalId8F2C702DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `SyncDataPostSearchSyncedExternalId8F2C702DErrorBody` | `act/errors/sync_data_post_search_synced_external_id8_f2_c702_d_error.py` |

