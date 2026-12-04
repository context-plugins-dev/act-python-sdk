<!-- Generated file — do not edit; regenerated with the SDK. -->

# Configurations — operations

Accessor: `client.configurations` · Source: `act/apis/configurations.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.configurations.configurations_delete_analytic_configuration_insight_view_definitions_49_fef34_f

- **Route**: `DELETE /api/analytics/definitions/insight-views`
- **Signature**: `def configurations_delete_analytic_configuration_insight_view_definitions_49_fef34_f(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ConfigurationsDeleteAnalyticConfigurationInsightViewDefinitions49Fef34FErrorBody]`
- **Error**: `ConfigurationsDeleteAnalyticConfigurationInsightViewDefinitions49Fef34FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ConfigurationsDeleteAnalyticConfigurationInsightViewDefinitions49Fef34FErrorBody` | `act/errors/configurations_delete_analytic_configuration_insight_view_definitions49_fef34_f_error.py` |

### client.configurations.configurations_delete_analytic_configuration_my_act_view_definitions_09_b0834_e

- **Route**: `DELETE /api/analytics/definitions/myact-views`
- **Signature**: `def configurations_delete_analytic_configuration_my_act_view_definitions_09_b0834_e(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ConfigurationsDeleteAnalyticConfigurationMyActViewDefinitions09B0834EErrorBody]`
- **Error**: `ConfigurationsDeleteAnalyticConfigurationMyActViewDefinitions09B0834EErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ConfigurationsDeleteAnalyticConfigurationMyActViewDefinitions09B0834EErrorBody` | `act/errors/configurations_delete_analytic_configuration_my_act_view_definitions09_b0834_e_error.py` |

### client.configurations.configurations_get_analytic_configuration_insight_view_definitions_393_bfedd

- **Route**: `GET /api/analytics/definitions/insight-views`
- **Signature**: `def configurations_get_analytic_configuration_insight_view_definitions_393_bfedd(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsConfigurationConfigurationDefinition`
- **Returns (raw)**: `ApiResult[ActWebApiModelsConfigurationConfigurationDefinition, ConfigurationsGetAnalyticConfigurationInsightViewDefinitions393BfeddErrorBody]`
- **Error**: `ConfigurationsGetAnalyticConfigurationInsightViewDefinitions393BfeddErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsConfigurationConfigurationDefinition` | `act/models/act_web_api_models_configuration_configuration_definition.py` |
| `ConfigurationsGetAnalyticConfigurationInsightViewDefinitions393BfeddErrorBody` | `act/errors/configurations_get_analytic_configuration_insight_view_definitions393_bfedd_error.py` |

### client.configurations.configurations_get_analytic_configuration_kpi_view_definitions_8_c0032_c7

- **Route**: `GET /api/analytics/definitions/kpi-views/{name}`
- **Signature**: `def configurations_get_analytic_configuration_kpi_view_definitions_8_c0032_c7(name: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path
- **Returns (parsed)**: `ActWebApiModelsConfigurationConfigurationDefinition`
- **Returns (raw)**: `ApiResult[ActWebApiModelsConfigurationConfigurationDefinition, ConfigurationsGetAnalyticConfigurationKpiViewDefinitions8C0032C7ErrorBody]`
- **Error**: `ConfigurationsGetAnalyticConfigurationKpiViewDefinitions8C0032C7ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsConfigurationConfigurationDefinition` | `act/models/act_web_api_models_configuration_configuration_definition.py` |
| `ConfigurationsGetAnalyticConfigurationKpiViewDefinitions8C0032C7ErrorBody` | `act/errors/configurations_get_analytic_configuration_kpi_view_definitions8_c0032_c7_error.py` |

### client.configurations.configurations_get_analytic_configuration_my_act_view_definitions_64469_cb9

- **Route**: `GET /api/analytics/definitions/myact-views`
- **Signature**: `def configurations_get_analytic_configuration_my_act_view_definitions_64469_cb9(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsConfigurationConfigurationDefinition`
- **Returns (raw)**: `ApiResult[ActWebApiModelsConfigurationConfigurationDefinition, ConfigurationsGetAnalyticConfigurationMyActViewDefinitions64469Cb9ErrorBody]`
- **Error**: `ConfigurationsGetAnalyticConfigurationMyActViewDefinitions64469Cb9ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsConfigurationConfigurationDefinition` | `act/models/act_web_api_models_configuration_configuration_definition.py` |
| `ConfigurationsGetAnalyticConfigurationMyActViewDefinitions64469Cb9ErrorBody` | `act/errors/configurations_get_analytic_configuration_my_act_view_definitions64469_cb9_error.py` |

### client.configurations.configurations_get_analytic_configuration_opportunity_pipeline_view_settings_6_aeeaaa0

- **Route**: `GET /api/analytics/settings/opportunity-pipeline`
- **Signature**: `def configurations_get_analytic_configuration_opportunity_pipeline_view_settings_6_aeeaaa0(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsUsersOpportunityPipelineViewSettings`
- **Returns (raw)**: `ApiResult[ActWebApiModelsUsersOpportunityPipelineViewSettings, ConfigurationsGetAnalyticConfigurationOpportunityPipelineViewSettings6Aeeaaa0ErrorBody]`
- **Error**: `ConfigurationsGetAnalyticConfigurationOpportunityPipelineViewSettings6Aeeaaa0ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersOpportunityPipelineViewSettings` | `act/models/act_web_api_models_users_opportunity_pipeline_view_settings.py` |
| `ConfigurationsGetAnalyticConfigurationOpportunityPipelineViewSettings6Aeeaaa0ErrorBody` | `act/errors/configurations_get_analytic_configuration_opportunity_pipeline_view_settings6_aeeaaa0_error.py` |

### client.configurations.configurations_put_analytic_configuration_insight_view_definitions_d6450485

- **Route**: `PUT /api/analytics/definitions/insight-views`
- **Signature**: `def configurations_put_analytic_configuration_insight_view_definitions_d6450485(*, user_id: str | None = None, definition: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `user_id` — form field `userId` · `definition` — form field
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ConfigurationsPutAnalyticConfigurationInsightViewDefinitionsD6450485ErrorBody]`
- **Error**: `ConfigurationsPutAnalyticConfigurationInsightViewDefinitionsD6450485ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ConfigurationsPutAnalyticConfigurationInsightViewDefinitionsD6450485ErrorBody` | `act/errors/configurations_put_analytic_configuration_insight_view_definitions_d6450485_error.py` |

### client.configurations.configurations_put_analytic_configuration_kpi_view_definitions_7_f2_f92_d8

- **Route**: `PUT /api/analytics/definitions/kpi-views/{name}`
- **Signature**: `def configurations_put_analytic_configuration_kpi_view_definitions_7_f2_f92_d8(name: str, *, user_id: str | None = None, definition: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `name`
- **Params**: `name` — path · `user_id` — form field `userId` · `definition` — form field
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ConfigurationsPutAnalyticConfigurationKpiViewDefinitions7F2F92D8ErrorBody]`
- **Error**: `ConfigurationsPutAnalyticConfigurationKpiViewDefinitions7F2F92D8ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ConfigurationsPutAnalyticConfigurationKpiViewDefinitions7F2F92D8ErrorBody` | `act/errors/configurations_put_analytic_configuration_kpi_view_definitions7_f2_f92_d8_error.py` |

### client.configurations.configurations_put_analytic_configuration_my_act_view_definitions_63_cd19_dc

- **Route**: `PUT /api/analytics/definitions/myact-views`
- **Signature**: `def configurations_put_analytic_configuration_my_act_view_definitions_63_cd19_dc(*, user_id: str | None = None, definition: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `user_id` — form field `userId` · `definition` — form field
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ConfigurationsPutAnalyticConfigurationMyActViewDefinitions63Cd19DcErrorBody]`
- **Error**: `ConfigurationsPutAnalyticConfigurationMyActViewDefinitions63Cd19DcErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ConfigurationsPutAnalyticConfigurationMyActViewDefinitions63Cd19DcErrorBody` | `act/errors/configurations_put_analytic_configuration_my_act_view_definitions63_cd19_dc_error.py` |

### client.configurations.configurations_put_analytic_configuration_opportunity_pipeline_view_settings_6_b0_fe79_a

- **Route**: `PUT /api/analytics/settings/opportunity-pipeline`
- **Signature**: `def configurations_put_analytic_configuration_opportunity_pipeline_view_settings_6_b0_fe79_a(*, user_id: str | None = None, settings_definition: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `user_id` — form field `userId` · `settings_definition` — form field `settingsDefinition`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ConfigurationsPutAnalyticConfigurationOpportunityPipelineViewSettings6B0Fe79AErrorBody]`
- **Error**: `ConfigurationsPutAnalyticConfigurationOpportunityPipelineViewSettings6B0Fe79AErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ConfigurationsPutAnalyticConfigurationOpportunityPipelineViewSettings6B0Fe79AErrorBody` | `act/errors/configurations_put_analytic_configuration_opportunity_pipeline_view_settings6_b0_fe79_a_error.py` |

