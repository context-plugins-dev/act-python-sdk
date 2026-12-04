<!-- Generated file — do not edit; regenerated with the SDK. -->

# Products — operations

Accessor: `client.products` · Source: `act/apis/products.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.products.products_delete_8_eb4_a086

- **Route**: `DELETE /api/Products/{id}`
- **Signature**: `def products_delete_8_eb4_a086(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ProductsDelete8Eb4A086ErrorBody]`
- **Error**: `ProductsDelete8Eb4A086ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ProductsDelete8Eb4A086ErrorBody` | `act/errors/products_delete8_eb4_a086_error.py` |

### client.products.products_get_00075_a29

- **Route**: `GET /api/Products/{id}`
- **Signature**: `def products_get_00075_a29(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsProductsProduct`
- **Returns (raw)**: `ApiResult[ActWebApiModelsProductsProduct, ProductsGet00075A29ErrorBody]`
- **Error**: `ProductsGet00075A29ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsProductsProduct` | `act/models/act_web_api_models_products_product.py` |
| `ProductsGet00075A29ErrorBody` | `act/errors/products_get00075_a29_error.py` |

### client.products.products_get_c9_a89283

- **Route**: `GET /api/Products`
- **Signature**: `def products_get_c9_a89283(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsProductsProduct]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsProductsProduct], ProductsGetC9A89283ErrorBody]`
- **Error**: `ProductsGetC9A89283ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsProductsProduct` | `act/models/act_web_api_models_products_product.py` |
| `ProductsGetC9A89283ErrorBody` | `act/errors/products_get_c9_a89283_error.py` |

### client.products.products_patch_779_e4_af5

- **Route**: `PATCH /api/Products/{id}`
- **Signature**: `def products_patch_779_e4_af5(id_template: str, *, id_: str | None = None, name: str | None = None, cost: float | None = None, create_date: RFC3339DateTime | None = None, edit_date: RFC3339DateTime | None = None, item_number: str | None = None, price: float | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`
- **Params**: `id_template` — path `id` · `id_` — form field `id` · `name` — form field · `cost` — form field · `create_date` — form field `createDate` · `edit_date` — form field `editDate` · `item_number` — form field `itemNumber` · `price` — form field
- **Returns (parsed)**: `ActWebApiModelsProductsProduct`
- **Returns (raw)**: `ApiResult[ActWebApiModelsProductsProduct, ProductsPatch779E4Af5ErrorBody]`
- **Error**: `ProductsPatch779E4Af5ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsProductsProduct` | `act/models/act_web_api_models_products_product.py` |
| `ProductsPatch779E4Af5ErrorBody` | `act/errors/products_patch779_e4_af5_error.py` |

### client.products.products_post_37_ad3_de4

- **Route**: `POST /api/Products`
- **Signature**: `def products_post_37_ad3_de4(*, id_: str | None = None, name: str | None = None, cost: float | None = None, create_date: RFC3339DateTime | None = None, edit_date: RFC3339DateTime | None = None, item_number: str | None = None, price: float | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `id_` — form field `id` · `name` — form field · `cost` — form field · `create_date` — form field `createDate` · `edit_date` — form field `editDate` · `item_number` — form field `itemNumber` · `price` — form field
- **Returns (parsed)**: `ActWebApiModelsProductsProduct`
- **Returns (raw)**: `ApiResult[ActWebApiModelsProductsProduct, ProductsPost37Ad3De4ErrorBody]`
- **Error**: `ProductsPost37Ad3De4ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsProductsProduct` | `act/models/act_web_api_models_products_product.py` |
| `ProductsPost37Ad3De4ErrorBody` | `act/errors/products_post37_ad3_de4_error.py` |

### client.products.products_put_90182304

- **Route**: `PUT /api/Products/{id}`
- **Signature**: `def products_put_90182304(id_template: str, *, id_: str | None = None, name: str | None = None, cost: float | None = None, create_date: RFC3339DateTime | None = None, edit_date: RFC3339DateTime | None = None, item_number: str | None = None, price: float | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`
- **Params**: `id_template` — path `id` · `id_` — form field `id` · `name` — form field · `cost` — form field · `create_date` — form field `createDate` · `edit_date` — form field `editDate` · `item_number` — form field `itemNumber` · `price` — form field
- **Returns (parsed)**: `ActWebApiModelsProductsProduct`
- **Returns (raw)**: `ApiResult[ActWebApiModelsProductsProduct, ProductsPut90182304ErrorBody]`
- **Error**: `ProductsPut90182304ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsProductsProduct` | `act/models/act_web_api_models_products_product.py` |
| `ProductsPut90182304ErrorBody` | `act/errors/products_put90182304_error.py` |

