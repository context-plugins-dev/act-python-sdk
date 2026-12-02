<!-- Generated file — do not edit; regenerated with the SDK. -->

# Geographics — operations

Accessor: `client.geographics` · Source: `act/apis/geographics.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.geographics.geographics_delete_phone_mask_6_e1968_fc

- **Route**: `DELETE /api/geographics/phonenumber/masks/{id}`
- **Signature**: `def geographics_delete_phone_mask_6_e1968_fc(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GeographicsDeletePhoneMask6E1968FcErrorBody]`
- **Error**: `GeographicsDeletePhoneMask6E1968FcErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `GeographicsDeletePhoneMask6E1968FcErrorBody` | `act/errors/geographics_delete_phone_mask6_e1968_fc_error.py` |

### client.geographics.geographics_get_contact_geolocations_88_fa78_ba

- **Route**: `GET /api/geographics/contact-geolocation`
- **Signature**: `def geographics_get_contact_geolocations_88_fa78_ba(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsGeographicsContactCountByLocation]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsGeographicsContactCountByLocation], GeographicsGetContactGeolocations88Fa78BaErrorBody]`
- **Error**: `GeographicsGetContactGeolocations88Fa78BaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsGeographicsContactCountByLocation` | `act/models/act_web_api_models_geographics_contact_count_by_location.py` |
| `GeographicsGetContactGeolocations88Fa78BaErrorBody` | `act/errors/geographics_get_contact_geolocations88_fa78_ba_error.py` |

### client.geographics.geographics_get_countries_36346831

- **Route**: `GET /api/geographics/phonenumber/countries`
- **Signature**: `def geographics_get_countries_36346831(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsGeographicsCountry]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsGeographicsCountry], GeographicsGetCountries36346831ErrorBody]`
- **Error**: `GeographicsGetCountries36346831ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsGeographicsCountry` | `act/models/act_web_api_models_geographics_country.py` |
| `GeographicsGetCountries36346831ErrorBody` | `act/errors/geographics_get_countries36346831_error.py` |

### client.geographics.geographics_get_phone_formats_df3_dde31

- **Route**: `GET /api/geographics/phonenumber/masks`
- **Signature**: `def geographics_get_phone_formats_df3_dde31(*, refresh: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `refresh` — query
- **Returns (parsed)**: `list[ActWebApiModelsGeographicsMask]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsGeographicsMask], GeographicsGetPhoneFormatsDf3Dde31ErrorBody]`
- **Error**: `GeographicsGetPhoneFormatsDf3Dde31ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsGeographicsMask` | `act/models/act_web_api_models_geographics_mask.py` |
| `GeographicsGetPhoneFormatsDf3Dde31ErrorBody` | `act/errors/geographics_get_phone_formats_df3_dde31_error.py` |

### client.geographics.geographics_put_default_phone_mask_b645_f864

- **Route**: `PUT /api/geographics/phonenumber/default-masks/{id}`
- **Signature**: `def geographics_put_default_phone_mask_b645_f864(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsGeographicsMask`
- **Returns (raw)**: `ApiResult[ActWebApiModelsGeographicsMask, GeographicsPutDefaultPhoneMaskB645F864ErrorBody]`
- **Error**: `GeographicsPutDefaultPhoneMaskB645F864ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsGeographicsMask` | `act/models/act_web_api_models_geographics_mask.py` |
| `GeographicsPutDefaultPhoneMaskB645F864ErrorBody` | `act/errors/geographics_put_default_phone_mask_b645_f864_error.py` |

