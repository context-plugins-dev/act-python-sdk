<!-- Generated file — do not edit; regenerated with the SDK. -->

# WebhooksApi — operations

Accessor: `client.webhooks_api` · Source: `act/apis/webhooks_api.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.webhooks_api.webhooks_continue_511537_a0

- **Route**: `PUT /api/webhooks/{id}/continue`
- **Signature**: `def webhooks_continue_511537_a0(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], WebhooksContinue511537A0ErrorBody]`
- **Error**: `WebhooksContinue511537A0ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `WebhooksContinue511537A0ErrorBody` | `act/errors/webhooks_continue511537_a0_error.py` |

### client.webhooks_api.webhooks_delete_649_f8293

- **Route**: `DELETE /api/webhooks/{id}`
- **Signature**: `def webhooks_delete_649_f8293(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], WebhooksDelete649F8293ErrorBody]`
- **Error**: `WebhooksDelete649F8293ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `WebhooksDelete649F8293ErrorBody` | `act/errors/webhooks_delete649_f8293_error.py` |

### client.webhooks_api.webhooks_get_3_f017_bc6

- **Route**: `GET /api/webhooks`
- **Signature**: `def webhooks_get_3_f017_bc6(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsWebHooksRegistrationViewModel]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsWebHooksRegistrationViewModel], WebhooksGet3F017Bc6ErrorBody]`
- **Error**: `WebhooksGet3F017Bc6ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsWebHooksRegistrationViewModel` | `act/models/act_web_api_models_web_hooks_registration_view_model.py` |
| `WebhooksGet3F017Bc6ErrorBody` | `act/errors/webhooks_get3_f017_bc6_error.py` |

### client.webhooks_api.webhooks_get_8857_fc56

- **Route**: `GET /api/webhooks/{id}`
- **Signature**: `def webhooks_get_8857_fc56(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsWebHooksRegistrationViewModel`
- **Returns (raw)**: `ApiResult[ActWebApiModelsWebHooksRegistrationViewModel, WebhooksGet8857Fc56ErrorBody]`
- **Error**: `WebhooksGet8857Fc56ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsWebHooksRegistrationViewModel` | `act/models/act_web_api_models_web_hooks_registration_view_model.py` |
| `WebhooksGet8857Fc56ErrorBody` | `act/errors/webhooks_get8857_fc56_error.py` |

### client.webhooks_api.webhooks_patch_b8_c243_e8

- **Route**: `PATCH /api/webhooks/{id}`
- **Signature**: `def webhooks_patch_b8_c243_e8(id_: str, *, monitor: MonitorOrStr | None = None, trigger_event: TriggerEventOrStr | None = None, monitor_name: str | None = None, query_option: str | None = None, callback_url: str | None = None, callback_id: str | None = None, callback_token: str | None = None, cert_hash_string: str | None = None, description: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `monitor` — form field · `trigger_event` — form field `triggerEvent` · `monitor_name` — form field `monitorName` · `query_option` — form field `queryOption` · `callback_url` — form field `callbackUrl` · `callback_id` — form field `callbackId` · `callback_token` — form field `callbackToken` · `cert_hash_string` — form field `certHashString` · `description` — form field
- **Returns (parsed)**: `ActWebApiModelsWebHooksRegistrationViewModel`
- **Returns (raw)**: `ApiResult[ActWebApiModelsWebHooksRegistrationViewModel, WebhooksPatchB8C243E8ErrorBody]`
- **Error**: `WebhooksPatchB8C243E8ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `MonitorOrStr` | `act/models/enums/monitor.py` |
| `TriggerEventOrStr` | `act/models/enums/trigger_event.py` |
| `ActWebApiModelsWebHooksRegistrationViewModel` | `act/models/act_web_api_models_web_hooks_registration_view_model.py` |
| `WebhooksPatchB8C243E8ErrorBody` | `act/errors/webhooks_patch_b8_c243_e8_error.py` |

### client.webhooks_api.webhooks_post_ee3_ccfa8

- **Route**: `POST /api/webhooks`
- **Signature**: `def webhooks_post_ee3_ccfa8(*, monitor: MonitorOrStr | None = None, trigger_event: TriggerEventOrStr | None = None, monitor_name: str | None = None, query_option: str | None = None, callback_url: str | None = None, callback_id: str | None = None, callback_token: str | None = None, cert_hash_string: str | None = None, description: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `monitor` — form field · `trigger_event` — form field `triggerEvent` · `monitor_name` — form field `monitorName` · `query_option` — form field `queryOption` · `callback_url` — form field `callbackUrl` · `callback_id` — form field `callbackId` · `callback_token` — form field `callbackToken` · `cert_hash_string` — form field `certHashString` · `description` — form field
- **Returns (parsed)**: `ActWebApiModelsWebHooksRegistrationViewModel`
- **Returns (raw)**: `ApiResult[ActWebApiModelsWebHooksRegistrationViewModel, WebhooksPostEe3Ccfa8ErrorBody]`
- **Error**: `WebhooksPostEe3Ccfa8ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `MonitorOrStr` | `act/models/enums/monitor.py` |
| `TriggerEventOrStr` | `act/models/enums/trigger_event.py` |
| `ActWebApiModelsWebHooksRegistrationViewModel` | `act/models/act_web_api_models_web_hooks_registration_view_model.py` |
| `WebhooksPostEe3Ccfa8ErrorBody` | `act/errors/webhooks_post_ee3_ccfa8_error.py` |

### client.webhooks_api.webhooks_put_token_reset_c1_a718_d3

- **Route**: `PUT /api/webhooks/reset-token`
- **Signature**: `def webhooks_put_token_reset_c1_a718_d3(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsWebHooksRegistrationViewModel`
- **Returns (raw)**: `ApiResult[ActWebApiModelsWebHooksRegistrationViewModel, WebhooksPutTokenResetC1A718D3ErrorBody]`
- **Error**: `WebhooksPutTokenResetC1A718D3ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsWebHooksRegistrationViewModel` | `act/models/act_web_api_models_web_hooks_registration_view_model.py` |
| `WebhooksPutTokenResetC1A718D3ErrorBody` | `act/errors/webhooks_put_token_reset_c1_a718_d3_error.py` |

### client.webhooks_api.webhooks_put_20_b03_a3_c

- **Route**: `PUT /api/webhooks/{id}`
- **Signature**: `def webhooks_put_20_b03_a3_c(id_: str, *, monitor: MonitorOrStr | None = None, trigger_event: TriggerEventOrStr | None = None, monitor_name: str | None = None, query_option: str | None = None, callback_url: str | None = None, callback_id: str | None = None, callback_token: str | None = None, cert_hash_string: str | None = None, description: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `monitor` — form field · `trigger_event` — form field `triggerEvent` · `monitor_name` — form field `monitorName` · `query_option` — form field `queryOption` · `callback_url` — form field `callbackUrl` · `callback_id` — form field `callbackId` · `callback_token` — form field `callbackToken` · `cert_hash_string` — form field `certHashString` · `description` — form field
- **Returns (parsed)**: `ActWebApiModelsWebHooksRegistrationViewModel`
- **Returns (raw)**: `ApiResult[ActWebApiModelsWebHooksRegistrationViewModel, WebhooksPut20B03A3CErrorBody]`
- **Error**: `WebhooksPut20B03A3CErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `MonitorOrStr` | `act/models/enums/monitor.py` |
| `TriggerEventOrStr` | `act/models/enums/trigger_event.py` |
| `ActWebApiModelsWebHooksRegistrationViewModel` | `act/models/act_web_api_models_web_hooks_registration_view_model.py` |
| `WebhooksPut20B03A3CErrorBody` | `act/errors/webhooks_put20_b03_a3_c_error.py` |

### client.webhooks_api.webhooks_suspend_a12_b132_d

- **Route**: `PUT /api/webhooks/{id}/suspend`
- **Signature**: `def webhooks_suspend_a12_b132_d(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], WebhooksSuspendA12B132DErrorBody]`
- **Error**: `WebhooksSuspendA12B132DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `WebhooksSuspendA12B132DErrorBody` | `act/errors/webhooks_suspend_a12_b132_d_error.py` |

