<!-- Generated file — do not edit; regenerated with the SDK. -->

# System — operations

Accessor: `client.system` · Source: `act/apis/system.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.system.system_get_multilanguage_currencies_56_f2_b4_ed

- **Route**: `GET /api/multilanguage/currencies`
- **Signature**: `def system_get_multilanguage_currencies_56_f2_b4_ed(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsDatabaseCurrency]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsDatabaseCurrency], SystemGetMultilanguageCurrencies56F2B4EdErrorBody]`
- **Error**: `SystemGetMultilanguageCurrencies56F2B4EdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsDatabaseCurrency` | `act/models/act_web_api_models_database_currency.py` |
| `SystemGetMultilanguageCurrencies56F2B4EdErrorBody` | `act/errors/system_get_multilanguage_currencies56_f2_b4_ed_error.py` |

### client.system.system_get_multilanguage_currency_deprecated_f1_f71_f04

- **Route**: `GET /api/multilanguage/currency`
- **Signature**: `def system_get_multilanguage_currency_deprecated_f1_f71_f04(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsDatabaseCurrency`
- **Returns (raw)**: `ApiResult[ActWebApiModelsDatabaseCurrency, SystemGetMultilanguageCurrencyDeprecatedF1F71F04ErrorBody]`
- **Error**: `SystemGetMultilanguageCurrencyDeprecatedF1F71F04ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsDatabaseCurrency` | `act/models/act_web_api_models_database_currency.py` |
| `SystemGetMultilanguageCurrencyDeprecatedF1F71F04ErrorBody` | `act/errors/system_get_multilanguage_currency_deprecated_f1_f71_f04_error.py` |

### client.system.system_get_multilanguage_currency_403_c990_d

- **Route**: `GET /api/multilanguage/currencies/current`
- **Signature**: `def system_get_multilanguage_currency_403_c990_d(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsDatabaseCurrency`
- **Returns (raw)**: `ApiResult[ActWebApiModelsDatabaseCurrency, SystemGetMultilanguageCurrency403C990DErrorBody]`
- **Error**: `SystemGetMultilanguageCurrency403C990DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsDatabaseCurrency` | `act/models/act_web_api_models_database_currency.py` |
| `SystemGetMultilanguageCurrency403C990DErrorBody` | `act/errors/system_get_multilanguage_currency403_c990_d_error.py` |

### client.system.system_get_serial_number_d9_ef7725

- **Route**: `GET /api/registration`
- **Signature**: `def system_get_serial_number_d9_ef7725(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsUtilitiesLicenseInfo`
- **Returns (raw)**: `ApiResult[ActWebApiModelsUtilitiesLicenseInfo, SystemGetSerialNumberD9Ef7725ErrorBody]`
- **Error**: `SystemGetSerialNumberD9Ef7725ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUtilitiesLicenseInfo` | `act/models/act_web_api_models_utilities_license_info.py` |
| `SystemGetSerialNumberD9Ef7725ErrorBody` | `act/errors/system_get_serial_number_d9_ef7725_error.py` |

### client.system.system_get_version_2833248_c

- **Route**: `GET /api/system`
- **Signature**: `def system_get_version_2833248_c(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsUtilitiesSystemInfo`
- **Returns (raw)**: `ApiResult[ActWebApiModelsUtilitiesSystemInfo, SystemGetVersion2833248CErrorBody]`
- **Error**: `SystemGetVersion2833248CErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUtilitiesSystemInfo` | `act/models/act_web_api_models_utilities_system_info.py` |
| `SystemGetVersion2833248CErrorBody` | `act/errors/system_get_version2833248_c_error.py` |

