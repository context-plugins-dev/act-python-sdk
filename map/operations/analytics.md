<!-- Generated file — do not edit; regenerated with the SDK. -->

# Analytics — operations

Accessor: `client.analytics` · Source: `act/apis/analytics.py` · 29 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.analytics.analytics_get_activity_by_user_details_703_ca4_fb

- **Route**: `GET /api/activities/analytics/activity-by-user-details`
- **Signature**: `def analytics_get_activity_by_user_details_703_ca4_fb(start: RFC3339DateTime, end: RFC3339DateTime, type_ids: list[str], user_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start`, `end`, `type_ids`, `user_id`
- **Params**: `start` — query · `end` — query · `type_ids` — query `typeIds` · `user_id` — query `userId`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsUserActivityDetail]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsUserActivityDetail], AnalyticsGetActivityByUserDetails703Ca4FbErrorBody]`
- **Error**: `AnalyticsGetActivityByUserDetails703Ca4FbErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsUserActivityDetail` | `act/models/act_web_api_models_analytics_user_activity_detail.py` |
| `AnalyticsGetActivityByUserDetails703Ca4FbErrorBody` | `act/errors/analytics_get_activity_by_user_details703_ca4_fb_error.py` |

### client.analytics.analytics_get_activity_by_user_ee78_d56_b

- **Route**: `GET /api/activities/analytics/activity-by-user`
- **Signature**: `def analytics_get_activity_by_user_ee78_d56_b(start: RFC3339DateTime, end: RFC3339DateTime, *, type_ids: list[str] | None = None, user_ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start`, `end`
- **Params**: `start` — query · `end` — query · `type_ids` — query `typeIds` · `user_ids` — query `userIds`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsUserActivityCount]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsUserActivityCount], AnalyticsGetActivityByUserEe78D56BErrorBody]`
- **Error**: `AnalyticsGetActivityByUserEe78D56BErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsUserActivityCount` | `act/models/act_web_api_models_analytics_user_activity_count.py` |
| `AnalyticsGetActivityByUserEe78D56BErrorBody` | `act/errors/analytics_get_activity_by_user_ee78_d56_b_error.py` |

### client.analytics.analytics_get_campaign_lead_info_e08_ec92_c

- **Route**: `GET /api/emarketing/analytics/campaign-lead-info`
- **Signature**: `def analytics_get_campaign_lead_info_e08_ec92_c(start: RFC3339DateTime, end: RFC3339DateTime, *, statuses: list[str] | None = None, user_ids: list[str] | None = None, campaign_ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start`, `end`
- **Params**: `start` — query · `end` — query · `statuses` — query · `user_ids` — query `userIds` · `campaign_ids` — query `campaignIds`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsCampaignLeadInfo]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsCampaignLeadInfo], AnalyticsGetCampaignLeadInfoE08Ec92CErrorBody]`
- **Error**: `AnalyticsGetCampaignLeadInfoE08Ec92CErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsCampaignLeadInfo` | `act/models/act_web_api_models_analytics_campaign_lead_info.py` |
| `AnalyticsGetCampaignLeadInfoE08Ec92CErrorBody` | `act/errors/analytics_get_campaign_lead_info_e08_ec92_c_error.py` |

### client.analytics.analytics_get_campaign_leads_417_af467

- **Route**: `GET /api/emarketing/analytics/campaign-leads`
- **Signature**: `def analytics_get_campaign_leads_417_af467(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsMarketingLead]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsMarketingLead], AnalyticsGetCampaignLeads417Af467ErrorBody]`
- **Error**: `AnalyticsGetCampaignLeads417Af467ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsMarketingLead` | `act/models/act_web_api_models_analytics_marketing_lead.py` |
| `AnalyticsGetCampaignLeads417Af467ErrorBody` | `act/errors/analytics_get_campaign_leads417_af467_error.py` |

### client.analytics.analytics_get_campaign_results_0_f89_cfc0

- **Route**: `GET /api/emarketing/analytics/campaign-results`
- **Signature**: `def analytics_get_campaign_results_0_f89_cfc0(start: RFC3339DateTime, end: RFC3339DateTime, *, campaign_ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start`, `end`
- **Params**: `start` — query · `end` — query · `campaign_ids` — query `campaignIds`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsCampaignResult]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsCampaignResult], AnalyticsGetCampaignResults0F89Cfc0ErrorBody]`
- **Error**: `AnalyticsGetCampaignResults0F89Cfc0ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsCampaignResult` | `act/models/act_web_api_models_analytics_campaign_result.py` |
| `AnalyticsGetCampaignResults0F89Cfc0ErrorBody` | `act/errors/analytics_get_campaign_results0_f89_cfc0_error.py` |

### client.analytics.analytics_get_campaign_sent_4_b94_d20_e

- **Route**: `GET /api/emarketing/analytics/campaign-sent`
- **Signature**: `def analytics_get_campaign_sent_4_b94_d20_e(start: RFC3339DateTime, end: RFC3339DateTime, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start`, `end`
- **Params**: `start` — query · `end` — query
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsCampaignInfo]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsCampaignInfo], AnalyticsGetCampaignSent4B94D20EErrorBody]`
- **Error**: `AnalyticsGetCampaignSent4B94D20EErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsCampaignInfo` | `act/models/act_web_api_models_analytics_campaign_info.py` |
| `AnalyticsGetCampaignSent4B94D20EErrorBody` | `act/errors/analytics_get_campaign_sent4_b94_d20_e_error.py` |

### client.analytics.analytics_get_custom_data_details_ae15_b56_b

- **Route**: `GET /api/{entityname}/analytics/query-details`
- **Signature**: `def analytics_get_custom_data_details_ae15_b56_b(entityname: str, field: str, field_value: str, *, start: RFC3339DateTime | None = None, end: RFC3339DateTime | None = None, date_type: int | None = None, value_type: int | None = None, probability_value: int | None = None, probability_operation: str | None = None, amount_value: float | None = None, amount_operation: str | None = None, omit_private: bool | None = None, type_ids: list[str] | None = None, user_ids: list[str] | None = None, stage_ids: list[str] | None = None, pick_list_item_ids: list[str] | None = None, statuses: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `entityname`, `field`, `field_value`
- **Params**: `entityname` — path · `field` — query · `field_value` — query `fieldValue` · `start` — query · `end` — query · `date_type` — query `dateType` · `value_type` — query `valueType` · `probability_value` — query `probabilityValue` · `probability_operation` — query `probabilityOperation` · `amount_value` — query `amountValue` · `amount_operation` — query `amountOperation` · `omit_private` — query `omitPrivate` · `type_ids` — query `typeIds` · `user_ids` — query `userIds` · `stage_ids` — query `stageIds` · `pick_list_item_ids` — query `pickListItemIds` · `statuses` — query
- **Returns (parsed)**: `ActWebApiModelsAnalyticsCustomData`
- **Returns (raw)**: `ApiResult[ActWebApiModelsAnalyticsCustomData, AnalyticsGetCustomDataDetailsAe15B56BErrorBody]`
- **Error**: `AnalyticsGetCustomDataDetailsAe15B56BErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsCustomData` | `act/models/act_web_api_models_analytics_custom_data.py` |
| `AnalyticsGetCustomDataDetailsAe15B56BErrorBody` | `act/errors/analytics_get_custom_data_details_ae15_b56_b_error.py` |

### client.analytics.analytics_get_custom_data_b83_cb8_c8

- **Route**: `GET /api/{entityname}/analytics/query`
- **Signature**: `def analytics_get_custom_data_b83_cb8_c8(entityname: str, field: str, operation: str, *, start: RFC3339DateTime | None = None, end: RFC3339DateTime | None = None, date_type: int | None = None, value_type: int | None = None, probability_value: int | None = None, probability_operation: str | None = None, amount_value: float | None = None, amount_operation: str | None = None, omit_private: bool | None = None, type_ids: list[str] | None = None, user_ids: list[str] | None = None, stage_ids: list[str] | None = None, pick_list_item_ids: list[str] | None = None, statuses: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `entityname`, `field`, `operation`
- **Params**: `entityname` — path · `field` — query · `operation` — query · `start` — query · `end` — query · `date_type` — query `dateType` · `value_type` — query `valueType` · `probability_value` — query `probabilityValue` · `probability_operation` — query `probabilityOperation` · `amount_value` — query `amountValue` · `amount_operation` — query `amountOperation` · `omit_private` — query `omitPrivate` · `type_ids` — query `typeIds` · `user_ids` — query `userIds` · `stage_ids` — query `stageIds` · `pick_list_item_ids` — query `pickListItemIds` · `statuses` — query
- **Returns (parsed)**: `ActWebApiModelsAnalyticsCustomData`
- **Returns (raw)**: `ApiResult[ActWebApiModelsAnalyticsCustomData, AnalyticsGetCustomDataB83Cb8C8ErrorBody]`
- **Error**: `AnalyticsGetCustomDataB83Cb8C8ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsCustomData` | `act/models/act_web_api_models_analytics_custom_data.py` |
| `AnalyticsGetCustomDataB83Cb8C8ErrorBody` | `act/errors/analytics_get_custom_data_b83_cb8_c8_error.py` |

### client.analytics.analytics_get_emarketing_history_1_fecbf61

- **Route**: `GET /api/emarketing/analytics/history`
- **Signature**: `def analytics_get_emarketing_history_1_fecbf61(start: RFC3339DateTime, end: RFC3339DateTime, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start`, `end`
- **Params**: `start` — query · `end` — query
- **Returns (parsed)**: `ActWebApiModelsAnalyticsEmarketingHistory`
- **Returns (raw)**: `ApiResult[ActWebApiModelsAnalyticsEmarketingHistory, AnalyticsGetEmarketingHistory1Fecbf61ErrorBody]`
- **Error**: `AnalyticsGetEmarketingHistory1Fecbf61ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsEmarketingHistory` | `act/models/act_web_api_models_analytics_emarketing_history.py` |
| `AnalyticsGetEmarketingHistory1Fecbf61ErrorBody` | `act/errors/analytics_get_emarketing_history1_fecbf61_error.py` |

### client.analytics.analytics_get_kpi_data_4_dfff7_fb

- **Route**: `GET /api/analytics/kpi`
- **Signature**: `def analytics_get_kpi_data_4_dfff7_fb(group_name: str, *, start: RFC3339DateTime | None = None, end: RFC3339DateTime | None = None, date_type: int | None = None, value_type: int | None = None, probability_value: int | None = None, probability_operation: str | None = None, amount_value: float | None = None, amount_operation: str | None = None, omit_private: bool | None = None, type_ids: list[str] | None = None, user_ids: list[str] | None = None, stage_ids: list[str] | None = None, pick_list_item_ids: list[str] | None = None, statuses: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_name`
- **Params**: `group_name` — query `groupName` · `start` — query · `end` — query · `date_type` — query `dateType` · `value_type` — query `valueType` · `probability_value` — query `probabilityValue` · `probability_operation` — query `probabilityOperation` · `amount_value` — query `amountValue` · `amount_operation` — query `amountOperation` · `omit_private` — query `omitPrivate` · `type_ids` — query `typeIds` · `user_ids` — query `userIds` · `stage_ids` — query `stageIds` · `pick_list_item_ids` — query `pickListItemIds` · `statuses` — query
- **Returns (parsed)**: `ActWebApiModelsAnalyticsKpiData`
- **Returns (raw)**: `ApiResult[ActWebApiModelsAnalyticsKpiData, AnalyticsGetKpiData4Dfff7FbErrorBody]`
- **Error**: `AnalyticsGetKpiData4Dfff7FbErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsKpiData` | `act/models/act_web_api_models_analytics_kpi_data.py` |
| `AnalyticsGetKpiData4Dfff7FbErrorBody` | `act/errors/analytics_get_kpi_data4_dfff7_fb_error.py` |

### client.analytics.analytics_get_limited_task_list_activities_65_ecb9_f3

- **Route**: `GET /api/activities/analytics/task-list`
- **Signature**: `def analytics_get_limited_task_list_activities_65_ecb9_f3(start: RFC3339DateTime, end: RFC3339DateTime, *, max_: int | None = None, type_ids: list[str] | None = None, priority_ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start`, `end`
- **Params**: `start` — query · `end` — query · `max_` — query `max` · `type_ids` — query `typeIds` · `priority_ids` — query `priorityIds`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsTaskListActivity]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsTaskListActivity], AnalyticsGetLimitedTaskListActivities65Ecb9F3ErrorBody]`
- **Error**: `AnalyticsGetLimitedTaskListActivities65Ecb9F3ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsTaskListActivity` | `act/models/act_web_api_models_analytics_task_list_activity.py` |
| `AnalyticsGetLimitedTaskListActivities65Ecb9F3ErrorBody` | `act/errors/analytics_get_limited_task_list_activities65_ecb9_f3_error.py` |

### client.analytics.analytics_get_opportunity_actual_versus_predicted_revenue_3_dbfebce

- **Route**: `GET /api/opportunity/analytics/revenue/actual-predicted`
- **Signature**: `def analytics_get_opportunity_actual_versus_predicted_revenue_3_dbfebce(*, args_interval: ArgsIntervalOrStr | None = None, args_start: RFC3339DateTime | None = None, args_end: RFC3339DateTime | None = None, args_fiscal_year_start: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `args_interval` — query `args.interval` · `args_start` — query `args.start` · `args_end` — query `args.end` · `args_fiscal_year_start` — query `args.fiscalYearStart`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsPeriodicActualAndPredictedRevenue]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsPeriodicActualAndPredictedRevenue], AnalyticsGetOpportunityActualVersusPredictedRevenue3DbfebceErrorBody]`
- **Error**: `AnalyticsGetOpportunityActualVersusPredictedRevenue3DbfebceErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ArgsIntervalOrStr` | `act/models/enums/args_interval.py` |
| `ActWebApiModelsAnalyticsPeriodicActualAndPredictedRevenue` | `act/models/act_web_api_models_analytics_periodic_actual_and_predicted_revenue.py` |
| `AnalyticsGetOpportunityActualVersusPredictedRevenue3DbfebceErrorBody` | `act/errors/analytics_get_opportunity_actual_versus_predicted_revenue3_dbfebce_error.py` |

### client.analytics.analytics_get_opportunity_average_time_in_stage_dcae7_dc3

- **Route**: `GET /api/opportunity/analytics/stage-time`
- **Signature**: `def analytics_get_opportunity_average_time_in_stage_dcae7_dc3(start: RFC3339DateTime, end: RFC3339DateTime, *, stage_ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start`, `end`
- **Params**: `start` — query · `end` — query · `stage_ids` — query `stageIds`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsTimeInStage]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsTimeInStage], AnalyticsGetOpportunityAverageTimeInStageDcae7Dc3ErrorBody]`
- **Error**: `AnalyticsGetOpportunityAverageTimeInStageDcae7Dc3ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsTimeInStage` | `act/models/act_web_api_models_analytics_time_in_stage.py` |
| `AnalyticsGetOpportunityAverageTimeInStageDcae7Dc3ErrorBody` | `act/errors/analytics_get_opportunity_average_time_in_stage_dcae7_dc3_error.py` |

### client.analytics.analytics_get_opportunity_close_reason_count_abe6_c32_d

- **Route**: `GET /api/opportunity/analytics/revenue/close-reason`
- **Signature**: `def analytics_get_opportunity_close_reason_count_abe6_c32_d(start: RFC3339DateTime, end: RFC3339DateTime, status: StatusOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start`, `end`, `status`
- **Params**: `start` — query · `end` — query · `status` — query
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsCloseReasonCount]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsCloseReasonCount], AnalyticsGetOpportunityCloseReasonCountAbe6C32DErrorBody]`
- **Error**: `AnalyticsGetOpportunityCloseReasonCountAbe6C32DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `StatusOrStr` | `act/models/enums/status.py` |
| `ActWebApiModelsAnalyticsCloseReasonCount` | `act/models/act_web_api_models_analytics_close_reason_count.py` |
| `AnalyticsGetOpportunityCloseReasonCountAbe6C32DErrorBody` | `act/errors/analytics_get_opportunity_close_reason_count_abe6_c32_d_error.py` |

### client.analytics.analytics_get_opportunity_close_reason_details_6_bba1207

- **Route**: `GET /api/opportunity/analytics/revenue/close-reason-details`
- **Signature**: `def analytics_get_opportunity_close_reason_details_6_bba1207(start: RFC3339DateTime, end: RFC3339DateTime, status: StatusOrStr, close_reason: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start`, `end`, `status`, `close_reason`
- **Params**: `start` — query · `end` — query · `status` — query · `close_reason` — query `closeReason`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsCloseReasonDetails]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsCloseReasonDetails], AnalyticsGetOpportunityCloseReasonDetails6Bba1207ErrorBody]`
- **Error**: `AnalyticsGetOpportunityCloseReasonDetails6Bba1207ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `StatusOrStr` | `act/models/enums/status.py` |
| `ActWebApiModelsAnalyticsCloseReasonDetails` | `act/models/act_web_api_models_analytics_close_reason_details.py` |
| `AnalyticsGetOpportunityCloseReasonDetails6Bba1207ErrorBody` | `act/errors/analytics_get_opportunity_close_reason_details6_bba1207_error.py` |

### client.analytics.analytics_get_opportunity_count_by_stages_cd8840_ae

- **Route**: `GET /api/stages/analytics/opportunity-count`
- **Signature**: `def analytics_get_opportunity_count_by_stages_cd8840_ae(*, start: RFC3339DateTime | None = None, end: RFC3339DateTime | None = None, date_type: int | None = None, value_type: int | None = None, probability_value: int | None = None, probability_operation: str | None = None, amount_value: float | None = None, amount_operation: str | None = None, omit_private: bool | None = None, type_ids: list[str] | None = None, user_ids: list[str] | None = None, stage_ids: list[str] | None = None, pick_list_item_ids: list[str] | None = None, statuses: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `start` — query · `end` — query · `date_type` — query `dateType` · `value_type` — query `valueType` · `probability_value` — query `probabilityValue` · `probability_operation` — query `probabilityOperation` · `amount_value` — query `amountValue` · `amount_operation` — query `amountOperation` · `omit_private` — query `omitPrivate` · `type_ids` — query `typeIds` · `user_ids` — query `userIds` · `stage_ids` — query `stageIds` · `pick_list_item_ids` — query `pickListItemIds` · `statuses` — query
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsOpportunityStageCount]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsOpportunityStageCount], AnalyticsGetOpportunityCountByStagesCd8840AeErrorBody]`
- **Error**: `AnalyticsGetOpportunityCountByStagesCd8840AeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsOpportunityStageCount` | `act/models/act_web_api_models_analytics_opportunity_stage_count.py` |
| `AnalyticsGetOpportunityCountByStagesCd8840AeErrorBody` | `act/errors/analytics_get_opportunity_count_by_stages_cd8840_ae_error.py` |

### client.analytics.analytics_get_opportunity_forecast_by_product_details_e8_be0_dd8

- **Route**: `GET /api/opportunity/analytics/revenue/forecast-by-product-details`
- **Signature**: `def analytics_get_opportunity_forecast_by_product_details_e8_be0_dd8(product_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `product_id`
- **Params**: `product_id` — query `productId`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsForecastByProductDetail]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsForecastByProductDetail], AnalyticsGetOpportunityForecastByProductDetailsE8Be0Dd8ErrorBody]`
- **Error**: `AnalyticsGetOpportunityForecastByProductDetailsE8Be0Dd8ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsForecastByProductDetail` | `act/models/act_web_api_models_analytics_forecast_by_product_detail.py` |
| `AnalyticsGetOpportunityForecastByProductDetailsE8Be0Dd8ErrorBody` | `act/errors/analytics_get_opportunity_forecast_by_product_details_e8_be0_dd8_error.py` |

### client.analytics.analytics_get_opportunity_forecast_by_product_6_a5_f800_e

- **Route**: `GET /api/opportunity/analytics/revenue/forecast-by-product`
- **Signature**: `def analytics_get_opportunity_forecast_by_product_6_a5_f800_e(*, product_ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `product_ids` — query `productIds`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsForecastByProduct]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsForecastByProduct], AnalyticsGetOpportunityForecastByProduct6A5F800EErrorBody]`
- **Error**: `AnalyticsGetOpportunityForecastByProduct6A5F800EErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsForecastByProduct` | `act/models/act_web_api_models_analytics_forecast_by_product.py` |
| `AnalyticsGetOpportunityForecastByProduct6A5F800EErrorBody` | `act/errors/analytics_get_opportunity_forecast_by_product6_a5_f800_e_error.py` |

### client.analytics.analytics_get_opportunity_forecast_by_rep_details_987464_ae

- **Route**: `GET /api/opportunity/analytics/revenue/forecast-by-rep-details`
- **Signature**: `def analytics_get_opportunity_forecast_by_rep_details_987464_ae(user_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`
- **Params**: `user_id` — query `userId`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsForecastByRepDetail]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsForecastByRepDetail], AnalyticsGetOpportunityForecastByRepDetails987464AeErrorBody]`
- **Error**: `AnalyticsGetOpportunityForecastByRepDetails987464AeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsForecastByRepDetail` | `act/models/act_web_api_models_analytics_forecast_by_rep_detail.py` |
| `AnalyticsGetOpportunityForecastByRepDetails987464AeErrorBody` | `act/errors/analytics_get_opportunity_forecast_by_rep_details987464_ae_error.py` |

### client.analytics.analytics_get_opportunity_forecast_by_rep_f4797_d7_a

- **Route**: `GET /api/opportunity/analytics/revenue/forecast-by-rep`
- **Signature**: `def analytics_get_opportunity_forecast_by_rep_f4797_d7_a(*, user_ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `user_ids` — query `userIds`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsForecastByRep]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsForecastByRep], AnalyticsGetOpportunityForecastByRepF4797D7AErrorBody]`
- **Error**: `AnalyticsGetOpportunityForecastByRepF4797D7AErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsForecastByRep` | `act/models/act_web_api_models_analytics_forecast_by_rep.py` |
| `AnalyticsGetOpportunityForecastByRepF4797D7AErrorBody` | `act/errors/analytics_get_opportunity_forecast_by_rep_f4797_d7_a_error.py` |

### client.analytics.analytics_get_opportunity_in_pipeline_139_fd0_c7

- **Route**: `POST /api/opportunities/analytics/pipelines`
- **Signature**: `def analytics_get_opportunity_in_pipeline_139_fd0_c7(*, start: RFC3339DateTime | None = None, end: RFC3339DateTime | None = None, date_type: int | None = None, value_type: int | None = None, probability_value: int | None = None, probability_operation: str | None = None, amount_value: float | None = None, amount_operation: str | None = None, omit_private: bool | None = None, type_ids: list[str] | None = None, user_ids: list[str] | None = None, stage_ids: list[str] | None = None, pick_list_item_ids: list[str] | None = None, statuses: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `start` — form field · `end` — form field · `date_type` — form field `dateType` · `value_type` — form field `valueType` · `probability_value` — form field `probabilityValue` · `probability_operation` — form field `probabilityOperation` · `amount_value` — form field `amountValue` · `amount_operation` — form field `amountOperation` · `omit_private` — form field `omitPrivate` · `type_ids` — form field `typeIds` · `user_ids` — form field `userIds` · `stage_ids` — form field `stageIds` · `pick_list_item_ids` — form field `pickListItemIds` · `statuses` — form field
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsPipelineOpportunity]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsPipelineOpportunity], AnalyticsGetOpportunityInPipeline139Fd0C7ErrorBody]`
- **Error**: `AnalyticsGetOpportunityInPipeline139Fd0C7ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsPipelineOpportunity` | `act/models/act_web_api_models_analytics_pipeline_opportunity.py` |
| `AnalyticsGetOpportunityInPipeline139Fd0C7ErrorBody` | `act/errors/analytics_get_opportunity_in_pipeline139_fd0_c7_error.py` |

### client.analytics.analytics_get_opportunity_in_pipeline_28599_da0

- **Route**: `GET /api/opportunities/analytics/pipeline`
- **Signature**: `def analytics_get_opportunity_in_pipeline_28599_da0(*, start: RFC3339DateTime | None = None, end: RFC3339DateTime | None = None, date_type: int | None = None, value_type: int | None = None, probability_value: int | None = None, probability_operation: str | None = None, amount_value: float | None = None, amount_operation: str | None = None, omit_private: bool | None = None, type_ids: list[str] | None = None, user_ids: list[str] | None = None, stage_ids: list[str] | None = None, pick_list_item_ids: list[str] | None = None, statuses: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `start` — query · `end` — query · `date_type` — query `dateType` · `value_type` — query `valueType` · `probability_value` — query `probabilityValue` · `probability_operation` — query `probabilityOperation` · `amount_value` — query `amountValue` · `amount_operation` — query `amountOperation` · `omit_private` — query `omitPrivate` · `type_ids` — query `typeIds` · `user_ids` — query `userIds` · `stage_ids` — query `stageIds` · `pick_list_item_ids` — query `pickListItemIds` · `statuses` — query
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsPipelineOpportunity]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsPipelineOpportunity], AnalyticsGetOpportunityInPipeline28599Da0ErrorBody]`
- **Error**: `AnalyticsGetOpportunityInPipeline28599Da0ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsPipelineOpportunity` | `act/models/act_web_api_models_analytics_pipeline_opportunity.py` |
| `AnalyticsGetOpportunityInPipeline28599Da0ErrorBody` | `act/errors/analytics_get_opportunity_in_pipeline28599_da0_error.py` |

### client.analytics.analytics_get_opportunity_revenue_versus_cost_d5_aa80_a8

- **Route**: `GET /api/opportunity/analytics/revenue/cost`
- **Signature**: `def analytics_get_opportunity_revenue_versus_cost_d5_aa80_a8(*, product_ids: list[str] | None = None, args_interval: ArgsIntervalOrStr | None = None, args_start: RFC3339DateTime | None = None, args_end: RFC3339DateTime | None = None, args_fiscal_year_start: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `product_ids` — query `productIds` · `args_interval` — query `args.interval` · `args_start` — query `args.start` · `args_end` — query `args.end` · `args_fiscal_year_start` — query `args.fiscalYearStart`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsPeriodicRevenueAndCost]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsPeriodicRevenueAndCost], AnalyticsGetOpportunityRevenueVersusCostD5Aa80A8ErrorBody]`
- **Error**: `AnalyticsGetOpportunityRevenueVersusCostD5Aa80A8ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ArgsIntervalOrStr` | `act/models/enums/args_interval.py` |
| `ActWebApiModelsAnalyticsPeriodicRevenueAndCost` | `act/models/act_web_api_models_analytics_periodic_revenue_and_cost.py` |
| `AnalyticsGetOpportunityRevenueVersusCostD5Aa80A8ErrorBody` | `act/errors/analytics_get_opportunity_revenue_versus_cost_d5_aa80_a8_error.py` |

### client.analytics.analytics_get_opportunity_sales_by_product_details_89_ce77_dd

- **Route**: `GET /api/opportunity/analytics/revenue/sales-by-product-details`
- **Signature**: `def analytics_get_opportunity_sales_by_product_details_89_ce77_dd(start: RFC3339DateTime, end: RFC3339DateTime, product_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start`, `end`, `product_id`
- **Params**: `start` — query · `end` — query · `product_id` — query `productId`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsSalesByProductDetail]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsSalesByProductDetail], AnalyticsGetOpportunitySalesByProductDetails89Ce77DdErrorBody]`
- **Error**: `AnalyticsGetOpportunitySalesByProductDetails89Ce77DdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsSalesByProductDetail` | `act/models/act_web_api_models_analytics_sales_by_product_detail.py` |
| `AnalyticsGetOpportunitySalesByProductDetails89Ce77DdErrorBody` | `act/errors/analytics_get_opportunity_sales_by_product_details89_ce77_dd_error.py` |

### client.analytics.analytics_get_opportunity_sales_by_product_e254_ef71

- **Route**: `GET /api/opportunity/analytics/revenue/sales-by-product`
- **Signature**: `def analytics_get_opportunity_sales_by_product_e254_ef71(start: RFC3339DateTime, end: RFC3339DateTime, *, product_ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start`, `end`
- **Params**: `start` — query · `end` — query · `product_ids` — query `productIds`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsSalesByProduct]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsSalesByProduct], AnalyticsGetOpportunitySalesByProductE254Ef71ErrorBody]`
- **Error**: `AnalyticsGetOpportunitySalesByProductE254Ef71ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsSalesByProduct` | `act/models/act_web_api_models_analytics_sales_by_product.py` |
| `AnalyticsGetOpportunitySalesByProductE254Ef71ErrorBody` | `act/errors/analytics_get_opportunity_sales_by_product_e254_ef71_error.py` |

### client.analytics.analytics_get_opportunity_sales_by_rep_details_4_be7_ff32

- **Route**: `GET /api/opportunity/analytics/revenue/sales-by-rep-details`
- **Signature**: `def analytics_get_opportunity_sales_by_rep_details_4_be7_ff32(start: RFC3339DateTime, end: RFC3339DateTime, user_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start`, `end`, `user_id`
- **Params**: `start` — query · `end` — query · `user_id` — query `userId`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsSalesByRepDetail]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsSalesByRepDetail], AnalyticsGetOpportunitySalesByRepDetails4Be7Ff32ErrorBody]`
- **Error**: `AnalyticsGetOpportunitySalesByRepDetails4Be7Ff32ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsSalesByRepDetail` | `act/models/act_web_api_models_analytics_sales_by_rep_detail.py` |
| `AnalyticsGetOpportunitySalesByRepDetails4Be7Ff32ErrorBody` | `act/errors/analytics_get_opportunity_sales_by_rep_details4_be7_ff32_error.py` |

### client.analytics.analytics_get_opportunity_sales_by_rep_75_fc5215

- **Route**: `GET /api/opportunity/analytics/revenue/sales-by-rep`
- **Signature**: `def analytics_get_opportunity_sales_by_rep_75_fc5215(start: RFC3339DateTime, end: RFC3339DateTime, *, user_ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start`, `end`
- **Params**: `start` — query · `end` — query · `user_ids` — query `userIds`
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsSalesByRep]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsSalesByRep], AnalyticsGetOpportunitySalesByRep75Fc5215ErrorBody]`
- **Error**: `AnalyticsGetOpportunitySalesByRep75Fc5215ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsSalesByRep` | `act/models/act_web_api_models_analytics_sales_by_rep.py` |
| `AnalyticsGetOpportunitySalesByRep75Fc5215ErrorBody` | `act/errors/analytics_get_opportunity_sales_by_rep75_fc5215_error.py` |

### client.analytics.analytics_get_opportunity_won_versus_lost_797_c4_a7_f

- **Route**: `GET /api/opportunity/analytics/revenue/won-lost`
- **Signature**: `def analytics_get_opportunity_won_versus_lost_797_c4_a7_f(start: RFC3339DateTime, end: RFC3339DateTime, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `start`, `end`
- **Params**: `start` — query · `end` — query
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsWonLostMetrics]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsWonLostMetrics], AnalyticsGetOpportunityWonVersusLost797C4A7FErrorBody]`
- **Error**: `AnalyticsGetOpportunityWonVersusLost797C4A7FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsWonLostMetrics` | `act/models/act_web_api_models_analytics_won_lost_metrics.py` |
| `AnalyticsGetOpportunityWonVersusLost797C4A7FErrorBody` | `act/errors/analytics_get_opportunity_won_versus_lost797_c4_a7_f_error.py` |

### client.analytics.analytics_get_top_open_opportunities_19_fbf97_e

- **Route**: `GET /api/opportunities/analytics/top-open`
- **Signature**: `def analytics_get_top_open_opportunities_19_fbf97_e(*, start: RFC3339DateTime | None = None, end: RFC3339DateTime | None = None, date_type: int | None = None, value_type: int | None = None, probability_value: int | None = None, probability_operation: str | None = None, amount_value: float | None = None, amount_operation: str | None = None, omit_private: bool | None = None, max_: int | None = None, type_ids: list[str] | None = None, user_ids: list[str] | None = None, stage_ids: list[str] | None = None, pick_list_item_ids: list[str] | None = None, statuses: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `start` — query · `end` — query · `date_type` — query `dateType` · `value_type` — query `valueType` · `probability_value` — query `probabilityValue` · `probability_operation` — query `probabilityOperation` · `amount_value` — query `amountValue` · `amount_operation` — query `amountOperation` · `omit_private` — query `omitPrivate` · `max_` — query `max` · `type_ids` — query `typeIds` · `user_ids` — query `userIds` · `stage_ids` — query `stageIds` · `pick_list_item_ids` — query `pickListItemIds` · `statuses` — query
- **Returns (parsed)**: `list[ActWebApiModelsAnalyticsPipelineOpportunity]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsAnalyticsPipelineOpportunity], AnalyticsGetTopOpenOpportunities19Fbf97EErrorBody]`
- **Error**: `AnalyticsGetTopOpenOpportunities19Fbf97EErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsAnalyticsPipelineOpportunity` | `act/models/act_web_api_models_analytics_pipeline_opportunity.py` |
| `AnalyticsGetTopOpenOpportunities19Fbf97EErrorBody` | `act/errors/analytics_get_top_open_opportunities19_fbf97_e_error.py` |

