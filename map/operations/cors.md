<!-- Generated file — do not edit; regenerated with the SDK. -->

# Cors — operations

Accessor: `client.cors` · Source: `act/apis/cors.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.cors.cors_delete_allowed_cors_origin_c0_a842_d5

- **Route**: `DELETE /api/Cors/{id}`
- **Signature**: `def cors_delete_allowed_cors_origin_c0_a842_d5(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], CorsDeleteAllowedCorsOriginC0A842D5ErrorBody]`
- **Error**: `CorsDeleteAllowedCorsOriginC0A842D5ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `CorsDeleteAllowedCorsOriginC0A842D5ErrorBody` | `act/errors/cors_delete_allowed_cors_origin_c0_a842_d5_error.py` |

### client.cors.cors_get_allowed_cors_656_a6_dca

- **Route**: `GET /api/Cors`
- **Signature**: `def cors_get_allowed_cors_656_a6_dca(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, CorsGetAllowedCors656A6DcaErrorBody]`
- **Error**: `CorsGetAllowedCors656A6DcaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `CorsGetAllowedCors656A6DcaErrorBody` | `act/errors/cors_get_allowed_cors656_a6_dca_error.py` |

### client.cors.cors_get_allowed_cors_949584_d1

- **Route**: `GET /api/Cors/{id}`
- **Signature**: `def cors_get_allowed_cors_949584_d1(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, CorsGetAllowedCors949584D1ErrorBody]`
- **Error**: `CorsGetAllowedCors949584D1ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `CorsGetAllowedCors949584D1ErrorBody` | `act/errors/cors_get_allowed_cors949584_d1_error.py` |

### client.cors.cors_put_allowed_cors_origin_fd355_c2_f

- **Route**: `PUT /api/Cors/{id}`
- **Signature**: `def cors_put_allowed_cors_origin_fd355_c2_f(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `str`
- **Returns (raw)**: `ApiResult[str, CorsPutAllowedCorsOriginFd355C2FErrorBody]`
- **Error**: `CorsPutAllowedCorsOriginFd355C2FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `CorsPutAllowedCorsOriginFd355C2FErrorBody` | `act/errors/cors_put_allowed_cors_origin_fd355_c2_f_error.py` |

