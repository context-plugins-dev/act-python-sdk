from __future__ import annotations

from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    async_json_decoder,
    form_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.analytics_get_activity_by_user_details703_ca4_fb_error import (
    AnalyticsGetActivityByUserDetails703Ca4FbErrorBody,
    analytics_get_activity_by_user_details703_ca4_fb_error_mapper,
)
from ..errors.analytics_get_activity_by_user_ee78_d56_b_error import (
    AnalyticsGetActivityByUserEe78D56BErrorBody,
    analytics_get_activity_by_user_ee78_d56_b_error_mapper,
)
from ..errors.analytics_get_campaign_lead_info_e08_ec92_c_error import (
    AnalyticsGetCampaignLeadInfoE08Ec92CErrorBody,
    analytics_get_campaign_lead_info_e08_ec92_c_error_mapper,
)
from ..errors.analytics_get_campaign_leads417_af467_error import (
    AnalyticsGetCampaignLeads417Af467ErrorBody,
    analytics_get_campaign_leads417_af467_error_mapper,
)
from ..errors.analytics_get_campaign_results0_f89_cfc0_error import (
    AnalyticsGetCampaignResults0F89Cfc0ErrorBody,
    analytics_get_campaign_results0_f89_cfc0_error_mapper,
)
from ..errors.analytics_get_campaign_sent4_b94_d20_e_error import (
    AnalyticsGetCampaignSent4B94D20EErrorBody,
    analytics_get_campaign_sent4_b94_d20_e_error_mapper,
)
from ..errors.analytics_get_custom_data_b83_cb8_c8_error import (
    AnalyticsGetCustomDataB83Cb8C8ErrorBody,
    analytics_get_custom_data_b83_cb8_c8_error_mapper,
)
from ..errors.analytics_get_custom_data_details_ae15_b56_b_error import (
    AnalyticsGetCustomDataDetailsAe15B56BErrorBody,
    analytics_get_custom_data_details_ae15_b56_b_error_mapper,
)
from ..errors.analytics_get_emarketing_history1_fecbf61_error import (
    AnalyticsGetEmarketingHistory1Fecbf61ErrorBody,
    analytics_get_emarketing_history1_fecbf61_error_mapper,
)
from ..errors.analytics_get_kpi_data4_dfff7_fb_error import (
    AnalyticsGetKpiData4Dfff7FbErrorBody,
    analytics_get_kpi_data4_dfff7_fb_error_mapper,
)
from ..errors.analytics_get_limited_task_list_activities65_ecb9_f3_error import (
    AnalyticsGetLimitedTaskListActivities65Ecb9F3ErrorBody,
    analytics_get_limited_task_list_activities65_ecb9_f3_error_mapper,
)
from ..errors.analytics_get_opportunity_actual_versus_predicted_revenue3_dbfebce_error import (
    AnalyticsGetOpportunityActualVersusPredictedRevenue3DbfebceErrorBody,
    analytics_get_opportunity_actual_versus_predicted_revenue3_dbfebce_error_mapper,
)
from ..errors.analytics_get_opportunity_average_time_in_stage_dcae7_dc3_error import (
    AnalyticsGetOpportunityAverageTimeInStageDcae7Dc3ErrorBody,
    analytics_get_opportunity_average_time_in_stage_dcae7_dc3_error_mapper,
)
from ..errors.analytics_get_opportunity_close_reason_count_abe6_c32_d_error import (
    AnalyticsGetOpportunityCloseReasonCountAbe6C32DErrorBody,
    analytics_get_opportunity_close_reason_count_abe6_c32_d_error_mapper,
)
from ..errors.analytics_get_opportunity_close_reason_details6_bba1207_error import (
    AnalyticsGetOpportunityCloseReasonDetails6Bba1207ErrorBody,
    analytics_get_opportunity_close_reason_details6_bba1207_error_mapper,
)
from ..errors.analytics_get_opportunity_count_by_stages_cd8840_ae_error import (
    AnalyticsGetOpportunityCountByStagesCd8840AeErrorBody,
    analytics_get_opportunity_count_by_stages_cd8840_ae_error_mapper,
)
from ..errors.analytics_get_opportunity_forecast_by_product6_a5_f800_e_error import (
    AnalyticsGetOpportunityForecastByProduct6A5F800EErrorBody,
    analytics_get_opportunity_forecast_by_product6_a5_f800_e_error_mapper,
)
from ..errors.analytics_get_opportunity_forecast_by_product_details_e8_be0_dd8_error import (
    AnalyticsGetOpportunityForecastByProductDetailsE8Be0Dd8ErrorBody,
    analytics_get_opportunity_forecast_by_product_details_e8_be0_dd8_error_mapper,
)
from ..errors.analytics_get_opportunity_forecast_by_rep_details987464_ae_error import (
    AnalyticsGetOpportunityForecastByRepDetails987464AeErrorBody,
    analytics_get_opportunity_forecast_by_rep_details987464_ae_error_mapper,
)
from ..errors.analytics_get_opportunity_forecast_by_rep_f4797_d7_a_error import (
    AnalyticsGetOpportunityForecastByRepF4797D7AErrorBody,
    analytics_get_opportunity_forecast_by_rep_f4797_d7_a_error_mapper,
)
from ..errors.analytics_get_opportunity_in_pipeline139_fd0_c7_error import (
    AnalyticsGetOpportunityInPipeline139Fd0C7ErrorBody,
    analytics_get_opportunity_in_pipeline139_fd0_c7_error_mapper,
)
from ..errors.analytics_get_opportunity_in_pipeline28599_da0_error import (
    AnalyticsGetOpportunityInPipeline28599Da0ErrorBody,
    analytics_get_opportunity_in_pipeline28599_da0_error_mapper,
)
from ..errors.analytics_get_opportunity_revenue_versus_cost_d5_aa80_a8_error import (
    AnalyticsGetOpportunityRevenueVersusCostD5Aa80A8ErrorBody,
    analytics_get_opportunity_revenue_versus_cost_d5_aa80_a8_error_mapper,
)
from ..errors.analytics_get_opportunity_sales_by_product_details89_ce77_dd_error import (
    AnalyticsGetOpportunitySalesByProductDetails89Ce77DdErrorBody,
    analytics_get_opportunity_sales_by_product_details89_ce77_dd_error_mapper,
)
from ..errors.analytics_get_opportunity_sales_by_product_e254_ef71_error import (
    AnalyticsGetOpportunitySalesByProductE254Ef71ErrorBody,
    analytics_get_opportunity_sales_by_product_e254_ef71_error_mapper,
)
from ..errors.analytics_get_opportunity_sales_by_rep75_fc5215_error import (
    AnalyticsGetOpportunitySalesByRep75Fc5215ErrorBody,
    analytics_get_opportunity_sales_by_rep75_fc5215_error_mapper,
)
from ..errors.analytics_get_opportunity_sales_by_rep_details4_be7_ff32_error import (
    AnalyticsGetOpportunitySalesByRepDetails4Be7Ff32ErrorBody,
    analytics_get_opportunity_sales_by_rep_details4_be7_ff32_error_mapper,
)
from ..errors.analytics_get_opportunity_won_versus_lost797_c4_a7_f_error import (
    AnalyticsGetOpportunityWonVersusLost797C4A7FErrorBody,
    analytics_get_opportunity_won_versus_lost797_c4_a7_f_error_mapper,
)
from ..errors.analytics_get_top_open_opportunities19_fbf97_e_error import (
    AnalyticsGetTopOpenOpportunities19Fbf97EErrorBody,
    analytics_get_top_open_opportunities19_fbf97_e_error_mapper,
)
from ..models.act_web_api_models_analytics_campaign_info import ActWebApiModelsAnalyticsCampaignInfo
from ..models.act_web_api_models_analytics_campaign_lead_info import ActWebApiModelsAnalyticsCampaignLeadInfo
from ..models.act_web_api_models_analytics_campaign_result import ActWebApiModelsAnalyticsCampaignResult
from ..models.act_web_api_models_analytics_close_reason_count import ActWebApiModelsAnalyticsCloseReasonCount
from ..models.act_web_api_models_analytics_close_reason_details import ActWebApiModelsAnalyticsCloseReasonDetails
from ..models.act_web_api_models_analytics_custom_data import ActWebApiModelsAnalyticsCustomData
from ..models.act_web_api_models_analytics_emarketing_history import ActWebApiModelsAnalyticsEmarketingHistory
from ..models.act_web_api_models_analytics_forecast_by_product import ActWebApiModelsAnalyticsForecastByProduct
from ..models.act_web_api_models_analytics_forecast_by_product_detail import (
    ActWebApiModelsAnalyticsForecastByProductDetail,
)
from ..models.act_web_api_models_analytics_forecast_by_rep import ActWebApiModelsAnalyticsForecastByRep
from ..models.act_web_api_models_analytics_forecast_by_rep_detail import ActWebApiModelsAnalyticsForecastByRepDetail
from ..models.act_web_api_models_analytics_kpi_data import ActWebApiModelsAnalyticsKpiData
from ..models.act_web_api_models_analytics_marketing_lead import ActWebApiModelsAnalyticsMarketingLead
from ..models.act_web_api_models_analytics_opportunity_stage_count import ActWebApiModelsAnalyticsOpportunityStageCount
from ..models.act_web_api_models_analytics_periodic_actual_and_predicted_revenue import (
    ActWebApiModelsAnalyticsPeriodicActualAndPredictedRevenue,
)
from ..models.act_web_api_models_analytics_periodic_revenue_and_cost import (
    ActWebApiModelsAnalyticsPeriodicRevenueAndCost,
)
from ..models.act_web_api_models_analytics_pipeline_opportunity import ActWebApiModelsAnalyticsPipelineOpportunity
from ..models.act_web_api_models_analytics_sales_by_product import ActWebApiModelsAnalyticsSalesByProduct
from ..models.act_web_api_models_analytics_sales_by_product_detail import ActWebApiModelsAnalyticsSalesByProductDetail
from ..models.act_web_api_models_analytics_sales_by_rep import ActWebApiModelsAnalyticsSalesByRep
from ..models.act_web_api_models_analytics_sales_by_rep_detail import ActWebApiModelsAnalyticsSalesByRepDetail
from ..models.act_web_api_models_analytics_task_list_activity import ActWebApiModelsAnalyticsTaskListActivity
from ..models.act_web_api_models_analytics_time_in_stage import ActWebApiModelsAnalyticsTimeInStage
from ..models.act_web_api_models_analytics_user_activity_count import ActWebApiModelsAnalyticsUserActivityCount
from ..models.act_web_api_models_analytics_user_activity_detail import ActWebApiModelsAnalyticsUserActivityDetail
from ..models.act_web_api_models_analytics_won_lost_metrics import ActWebApiModelsAnalyticsWonLostMetrics
from ..models.enums.args_interval import ArgsIntervalOrStr
from ..models.enums.status import StatusOrStr
from ..server.server import Server


class Analytics:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = AnalyticsWithRawResponse(client, server)

    def analytics_get_activity_by_user_details_703_ca4_fb(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        type_ids: list[str],
        user_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsUserActivityDetail]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            type_ids: Value sent with the request.
            user_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_activity_by_user_details_703_ca4_fb(
                start, end, type_ids, user_id, request_options=request_options
            ),
        )

    def analytics_get_activity_by_user_ee78_d56_b(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsUserActivityCount]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_activity_by_user_ee78_d56_b(
                start, end, type_ids=type_ids, user_ids=user_ids, request_options=request_options
            ),
        )

    def analytics_get_campaign_lead_info_e08_ec92_c(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        statuses: list[str] | None = None,
        user_ids: list[str] | None = None,
        campaign_ids: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsCampaignLeadInfo]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            statuses: Value sent with the request.
            user_ids: Value sent with the request.
            campaign_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_campaign_lead_info_e08_ec92_c(
                start,
                end,
                statuses=statuses,
                user_ids=user_ids,
                campaign_ids=campaign_ids,
                request_options=request_options,
            ),
        )

    def analytics_get_campaign_leads_417_af467(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsAnalyticsMarketingLead]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.analytics_get_campaign_leads_417_af467(request_options=request_options))

    def analytics_get_campaign_results_0_f89_cfc0(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        campaign_ids: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsCampaignResult]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            campaign_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_campaign_results_0_f89_cfc0(
                start, end, campaign_ids=campaign_ids, request_options=request_options
            ),
        )

    def analytics_get_campaign_sent_4_b94_d20_e(
        self, start: RFC3339DateTime, end: RFC3339DateTime, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsAnalyticsCampaignInfo]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_campaign_sent_4_b94_d20_e(start, end, request_options=request_options)
        )

    def analytics_get_custom_data_details_ae15_b56_b(
        self,
        entityname: str,
        field: str,
        field_value: str,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsAnalyticsCustomData:
        """Send a ``GET`` request.

        Args:
            entityname: Value sent with the request.
            field: Value sent with the request.
            field_value: Value sent with the request.
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_custom_data_details_ae15_b56_b(
                entityname,
                field,
                field_value,
                start=start,
                end=end,
                date_type=date_type,
                value_type=value_type,
                probability_value=probability_value,
                probability_operation=probability_operation,
                amount_value=amount_value,
                amount_operation=amount_operation,
                omit_private=omit_private,
                type_ids=type_ids,
                user_ids=user_ids,
                stage_ids=stage_ids,
                pick_list_item_ids=pick_list_item_ids,
                statuses=statuses,
                request_options=request_options,
            ),
        )

    def analytics_get_custom_data_b83_cb8_c8(
        self,
        entityname: str,
        field: str,
        operation: str,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsAnalyticsCustomData:
        """Send a ``GET`` request.

        Args:
            entityname: Value sent with the request.
            field: Value sent with the request.
            operation: Value sent with the request.
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_custom_data_b83_cb8_c8(
                entityname,
                field,
                operation,
                start=start,
                end=end,
                date_type=date_type,
                value_type=value_type,
                probability_value=probability_value,
                probability_operation=probability_operation,
                amount_value=amount_value,
                amount_operation=amount_operation,
                omit_private=omit_private,
                type_ids=type_ids,
                user_ids=user_ids,
                stage_ids=stage_ids,
                pick_list_item_ids=pick_list_item_ids,
                statuses=statuses,
                request_options=request_options,
            ),
        )

    def analytics_get_emarketing_history_1_fecbf61(
        self, start: RFC3339DateTime, end: RFC3339DateTime, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsAnalyticsEmarketingHistory:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_emarketing_history_1_fecbf61(
                start, end, request_options=request_options
            ),
        )

    def analytics_get_kpi_data_4_dfff7_fb(
        self,
        group_name: str,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsAnalyticsKpiData:
        """Send a ``GET`` request.

        Args:
            group_name: Value sent with the request.
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_kpi_data_4_dfff7_fb(
                group_name,
                start=start,
                end=end,
                date_type=date_type,
                value_type=value_type,
                probability_value=probability_value,
                probability_operation=probability_operation,
                amount_value=amount_value,
                amount_operation=amount_operation,
                omit_private=omit_private,
                type_ids=type_ids,
                user_ids=user_ids,
                stage_ids=stage_ids,
                pick_list_item_ids=pick_list_item_ids,
                statuses=statuses,
                request_options=request_options,
            ),
        )

    def analytics_get_limited_task_list_activities_65_ecb9_f3(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        max_: int | None = None,
        type_ids: list[str] | None = None,
        priority_ids: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsTaskListActivity]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            max_: Value sent with the request.
            type_ids: Value sent with the request.
            priority_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_limited_task_list_activities_65_ecb9_f3(
                start, end, max_=max_, type_ids=type_ids, priority_ids=priority_ids, request_options=request_options
            ),
        )

    def analytics_get_opportunity_actual_versus_predicted_revenue_3_dbfebce(
        self,
        *,
        args_interval: ArgsIntervalOrStr | None = None,
        args_start: RFC3339DateTime | None = None,
        args_end: RFC3339DateTime | None = None,
        args_fiscal_year_start: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsPeriodicActualAndPredictedRevenue]:
        """Send a ``GET`` request.

        Args:
            args_interval: An intervening period of time.
            args_start: The start date that the period requesting.
            args_end: The end date that the period requesting.
            args_fiscal_year_start: The oppourtunity products that will be evaludated to generate the revenue data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_actual_versus_predicted_revenue_3_dbfebce(
                args_interval=args_interval,
                args_start=args_start,
                args_end=args_end,
                args_fiscal_year_start=args_fiscal_year_start,
                request_options=request_options,
            ),
        )

    def analytics_get_opportunity_average_time_in_stage_dcae7_dc3(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        stage_ids: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsTimeInStage]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            stage_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_average_time_in_stage_dcae7_dc3(
                start, end, stage_ids=stage_ids, request_options=request_options
            ),
        )

    def analytics_get_opportunity_close_reason_count_abe6_c32_d(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        status: StatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsCloseReasonCount]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            status: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_close_reason_count_abe6_c32_d(
                start, end, status, request_options=request_options
            ),
        )

    def analytics_get_opportunity_close_reason_details_6_bba1207(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        status: StatusOrStr,
        close_reason: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsCloseReasonDetails]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            status: Value sent with the request.
            close_reason: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_close_reason_details_6_bba1207(
                start, end, status, close_reason, request_options=request_options
            ),
        )

    def analytics_get_opportunity_count_by_stages_cd8840_ae(
        self,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsOpportunityStageCount]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_count_by_stages_cd8840_ae(
                start=start,
                end=end,
                date_type=date_type,
                value_type=value_type,
                probability_value=probability_value,
                probability_operation=probability_operation,
                amount_value=amount_value,
                amount_operation=amount_operation,
                omit_private=omit_private,
                type_ids=type_ids,
                user_ids=user_ids,
                stage_ids=stage_ids,
                pick_list_item_ids=pick_list_item_ids,
                statuses=statuses,
                request_options=request_options,
            ),
        )

    def analytics_get_opportunity_forecast_by_product_details_e8_be0_dd8(
        self, product_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsAnalyticsForecastByProductDetail]:
        """Send a ``GET`` request.

        Args:
            product_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_forecast_by_product_details_e8_be0_dd8(
                product_id, request_options=request_options
            ),
        )

    def analytics_get_opportunity_forecast_by_product_6_a5_f800_e(
        self, *, product_ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsAnalyticsForecastByProduct]:
        """Send a ``GET`` request.

        Args:
            product_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_forecast_by_product_6_a5_f800_e(
                product_ids=product_ids, request_options=request_options
            ),
        )

    def analytics_get_opportunity_forecast_by_rep_details_987464_ae(
        self, user_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsAnalyticsForecastByRepDetail]:
        """Send a ``GET`` request.

        Args:
            user_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_forecast_by_rep_details_987464_ae(
                user_id, request_options=request_options
            ),
        )

    def analytics_get_opportunity_forecast_by_rep_f4797_d7_a(
        self, *, user_ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsAnalyticsForecastByRep]:
        """Send a ``GET`` request.

        Args:
            user_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_forecast_by_rep_f4797_d7_a(
                user_ids=user_ids, request_options=request_options
            ),
        )

    def analytics_get_opportunity_in_pipeline_139_fd0_c7(
        self,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsPipelineOpportunity]:
        """Send a ``POST`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_in_pipeline_139_fd0_c7(
                start=start,
                end=end,
                date_type=date_type,
                value_type=value_type,
                probability_value=probability_value,
                probability_operation=probability_operation,
                amount_value=amount_value,
                amount_operation=amount_operation,
                omit_private=omit_private,
                type_ids=type_ids,
                user_ids=user_ids,
                stage_ids=stage_ids,
                pick_list_item_ids=pick_list_item_ids,
                statuses=statuses,
                request_options=request_options,
            ),
        )

    def analytics_get_opportunity_in_pipeline_28599_da0(
        self,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsPipelineOpportunity]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_in_pipeline_28599_da0(
                start=start,
                end=end,
                date_type=date_type,
                value_type=value_type,
                probability_value=probability_value,
                probability_operation=probability_operation,
                amount_value=amount_value,
                amount_operation=amount_operation,
                omit_private=omit_private,
                type_ids=type_ids,
                user_ids=user_ids,
                stage_ids=stage_ids,
                pick_list_item_ids=pick_list_item_ids,
                statuses=statuses,
                request_options=request_options,
            ),
        )

    def analytics_get_opportunity_revenue_versus_cost_d5_aa80_a8(
        self,
        *,
        product_ids: list[str] | None = None,
        args_interval: ArgsIntervalOrStr | None = None,
        args_start: RFC3339DateTime | None = None,
        args_end: RFC3339DateTime | None = None,
        args_fiscal_year_start: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsPeriodicRevenueAndCost]:
        """Send a ``GET`` request.

        Args:
            product_ids: Value sent with the request.
            args_interval: An intervening period of time.
            args_start: The start date that the period requesting.
            args_end: The end date that the period requesting.
            args_fiscal_year_start: The oppourtunity products that will be evaludated to generate the revenue data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_revenue_versus_cost_d5_aa80_a8(
                product_ids=product_ids,
                args_interval=args_interval,
                args_start=args_start,
                args_end=args_end,
                args_fiscal_year_start=args_fiscal_year_start,
                request_options=request_options,
            ),
        )

    def analytics_get_opportunity_sales_by_product_details_89_ce77_dd(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        product_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsSalesByProductDetail]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            product_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_sales_by_product_details_89_ce77_dd(
                start, end, product_id, request_options=request_options
            ),
        )

    def analytics_get_opportunity_sales_by_product_e254_ef71(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        product_ids: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsSalesByProduct]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            product_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_sales_by_product_e254_ef71(
                start, end, product_ids=product_ids, request_options=request_options
            ),
        )

    def analytics_get_opportunity_sales_by_rep_details_4_be7_ff32(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        user_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsSalesByRepDetail]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            user_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_sales_by_rep_details_4_be7_ff32(
                start, end, user_id, request_options=request_options
            ),
        )

    def analytics_get_opportunity_sales_by_rep_75_fc5215(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        user_ids: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsSalesByRep]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            user_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_sales_by_rep_75_fc5215(
                start, end, user_ids=user_ids, request_options=request_options
            ),
        )

    def analytics_get_opportunity_won_versus_lost_797_c4_a7_f(
        self, start: RFC3339DateTime, end: RFC3339DateTime, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsAnalyticsWonLostMetrics]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_opportunity_won_versus_lost_797_c4_a7_f(
                start, end, request_options=request_options
            ),
        )

    def analytics_get_top_open_opportunities_19_fbf97_e(
        self,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        max_: int | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsPipelineOpportunity]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            max_: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.analytics_get_top_open_opportunities_19_fbf97_e(
                start=start,
                end=end,
                date_type=date_type,
                value_type=value_type,
                probability_value=probability_value,
                probability_operation=probability_operation,
                amount_value=amount_value,
                amount_operation=amount_operation,
                omit_private=omit_private,
                max_=max_,
                type_ids=type_ids,
                user_ids=user_ids,
                stage_ids=stage_ids,
                pick_list_item_ids=pick_list_item_ids,
                statuses=statuses,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AnalyticsWithRawResponse:
        return self._with_raw_response


class AsyncAnalytics:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncAnalyticsWithRawResponse(client, server)

    async def analytics_get_activity_by_user_details_703_ca4_fb(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        type_ids: list[str],
        user_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsUserActivityDetail]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            type_ids: Value sent with the request.
            user_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_activity_by_user_details_703_ca4_fb(
                start, end, type_ids, user_id, request_options=request_options
            ),
        )

    async def analytics_get_activity_by_user_ee78_d56_b(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsUserActivityCount]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_activity_by_user_ee78_d56_b(
                start, end, type_ids=type_ids, user_ids=user_ids, request_options=request_options
            ),
        )

    async def analytics_get_campaign_lead_info_e08_ec92_c(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        statuses: list[str] | None = None,
        user_ids: list[str] | None = None,
        campaign_ids: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsCampaignLeadInfo]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            statuses: Value sent with the request.
            user_ids: Value sent with the request.
            campaign_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_campaign_lead_info_e08_ec92_c(
                start,
                end,
                statuses=statuses,
                user_ids=user_ids,
                campaign_ids=campaign_ids,
                request_options=request_options,
            ),
        )

    async def analytics_get_campaign_leads_417_af467(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsAnalyticsMarketingLead]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_campaign_leads_417_af467(request_options=request_options)
        )

    async def analytics_get_campaign_results_0_f89_cfc0(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        campaign_ids: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsCampaignResult]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            campaign_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_campaign_results_0_f89_cfc0(
                start, end, campaign_ids=campaign_ids, request_options=request_options
            ),
        )

    async def analytics_get_campaign_sent_4_b94_d20_e(
        self, start: RFC3339DateTime, end: RFC3339DateTime, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsAnalyticsCampaignInfo]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_campaign_sent_4_b94_d20_e(
                start, end, request_options=request_options
            ),
        )

    async def analytics_get_custom_data_details_ae15_b56_b(
        self,
        entityname: str,
        field: str,
        field_value: str,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsAnalyticsCustomData:
        """Send a ``GET`` request.

        Args:
            entityname: Value sent with the request.
            field: Value sent with the request.
            field_value: Value sent with the request.
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_custom_data_details_ae15_b56_b(
                entityname,
                field,
                field_value,
                start=start,
                end=end,
                date_type=date_type,
                value_type=value_type,
                probability_value=probability_value,
                probability_operation=probability_operation,
                amount_value=amount_value,
                amount_operation=amount_operation,
                omit_private=omit_private,
                type_ids=type_ids,
                user_ids=user_ids,
                stage_ids=stage_ids,
                pick_list_item_ids=pick_list_item_ids,
                statuses=statuses,
                request_options=request_options,
            ),
        )

    async def analytics_get_custom_data_b83_cb8_c8(
        self,
        entityname: str,
        field: str,
        operation: str,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsAnalyticsCustomData:
        """Send a ``GET`` request.

        Args:
            entityname: Value sent with the request.
            field: Value sent with the request.
            operation: Value sent with the request.
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_custom_data_b83_cb8_c8(
                entityname,
                field,
                operation,
                start=start,
                end=end,
                date_type=date_type,
                value_type=value_type,
                probability_value=probability_value,
                probability_operation=probability_operation,
                amount_value=amount_value,
                amount_operation=amount_operation,
                omit_private=omit_private,
                type_ids=type_ids,
                user_ids=user_ids,
                stage_ids=stage_ids,
                pick_list_item_ids=pick_list_item_ids,
                statuses=statuses,
                request_options=request_options,
            ),
        )

    async def analytics_get_emarketing_history_1_fecbf61(
        self, start: RFC3339DateTime, end: RFC3339DateTime, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsAnalyticsEmarketingHistory:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_emarketing_history_1_fecbf61(
                start, end, request_options=request_options
            ),
        )

    async def analytics_get_kpi_data_4_dfff7_fb(
        self,
        group_name: str,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsAnalyticsKpiData:
        """Send a ``GET`` request.

        Args:
            group_name: Value sent with the request.
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_kpi_data_4_dfff7_fb(
                group_name,
                start=start,
                end=end,
                date_type=date_type,
                value_type=value_type,
                probability_value=probability_value,
                probability_operation=probability_operation,
                amount_value=amount_value,
                amount_operation=amount_operation,
                omit_private=omit_private,
                type_ids=type_ids,
                user_ids=user_ids,
                stage_ids=stage_ids,
                pick_list_item_ids=pick_list_item_ids,
                statuses=statuses,
                request_options=request_options,
            ),
        )

    async def analytics_get_limited_task_list_activities_65_ecb9_f3(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        max_: int | None = None,
        type_ids: list[str] | None = None,
        priority_ids: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsTaskListActivity]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            max_: Value sent with the request.
            type_ids: Value sent with the request.
            priority_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_limited_task_list_activities_65_ecb9_f3(
                start, end, max_=max_, type_ids=type_ids, priority_ids=priority_ids, request_options=request_options
            ),
        )

    async def analytics_get_opportunity_actual_versus_predicted_revenue_3_dbfebce(
        self,
        *,
        args_interval: ArgsIntervalOrStr | None = None,
        args_start: RFC3339DateTime | None = None,
        args_end: RFC3339DateTime | None = None,
        args_fiscal_year_start: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsPeriodicActualAndPredictedRevenue]:
        """Send a ``GET`` request.

        Args:
            args_interval: An intervening period of time.
            args_start: The start date that the period requesting.
            args_end: The end date that the period requesting.
            args_fiscal_year_start: The oppourtunity products that will be evaludated to generate the revenue data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_actual_versus_predicted_revenue_3_dbfebce(
                args_interval=args_interval,
                args_start=args_start,
                args_end=args_end,
                args_fiscal_year_start=args_fiscal_year_start,
                request_options=request_options,
            ),
        )

    async def analytics_get_opportunity_average_time_in_stage_dcae7_dc3(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        stage_ids: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsTimeInStage]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            stage_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_average_time_in_stage_dcae7_dc3(
                start, end, stage_ids=stage_ids, request_options=request_options
            ),
        )

    async def analytics_get_opportunity_close_reason_count_abe6_c32_d(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        status: StatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsCloseReasonCount]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            status: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_close_reason_count_abe6_c32_d(
                start, end, status, request_options=request_options
            ),
        )

    async def analytics_get_opportunity_close_reason_details_6_bba1207(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        status: StatusOrStr,
        close_reason: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsCloseReasonDetails]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            status: Value sent with the request.
            close_reason: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_close_reason_details_6_bba1207(
                start, end, status, close_reason, request_options=request_options
            ),
        )

    async def analytics_get_opportunity_count_by_stages_cd8840_ae(
        self,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsOpportunityStageCount]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_count_by_stages_cd8840_ae(
                start=start,
                end=end,
                date_type=date_type,
                value_type=value_type,
                probability_value=probability_value,
                probability_operation=probability_operation,
                amount_value=amount_value,
                amount_operation=amount_operation,
                omit_private=omit_private,
                type_ids=type_ids,
                user_ids=user_ids,
                stage_ids=stage_ids,
                pick_list_item_ids=pick_list_item_ids,
                statuses=statuses,
                request_options=request_options,
            ),
        )

    async def analytics_get_opportunity_forecast_by_product_details_e8_be0_dd8(
        self, product_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsAnalyticsForecastByProductDetail]:
        """Send a ``GET`` request.

        Args:
            product_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_forecast_by_product_details_e8_be0_dd8(
                product_id, request_options=request_options
            ),
        )

    async def analytics_get_opportunity_forecast_by_product_6_a5_f800_e(
        self, *, product_ids: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsAnalyticsForecastByProduct]:
        """Send a ``GET`` request.

        Args:
            product_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_forecast_by_product_6_a5_f800_e(
                product_ids=product_ids, request_options=request_options
            ),
        )

    async def analytics_get_opportunity_forecast_by_rep_details_987464_ae(
        self, user_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsAnalyticsForecastByRepDetail]:
        """Send a ``GET`` request.

        Args:
            user_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_forecast_by_rep_details_987464_ae(
                user_id, request_options=request_options
            ),
        )

    async def analytics_get_opportunity_forecast_by_rep_f4797_d7_a(
        self, *, user_ids: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsAnalyticsForecastByRep]:
        """Send a ``GET`` request.

        Args:
            user_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_forecast_by_rep_f4797_d7_a(
                user_ids=user_ids, request_options=request_options
            ),
        )

    async def analytics_get_opportunity_in_pipeline_139_fd0_c7(
        self,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsPipelineOpportunity]:
        """Send a ``POST`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_in_pipeline_139_fd0_c7(
                start=start,
                end=end,
                date_type=date_type,
                value_type=value_type,
                probability_value=probability_value,
                probability_operation=probability_operation,
                amount_value=amount_value,
                amount_operation=amount_operation,
                omit_private=omit_private,
                type_ids=type_ids,
                user_ids=user_ids,
                stage_ids=stage_ids,
                pick_list_item_ids=pick_list_item_ids,
                statuses=statuses,
                request_options=request_options,
            ),
        )

    async def analytics_get_opportunity_in_pipeline_28599_da0(
        self,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsPipelineOpportunity]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_in_pipeline_28599_da0(
                start=start,
                end=end,
                date_type=date_type,
                value_type=value_type,
                probability_value=probability_value,
                probability_operation=probability_operation,
                amount_value=amount_value,
                amount_operation=amount_operation,
                omit_private=omit_private,
                type_ids=type_ids,
                user_ids=user_ids,
                stage_ids=stage_ids,
                pick_list_item_ids=pick_list_item_ids,
                statuses=statuses,
                request_options=request_options,
            ),
        )

    async def analytics_get_opportunity_revenue_versus_cost_d5_aa80_a8(
        self,
        *,
        product_ids: list[str] | None = None,
        args_interval: ArgsIntervalOrStr | None = None,
        args_start: RFC3339DateTime | None = None,
        args_end: RFC3339DateTime | None = None,
        args_fiscal_year_start: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsPeriodicRevenueAndCost]:
        """Send a ``GET`` request.

        Args:
            product_ids: Value sent with the request.
            args_interval: An intervening period of time.
            args_start: The start date that the period requesting.
            args_end: The end date that the period requesting.
            args_fiscal_year_start: The oppourtunity products that will be evaludated to generate the revenue data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_revenue_versus_cost_d5_aa80_a8(
                product_ids=product_ids,
                args_interval=args_interval,
                args_start=args_start,
                args_end=args_end,
                args_fiscal_year_start=args_fiscal_year_start,
                request_options=request_options,
            ),
        )

    async def analytics_get_opportunity_sales_by_product_details_89_ce77_dd(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        product_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsSalesByProductDetail]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            product_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_sales_by_product_details_89_ce77_dd(
                start, end, product_id, request_options=request_options
            ),
        )

    async def analytics_get_opportunity_sales_by_product_e254_ef71(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        product_ids: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsSalesByProduct]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            product_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_sales_by_product_e254_ef71(
                start, end, product_ids=product_ids, request_options=request_options
            ),
        )

    async def analytics_get_opportunity_sales_by_rep_details_4_be7_ff32(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        user_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsSalesByRepDetail]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            user_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_sales_by_rep_details_4_be7_ff32(
                start, end, user_id, request_options=request_options
            ),
        )

    async def analytics_get_opportunity_sales_by_rep_75_fc5215(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        user_ids: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsSalesByRep]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            user_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_sales_by_rep_75_fc5215(
                start, end, user_ids=user_ids, request_options=request_options
            ),
        )

    async def analytics_get_opportunity_won_versus_lost_797_c4_a7_f(
        self, start: RFC3339DateTime, end: RFC3339DateTime, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsAnalyticsWonLostMetrics]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_opportunity_won_versus_lost_797_c4_a7_f(
                start, end, request_options=request_options
            ),
        )

    async def analytics_get_top_open_opportunities_19_fbf97_e(
        self,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        max_: int | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsAnalyticsPipelineOpportunity]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            max_: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.analytics_get_top_open_opportunities_19_fbf97_e(
                start=start,
                end=end,
                date_type=date_type,
                value_type=value_type,
                probability_value=probability_value,
                probability_operation=probability_operation,
                amount_value=amount_value,
                amount_operation=amount_operation,
                omit_private=omit_private,
                max_=max_,
                type_ids=type_ids,
                user_ids=user_ids,
                stage_ids=stage_ids,
                pick_list_item_ids=pick_list_item_ids,
                statuses=statuses,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncAnalyticsWithRawResponse:
        return self._with_raw_response


class AnalyticsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def analytics_get_activity_by_user_details_703_ca4_fb(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        type_ids: list[str],
        user_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsUserActivityDetail], AnalyticsGetActivityByUserDetails703Ca4FbErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            type_ids: Value sent with the request.
            user_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/activities/analytics/activity-by-user-details"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[list[str]]("typeIds", type_ids),
                param[str]("userId", user_id),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsUserActivityDetail]],
            error_mapper=analytics_get_activity_by_user_details703_ca4_fb_error_mapper,
            request_options=request_options,
        )

    def analytics_get_activity_by_user_ee78_d56_b(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsAnalyticsUserActivityCount], AnalyticsGetActivityByUserEe78D56BErrorBody]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/activities/analytics/activity-by-user"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("userIds", user_ids),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsUserActivityCount]],
            error_mapper=analytics_get_activity_by_user_ee78_d56_b_error_mapper,
            request_options=request_options,
        )

    def analytics_get_campaign_lead_info_e08_ec92_c(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        statuses: list[str] | None = None,
        user_ids: list[str] | None = None,
        campaign_ids: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsAnalyticsCampaignLeadInfo], AnalyticsGetCampaignLeadInfoE08Ec92CErrorBody]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            statuses: Value sent with the request.
            user_ids: Value sent with the request.
            campaign_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/emarketing/analytics/campaign-lead-info"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[list[str] | None]("statuses", statuses),
                param[list[str] | None]("userIds", user_ids),
                param[list[str] | None]("campaignIds", campaign_ids),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsCampaignLeadInfo]],
            error_mapper=analytics_get_campaign_lead_info_e08_ec92_c_error_mapper,
            request_options=request_options,
        )

    def analytics_get_campaign_leads_417_af467(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsAnalyticsMarketingLead], AnalyticsGetCampaignLeads417Af467ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/emarketing/analytics/campaign-leads"),
            decoder=json_decoder[list[ActWebApiModelsAnalyticsMarketingLead]],
            error_mapper=analytics_get_campaign_leads417_af467_error_mapper,
            request_options=request_options,
        )

    def analytics_get_campaign_results_0_f89_cfc0(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        campaign_ids: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsAnalyticsCampaignResult], AnalyticsGetCampaignResults0F89Cfc0ErrorBody]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            campaign_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/emarketing/analytics/campaign-results"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[list[str] | None]("campaignIds", campaign_ids),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsCampaignResult]],
            error_mapper=analytics_get_campaign_results0_f89_cfc0_error_mapper,
            request_options=request_options,
        )

    def analytics_get_campaign_sent_4_b94_d20_e(
        self, start: RFC3339DateTime, end: RFC3339DateTime, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsAnalyticsCampaignInfo], AnalyticsGetCampaignSent4B94D20EErrorBody]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/emarketing/analytics/campaign-sent"),
            query_params=[param[RFC3339DateTime]("start", start), param[RFC3339DateTime]("end", end)],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsCampaignInfo]],
            error_mapper=analytics_get_campaign_sent4_b94_d20_e_error_mapper,
            request_options=request_options,
        )

    def analytics_get_custom_data_details_ae15_b56_b(
        self,
        entityname: str,
        field: str,
        field_value: str,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsAnalyticsCustomData, AnalyticsGetCustomDataDetailsAe15B56BErrorBody]:
        """Send a ``GET`` request.

        Args:
            entityname: Value sent with the request.
            field: Value sent with the request.
            field_value: Value sent with the request.
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/{entityname}/analytics/query-details"),
            path_params=[param[str]("entityname", entityname)],
            query_params=[
                param[str]("field", field),
                param[str]("fieldValue", field_value),
                param[RFC3339DateTime | None]("start", start),
                param[RFC3339DateTime | None]("end", end),
                param[int | None]("dateType", date_type),
                param[int | None]("valueType", value_type),
                param[int | None]("probabilityValue", probability_value),
                param[str | None]("probabilityOperation", probability_operation),
                param[float | None]("amountValue", amount_value),
                param[str | None]("amountOperation", amount_operation),
                param[bool | None]("omitPrivate", omit_private),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("userIds", user_ids),
                param[list[str] | None]("stageIds", stage_ids),
                param[list[str] | None]("pickListItemIds", pick_list_item_ids),
                param[list[str] | None]("statuses", statuses),
            ],
            decoder=json_decoder[ActWebApiModelsAnalyticsCustomData],
            error_mapper=analytics_get_custom_data_details_ae15_b56_b_error_mapper,
            request_options=request_options,
        )

    def analytics_get_custom_data_b83_cb8_c8(
        self,
        entityname: str,
        field: str,
        operation: str,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsAnalyticsCustomData, AnalyticsGetCustomDataB83Cb8C8ErrorBody]:
        """Send a ``GET`` request.

        Args:
            entityname: Value sent with the request.
            field: Value sent with the request.
            operation: Value sent with the request.
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/{entityname}/analytics/query"),
            path_params=[param[str]("entityname", entityname)],
            query_params=[
                param[str]("field", field),
                param[str]("operation", operation),
                param[RFC3339DateTime | None]("start", start),
                param[RFC3339DateTime | None]("end", end),
                param[int | None]("dateType", date_type),
                param[int | None]("valueType", value_type),
                param[int | None]("probabilityValue", probability_value),
                param[str | None]("probabilityOperation", probability_operation),
                param[float | None]("amountValue", amount_value),
                param[str | None]("amountOperation", amount_operation),
                param[bool | None]("omitPrivate", omit_private),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("userIds", user_ids),
                param[list[str] | None]("stageIds", stage_ids),
                param[list[str] | None]("pickListItemIds", pick_list_item_ids),
                param[list[str] | None]("statuses", statuses),
            ],
            decoder=json_decoder[ActWebApiModelsAnalyticsCustomData],
            error_mapper=analytics_get_custom_data_b83_cb8_c8_error_mapper,
            request_options=request_options,
        )

    def analytics_get_emarketing_history_1_fecbf61(
        self, start: RFC3339DateTime, end: RFC3339DateTime, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsAnalyticsEmarketingHistory, AnalyticsGetEmarketingHistory1Fecbf61ErrorBody]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/emarketing/analytics/history"),
            query_params=[param[RFC3339DateTime]("start", start), param[RFC3339DateTime]("end", end)],
            decoder=json_decoder[ActWebApiModelsAnalyticsEmarketingHistory],
            error_mapper=analytics_get_emarketing_history1_fecbf61_error_mapper,
            request_options=request_options,
        )

    def analytics_get_kpi_data_4_dfff7_fb(
        self,
        group_name: str,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsAnalyticsKpiData, AnalyticsGetKpiData4Dfff7FbErrorBody]:
        """Send a ``GET`` request.

        Args:
            group_name: Value sent with the request.
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/analytics/kpi"),
            query_params=[
                param[str]("groupName", group_name),
                param[RFC3339DateTime | None]("start", start),
                param[RFC3339DateTime | None]("end", end),
                param[int | None]("dateType", date_type),
                param[int | None]("valueType", value_type),
                param[int | None]("probabilityValue", probability_value),
                param[str | None]("probabilityOperation", probability_operation),
                param[float | None]("amountValue", amount_value),
                param[str | None]("amountOperation", amount_operation),
                param[bool | None]("omitPrivate", omit_private),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("userIds", user_ids),
                param[list[str] | None]("stageIds", stage_ids),
                param[list[str] | None]("pickListItemIds", pick_list_item_ids),
                param[list[str] | None]("statuses", statuses),
            ],
            decoder=json_decoder[ActWebApiModelsAnalyticsKpiData],
            error_mapper=analytics_get_kpi_data4_dfff7_fb_error_mapper,
            request_options=request_options,
        )

    def analytics_get_limited_task_list_activities_65_ecb9_f3(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        max_: int | None = None,
        type_ids: list[str] | None = None,
        priority_ids: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsTaskListActivity], AnalyticsGetLimitedTaskListActivities65Ecb9F3ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            max_: Value sent with the request.
            type_ids: Value sent with the request.
            priority_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/activities/analytics/task-list"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[int | None]("max", max_),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("priorityIds", priority_ids),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsTaskListActivity]],
            error_mapper=analytics_get_limited_task_list_activities65_ecb9_f3_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_actual_versus_predicted_revenue_3_dbfebce(
        self,
        *,
        args_interval: ArgsIntervalOrStr | None = None,
        args_start: RFC3339DateTime | None = None,
        args_end: RFC3339DateTime | None = None,
        args_fiscal_year_start: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsPeriodicActualAndPredictedRevenue],
        AnalyticsGetOpportunityActualVersusPredictedRevenue3DbfebceErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            args_interval: An intervening period of time.
            args_start: The start date that the period requesting.
            args_end: The end date that the period requesting.
            args_fiscal_year_start: The oppourtunity products that will be evaludated to generate the revenue data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/actual-predicted"),
            query_params=[
                param[ArgsIntervalOrStr | None]("args.interval", args_interval),
                param[RFC3339DateTime | None]("args.start", args_start),
                param[RFC3339DateTime | None]("args.end", args_end),
                param[int | None]("args.fiscalYearStart", args_fiscal_year_start),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsPeriodicActualAndPredictedRevenue]],
            error_mapper=analytics_get_opportunity_actual_versus_predicted_revenue3_dbfebce_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_average_time_in_stage_dcae7_dc3(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        stage_ids: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsTimeInStage], AnalyticsGetOpportunityAverageTimeInStageDcae7Dc3ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            stage_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/stage-time"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[list[str] | None]("stageIds", stage_ids),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsTimeInStage]],
            error_mapper=analytics_get_opportunity_average_time_in_stage_dcae7_dc3_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_close_reason_count_abe6_c32_d(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        status: StatusOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsCloseReasonCount], AnalyticsGetOpportunityCloseReasonCountAbe6C32DErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            status: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/close-reason"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[StatusOrStr]("status", status),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsCloseReasonCount]],
            error_mapper=analytics_get_opportunity_close_reason_count_abe6_c32_d_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_close_reason_details_6_bba1207(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        status: StatusOrStr,
        close_reason: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsCloseReasonDetails], AnalyticsGetOpportunityCloseReasonDetails6Bba1207ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            status: Value sent with the request.
            close_reason: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/close-reason-details"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[StatusOrStr]("status", status),
                param[str]("closeReason", close_reason),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsCloseReasonDetails]],
            error_mapper=analytics_get_opportunity_close_reason_details6_bba1207_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_count_by_stages_cd8840_ae(
        self,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsOpportunityStageCount], AnalyticsGetOpportunityCountByStagesCd8840AeErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/stages/analytics/opportunity-count"),
            query_params=[
                param[RFC3339DateTime | None]("start", start),
                param[RFC3339DateTime | None]("end", end),
                param[int | None]("dateType", date_type),
                param[int | None]("valueType", value_type),
                param[int | None]("probabilityValue", probability_value),
                param[str | None]("probabilityOperation", probability_operation),
                param[float | None]("amountValue", amount_value),
                param[str | None]("amountOperation", amount_operation),
                param[bool | None]("omitPrivate", omit_private),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("userIds", user_ids),
                param[list[str] | None]("stageIds", stage_ids),
                param[list[str] | None]("pickListItemIds", pick_list_item_ids),
                param[list[str] | None]("statuses", statuses),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsOpportunityStageCount]],
            error_mapper=analytics_get_opportunity_count_by_stages_cd8840_ae_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_forecast_by_product_details_e8_be0_dd8(
        self, product_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsForecastByProductDetail],
        AnalyticsGetOpportunityForecastByProductDetailsE8Be0Dd8ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            product_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/forecast-by-product-details"),
            query_params=[param[str]("productId", product_id)],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsForecastByProductDetail]],
            error_mapper=analytics_get_opportunity_forecast_by_product_details_e8_be0_dd8_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_forecast_by_product_6_a5_f800_e(
        self, *, product_ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsForecastByProduct], AnalyticsGetOpportunityForecastByProduct6A5F800EErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            product_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/forecast-by-product"),
            query_params=[param[list[str] | None]("productIds", product_ids)],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsForecastByProduct]],
            error_mapper=analytics_get_opportunity_forecast_by_product6_a5_f800_e_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_forecast_by_rep_details_987464_ae(
        self, user_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsForecastByRepDetail], AnalyticsGetOpportunityForecastByRepDetails987464AeErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            user_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/forecast-by-rep-details"),
            query_params=[param[str]("userId", user_id)],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsForecastByRepDetail]],
            error_mapper=analytics_get_opportunity_forecast_by_rep_details987464_ae_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_forecast_by_rep_f4797_d7_a(
        self, *, user_ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsAnalyticsForecastByRep], AnalyticsGetOpportunityForecastByRepF4797D7AErrorBody]:
        """Send a ``GET`` request.

        Args:
            user_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/forecast-by-rep"),
            query_params=[param[list[str] | None]("userIds", user_ids)],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsForecastByRep]],
            error_mapper=analytics_get_opportunity_forecast_by_rep_f4797_d7_a_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_in_pipeline_139_fd0_c7(
        self,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsPipelineOpportunity], AnalyticsGetOpportunityInPipeline139Fd0C7ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/opportunities/analytics/pipelines"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[RFC3339DateTime | None]("start", start),
                param[RFC3339DateTime | None]("end", end),
                param[int | None]("dateType", date_type),
                param[int | None]("valueType", value_type),
                param[int | None]("probabilityValue", probability_value),
                param[str | None]("probabilityOperation", probability_operation),
                param[float | None]("amountValue", amount_value),
                param[str | None]("amountOperation", amount_operation),
                param[bool | None]("omitPrivate", omit_private),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("userIds", user_ids),
                param[list[str] | None]("stageIds", stage_ids),
                param[list[str] | None]("pickListItemIds", pick_list_item_ids),
                param[list[str] | None]("statuses", statuses),
            ),
            decoder=json_decoder[list[ActWebApiModelsAnalyticsPipelineOpportunity]],
            error_mapper=analytics_get_opportunity_in_pipeline139_fd0_c7_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_in_pipeline_28599_da0(
        self,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsPipelineOpportunity], AnalyticsGetOpportunityInPipeline28599Da0ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/analytics/pipeline"),
            query_params=[
                param[RFC3339DateTime | None]("start", start),
                param[RFC3339DateTime | None]("end", end),
                param[int | None]("dateType", date_type),
                param[int | None]("valueType", value_type),
                param[int | None]("probabilityValue", probability_value),
                param[str | None]("probabilityOperation", probability_operation),
                param[float | None]("amountValue", amount_value),
                param[str | None]("amountOperation", amount_operation),
                param[bool | None]("omitPrivate", omit_private),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("userIds", user_ids),
                param[list[str] | None]("stageIds", stage_ids),
                param[list[str] | None]("pickListItemIds", pick_list_item_ids),
                param[list[str] | None]("statuses", statuses),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsPipelineOpportunity]],
            error_mapper=analytics_get_opportunity_in_pipeline28599_da0_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_revenue_versus_cost_d5_aa80_a8(
        self,
        *,
        product_ids: list[str] | None = None,
        args_interval: ArgsIntervalOrStr | None = None,
        args_start: RFC3339DateTime | None = None,
        args_end: RFC3339DateTime | None = None,
        args_fiscal_year_start: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsPeriodicRevenueAndCost], AnalyticsGetOpportunityRevenueVersusCostD5Aa80A8ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            product_ids: Value sent with the request.
            args_interval: An intervening period of time.
            args_start: The start date that the period requesting.
            args_end: The end date that the period requesting.
            args_fiscal_year_start: The oppourtunity products that will be evaludated to generate the revenue data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/cost"),
            query_params=[
                param[list[str] | None]("productIds", product_ids),
                param[ArgsIntervalOrStr | None]("args.interval", args_interval),
                param[RFC3339DateTime | None]("args.start", args_start),
                param[RFC3339DateTime | None]("args.end", args_end),
                param[int | None]("args.fiscalYearStart", args_fiscal_year_start),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsPeriodicRevenueAndCost]],
            error_mapper=analytics_get_opportunity_revenue_versus_cost_d5_aa80_a8_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_sales_by_product_details_89_ce77_dd(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        product_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsSalesByProductDetail],
        AnalyticsGetOpportunitySalesByProductDetails89Ce77DdErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            product_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/sales-by-product-details"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[str]("productId", product_id),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsSalesByProductDetail]],
            error_mapper=analytics_get_opportunity_sales_by_product_details89_ce77_dd_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_sales_by_product_e254_ef71(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        product_ids: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsSalesByProduct], AnalyticsGetOpportunitySalesByProductE254Ef71ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            product_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/sales-by-product"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[list[str] | None]("productIds", product_ids),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsSalesByProduct]],
            error_mapper=analytics_get_opportunity_sales_by_product_e254_ef71_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_sales_by_rep_details_4_be7_ff32(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        user_id: str,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsSalesByRepDetail], AnalyticsGetOpportunitySalesByRepDetails4Be7Ff32ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            user_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/sales-by-rep-details"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[str]("userId", user_id),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsSalesByRepDetail]],
            error_mapper=analytics_get_opportunity_sales_by_rep_details4_be7_ff32_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_sales_by_rep_75_fc5215(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        user_ids: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsAnalyticsSalesByRep], AnalyticsGetOpportunitySalesByRep75Fc5215ErrorBody]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            user_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/sales-by-rep"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[list[str] | None]("userIds", user_ids),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsSalesByRep]],
            error_mapper=analytics_get_opportunity_sales_by_rep75_fc5215_error_mapper,
            request_options=request_options,
        )

    def analytics_get_opportunity_won_versus_lost_797_c4_a7_f(
        self, start: RFC3339DateTime, end: RFC3339DateTime, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsAnalyticsWonLostMetrics], AnalyticsGetOpportunityWonVersusLost797C4A7FErrorBody]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/won-lost"),
            query_params=[param[RFC3339DateTime]("start", start), param[RFC3339DateTime]("end", end)],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsWonLostMetrics]],
            error_mapper=analytics_get_opportunity_won_versus_lost797_c4_a7_f_error_mapper,
            request_options=request_options,
        )

    def analytics_get_top_open_opportunities_19_fbf97_e(
        self,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        max_: int | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsPipelineOpportunity], AnalyticsGetTopOpenOpportunities19Fbf97EErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            max_: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/analytics/top-open"),
            query_params=[
                param[RFC3339DateTime | None]("start", start),
                param[RFC3339DateTime | None]("end", end),
                param[int | None]("dateType", date_type),
                param[int | None]("valueType", value_type),
                param[int | None]("probabilityValue", probability_value),
                param[str | None]("probabilityOperation", probability_operation),
                param[float | None]("amountValue", amount_value),
                param[str | None]("amountOperation", amount_operation),
                param[bool | None]("omitPrivate", omit_private),
                param[int | None]("max", max_),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("userIds", user_ids),
                param[list[str] | None]("stageIds", stage_ids),
                param[list[str] | None]("pickListItemIds", pick_list_item_ids),
                param[list[str] | None]("statuses", statuses),
            ],
            decoder=json_decoder[list[ActWebApiModelsAnalyticsPipelineOpportunity]],
            error_mapper=analytics_get_top_open_opportunities19_fbf97_e_error_mapper,
            request_options=request_options,
        )


class AsyncAnalyticsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def analytics_get_activity_by_user_details_703_ca4_fb(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        type_ids: list[str],
        user_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsUserActivityDetail], AnalyticsGetActivityByUserDetails703Ca4FbErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            type_ids: Value sent with the request.
            user_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/activities/analytics/activity-by-user-details"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[list[str]]("typeIds", type_ids),
                param[str]("userId", user_id),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsUserActivityDetail]],
            error_mapper=analytics_get_activity_by_user_details703_ca4_fb_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_activity_by_user_ee78_d56_b(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsAnalyticsUserActivityCount], AnalyticsGetActivityByUserEe78D56BErrorBody]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/activities/analytics/activity-by-user"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("userIds", user_ids),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsUserActivityCount]],
            error_mapper=analytics_get_activity_by_user_ee78_d56_b_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_campaign_lead_info_e08_ec92_c(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        statuses: list[str] | None = None,
        user_ids: list[str] | None = None,
        campaign_ids: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsAnalyticsCampaignLeadInfo], AnalyticsGetCampaignLeadInfoE08Ec92CErrorBody]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            statuses: Value sent with the request.
            user_ids: Value sent with the request.
            campaign_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/emarketing/analytics/campaign-lead-info"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[list[str] | None]("statuses", statuses),
                param[list[str] | None]("userIds", user_ids),
                param[list[str] | None]("campaignIds", campaign_ids),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsCampaignLeadInfo]],
            error_mapper=analytics_get_campaign_lead_info_e08_ec92_c_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_campaign_leads_417_af467(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsAnalyticsMarketingLead], AnalyticsGetCampaignLeads417Af467ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/emarketing/analytics/campaign-leads"),
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsMarketingLead]],
            error_mapper=analytics_get_campaign_leads417_af467_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_campaign_results_0_f89_cfc0(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        campaign_ids: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsAnalyticsCampaignResult], AnalyticsGetCampaignResults0F89Cfc0ErrorBody]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            campaign_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/emarketing/analytics/campaign-results"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[list[str] | None]("campaignIds", campaign_ids),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsCampaignResult]],
            error_mapper=analytics_get_campaign_results0_f89_cfc0_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_campaign_sent_4_b94_d20_e(
        self, start: RFC3339DateTime, end: RFC3339DateTime, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsAnalyticsCampaignInfo], AnalyticsGetCampaignSent4B94D20EErrorBody]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/emarketing/analytics/campaign-sent"),
            query_params=[param[RFC3339DateTime]("start", start), param[RFC3339DateTime]("end", end)],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsCampaignInfo]],
            error_mapper=analytics_get_campaign_sent4_b94_d20_e_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_custom_data_details_ae15_b56_b(
        self,
        entityname: str,
        field: str,
        field_value: str,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsAnalyticsCustomData, AnalyticsGetCustomDataDetailsAe15B56BErrorBody]:
        """Send a ``GET`` request.

        Args:
            entityname: Value sent with the request.
            field: Value sent with the request.
            field_value: Value sent with the request.
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/{entityname}/analytics/query-details"),
            path_params=[param[str]("entityname", entityname)],
            query_params=[
                param[str]("field", field),
                param[str]("fieldValue", field_value),
                param[RFC3339DateTime | None]("start", start),
                param[RFC3339DateTime | None]("end", end),
                param[int | None]("dateType", date_type),
                param[int | None]("valueType", value_type),
                param[int | None]("probabilityValue", probability_value),
                param[str | None]("probabilityOperation", probability_operation),
                param[float | None]("amountValue", amount_value),
                param[str | None]("amountOperation", amount_operation),
                param[bool | None]("omitPrivate", omit_private),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("userIds", user_ids),
                param[list[str] | None]("stageIds", stage_ids),
                param[list[str] | None]("pickListItemIds", pick_list_item_ids),
                param[list[str] | None]("statuses", statuses),
            ],
            decoder=async_json_decoder[ActWebApiModelsAnalyticsCustomData],
            error_mapper=analytics_get_custom_data_details_ae15_b56_b_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_custom_data_b83_cb8_c8(
        self,
        entityname: str,
        field: str,
        operation: str,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsAnalyticsCustomData, AnalyticsGetCustomDataB83Cb8C8ErrorBody]:
        """Send a ``GET`` request.

        Args:
            entityname: Value sent with the request.
            field: Value sent with the request.
            operation: Value sent with the request.
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/{entityname}/analytics/query"),
            path_params=[param[str]("entityname", entityname)],
            query_params=[
                param[str]("field", field),
                param[str]("operation", operation),
                param[RFC3339DateTime | None]("start", start),
                param[RFC3339DateTime | None]("end", end),
                param[int | None]("dateType", date_type),
                param[int | None]("valueType", value_type),
                param[int | None]("probabilityValue", probability_value),
                param[str | None]("probabilityOperation", probability_operation),
                param[float | None]("amountValue", amount_value),
                param[str | None]("amountOperation", amount_operation),
                param[bool | None]("omitPrivate", omit_private),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("userIds", user_ids),
                param[list[str] | None]("stageIds", stage_ids),
                param[list[str] | None]("pickListItemIds", pick_list_item_ids),
                param[list[str] | None]("statuses", statuses),
            ],
            decoder=async_json_decoder[ActWebApiModelsAnalyticsCustomData],
            error_mapper=analytics_get_custom_data_b83_cb8_c8_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_emarketing_history_1_fecbf61(
        self, start: RFC3339DateTime, end: RFC3339DateTime, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsAnalyticsEmarketingHistory, AnalyticsGetEmarketingHistory1Fecbf61ErrorBody]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/emarketing/analytics/history"),
            query_params=[param[RFC3339DateTime]("start", start), param[RFC3339DateTime]("end", end)],
            decoder=async_json_decoder[ActWebApiModelsAnalyticsEmarketingHistory],
            error_mapper=analytics_get_emarketing_history1_fecbf61_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_kpi_data_4_dfff7_fb(
        self,
        group_name: str,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsAnalyticsKpiData, AnalyticsGetKpiData4Dfff7FbErrorBody]:
        """Send a ``GET`` request.

        Args:
            group_name: Value sent with the request.
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/analytics/kpi"),
            query_params=[
                param[str]("groupName", group_name),
                param[RFC3339DateTime | None]("start", start),
                param[RFC3339DateTime | None]("end", end),
                param[int | None]("dateType", date_type),
                param[int | None]("valueType", value_type),
                param[int | None]("probabilityValue", probability_value),
                param[str | None]("probabilityOperation", probability_operation),
                param[float | None]("amountValue", amount_value),
                param[str | None]("amountOperation", amount_operation),
                param[bool | None]("omitPrivate", omit_private),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("userIds", user_ids),
                param[list[str] | None]("stageIds", stage_ids),
                param[list[str] | None]("pickListItemIds", pick_list_item_ids),
                param[list[str] | None]("statuses", statuses),
            ],
            decoder=async_json_decoder[ActWebApiModelsAnalyticsKpiData],
            error_mapper=analytics_get_kpi_data4_dfff7_fb_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_limited_task_list_activities_65_ecb9_f3(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        max_: int | None = None,
        type_ids: list[str] | None = None,
        priority_ids: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsTaskListActivity], AnalyticsGetLimitedTaskListActivities65Ecb9F3ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            max_: Value sent with the request.
            type_ids: Value sent with the request.
            priority_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/activities/analytics/task-list"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[int | None]("max", max_),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("priorityIds", priority_ids),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsTaskListActivity]],
            error_mapper=analytics_get_limited_task_list_activities65_ecb9_f3_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_actual_versus_predicted_revenue_3_dbfebce(
        self,
        *,
        args_interval: ArgsIntervalOrStr | None = None,
        args_start: RFC3339DateTime | None = None,
        args_end: RFC3339DateTime | None = None,
        args_fiscal_year_start: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsPeriodicActualAndPredictedRevenue],
        AnalyticsGetOpportunityActualVersusPredictedRevenue3DbfebceErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            args_interval: An intervening period of time.
            args_start: The start date that the period requesting.
            args_end: The end date that the period requesting.
            args_fiscal_year_start: The oppourtunity products that will be evaludated to generate the revenue data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/actual-predicted"),
            query_params=[
                param[ArgsIntervalOrStr | None]("args.interval", args_interval),
                param[RFC3339DateTime | None]("args.start", args_start),
                param[RFC3339DateTime | None]("args.end", args_end),
                param[int | None]("args.fiscalYearStart", args_fiscal_year_start),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsPeriodicActualAndPredictedRevenue]],
            error_mapper=analytics_get_opportunity_actual_versus_predicted_revenue3_dbfebce_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_average_time_in_stage_dcae7_dc3(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        stage_ids: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsTimeInStage], AnalyticsGetOpportunityAverageTimeInStageDcae7Dc3ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            stage_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/stage-time"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[list[str] | None]("stageIds", stage_ids),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsTimeInStage]],
            error_mapper=analytics_get_opportunity_average_time_in_stage_dcae7_dc3_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_close_reason_count_abe6_c32_d(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        status: StatusOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsCloseReasonCount], AnalyticsGetOpportunityCloseReasonCountAbe6C32DErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            status: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/close-reason"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[StatusOrStr]("status", status),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsCloseReasonCount]],
            error_mapper=analytics_get_opportunity_close_reason_count_abe6_c32_d_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_close_reason_details_6_bba1207(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        status: StatusOrStr,
        close_reason: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsCloseReasonDetails], AnalyticsGetOpportunityCloseReasonDetails6Bba1207ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            status: Value sent with the request.
            close_reason: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/close-reason-details"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[StatusOrStr]("status", status),
                param[str]("closeReason", close_reason),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsCloseReasonDetails]],
            error_mapper=analytics_get_opportunity_close_reason_details6_bba1207_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_count_by_stages_cd8840_ae(
        self,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsOpportunityStageCount], AnalyticsGetOpportunityCountByStagesCd8840AeErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/stages/analytics/opportunity-count"),
            query_params=[
                param[RFC3339DateTime | None]("start", start),
                param[RFC3339DateTime | None]("end", end),
                param[int | None]("dateType", date_type),
                param[int | None]("valueType", value_type),
                param[int | None]("probabilityValue", probability_value),
                param[str | None]("probabilityOperation", probability_operation),
                param[float | None]("amountValue", amount_value),
                param[str | None]("amountOperation", amount_operation),
                param[bool | None]("omitPrivate", omit_private),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("userIds", user_ids),
                param[list[str] | None]("stageIds", stage_ids),
                param[list[str] | None]("pickListItemIds", pick_list_item_ids),
                param[list[str] | None]("statuses", statuses),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsOpportunityStageCount]],
            error_mapper=analytics_get_opportunity_count_by_stages_cd8840_ae_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_forecast_by_product_details_e8_be0_dd8(
        self, product_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsForecastByProductDetail],
        AnalyticsGetOpportunityForecastByProductDetailsE8Be0Dd8ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            product_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/forecast-by-product-details"),
            query_params=[param[str]("productId", product_id)],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsForecastByProductDetail]],
            error_mapper=analytics_get_opportunity_forecast_by_product_details_e8_be0_dd8_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_forecast_by_product_6_a5_f800_e(
        self, *, product_ids: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsForecastByProduct], AnalyticsGetOpportunityForecastByProduct6A5F800EErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            product_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/forecast-by-product"),
            query_params=[param[list[str] | None]("productIds", product_ids)],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsForecastByProduct]],
            error_mapper=analytics_get_opportunity_forecast_by_product6_a5_f800_e_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_forecast_by_rep_details_987464_ae(
        self, user_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsForecastByRepDetail], AnalyticsGetOpportunityForecastByRepDetails987464AeErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            user_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/forecast-by-rep-details"),
            query_params=[param[str]("userId", user_id)],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsForecastByRepDetail]],
            error_mapper=analytics_get_opportunity_forecast_by_rep_details987464_ae_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_forecast_by_rep_f4797_d7_a(
        self, *, user_ids: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsAnalyticsForecastByRep], AnalyticsGetOpportunityForecastByRepF4797D7AErrorBody]:
        """Send a ``GET`` request.

        Args:
            user_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/forecast-by-rep"),
            query_params=[param[list[str] | None]("userIds", user_ids)],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsForecastByRep]],
            error_mapper=analytics_get_opportunity_forecast_by_rep_f4797_d7_a_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_in_pipeline_139_fd0_c7(
        self,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsPipelineOpportunity], AnalyticsGetOpportunityInPipeline139Fd0C7ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/opportunities/analytics/pipelines"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[RFC3339DateTime | None]("start", start),
                param[RFC3339DateTime | None]("end", end),
                param[int | None]("dateType", date_type),
                param[int | None]("valueType", value_type),
                param[int | None]("probabilityValue", probability_value),
                param[str | None]("probabilityOperation", probability_operation),
                param[float | None]("amountValue", amount_value),
                param[str | None]("amountOperation", amount_operation),
                param[bool | None]("omitPrivate", omit_private),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("userIds", user_ids),
                param[list[str] | None]("stageIds", stage_ids),
                param[list[str] | None]("pickListItemIds", pick_list_item_ids),
                param[list[str] | None]("statuses", statuses),
            ),
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsPipelineOpportunity]],
            error_mapper=analytics_get_opportunity_in_pipeline139_fd0_c7_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_in_pipeline_28599_da0(
        self,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsPipelineOpportunity], AnalyticsGetOpportunityInPipeline28599Da0ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/analytics/pipeline"),
            query_params=[
                param[RFC3339DateTime | None]("start", start),
                param[RFC3339DateTime | None]("end", end),
                param[int | None]("dateType", date_type),
                param[int | None]("valueType", value_type),
                param[int | None]("probabilityValue", probability_value),
                param[str | None]("probabilityOperation", probability_operation),
                param[float | None]("amountValue", amount_value),
                param[str | None]("amountOperation", amount_operation),
                param[bool | None]("omitPrivate", omit_private),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("userIds", user_ids),
                param[list[str] | None]("stageIds", stage_ids),
                param[list[str] | None]("pickListItemIds", pick_list_item_ids),
                param[list[str] | None]("statuses", statuses),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsPipelineOpportunity]],
            error_mapper=analytics_get_opportunity_in_pipeline28599_da0_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_revenue_versus_cost_d5_aa80_a8(
        self,
        *,
        product_ids: list[str] | None = None,
        args_interval: ArgsIntervalOrStr | None = None,
        args_start: RFC3339DateTime | None = None,
        args_end: RFC3339DateTime | None = None,
        args_fiscal_year_start: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsPeriodicRevenueAndCost], AnalyticsGetOpportunityRevenueVersusCostD5Aa80A8ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            product_ids: Value sent with the request.
            args_interval: An intervening period of time.
            args_start: The start date that the period requesting.
            args_end: The end date that the period requesting.
            args_fiscal_year_start: The oppourtunity products that will be evaludated to generate the revenue data.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/cost"),
            query_params=[
                param[list[str] | None]("productIds", product_ids),
                param[ArgsIntervalOrStr | None]("args.interval", args_interval),
                param[RFC3339DateTime | None]("args.start", args_start),
                param[RFC3339DateTime | None]("args.end", args_end),
                param[int | None]("args.fiscalYearStart", args_fiscal_year_start),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsPeriodicRevenueAndCost]],
            error_mapper=analytics_get_opportunity_revenue_versus_cost_d5_aa80_a8_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_sales_by_product_details_89_ce77_dd(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        product_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsSalesByProductDetail],
        AnalyticsGetOpportunitySalesByProductDetails89Ce77DdErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            product_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/sales-by-product-details"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[str]("productId", product_id),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsSalesByProductDetail]],
            error_mapper=analytics_get_opportunity_sales_by_product_details89_ce77_dd_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_sales_by_product_e254_ef71(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        product_ids: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsSalesByProduct], AnalyticsGetOpportunitySalesByProductE254Ef71ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            product_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/sales-by-product"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[list[str] | None]("productIds", product_ids),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsSalesByProduct]],
            error_mapper=analytics_get_opportunity_sales_by_product_e254_ef71_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_sales_by_rep_details_4_be7_ff32(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        user_id: str,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsSalesByRepDetail], AnalyticsGetOpportunitySalesByRepDetails4Be7Ff32ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            user_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/sales-by-rep-details"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[str]("userId", user_id),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsSalesByRepDetail]],
            error_mapper=analytics_get_opportunity_sales_by_rep_details4_be7_ff32_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_sales_by_rep_75_fc5215(
        self,
        start: RFC3339DateTime,
        end: RFC3339DateTime,
        *,
        user_ids: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsAnalyticsSalesByRep], AnalyticsGetOpportunitySalesByRep75Fc5215ErrorBody]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            user_ids: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/sales-by-rep"),
            query_params=[
                param[RFC3339DateTime]("start", start),
                param[RFC3339DateTime]("end", end),
                param[list[str] | None]("userIds", user_ids),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsSalesByRep]],
            error_mapper=analytics_get_opportunity_sales_by_rep75_fc5215_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_opportunity_won_versus_lost_797_c4_a7_f(
        self, start: RFC3339DateTime, end: RFC3339DateTime, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsAnalyticsWonLostMetrics], AnalyticsGetOpportunityWonVersusLost797C4A7FErrorBody]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/analytics/revenue/won-lost"),
            query_params=[param[RFC3339DateTime]("start", start), param[RFC3339DateTime]("end", end)],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsWonLostMetrics]],
            error_mapper=analytics_get_opportunity_won_versus_lost797_c4_a7_f_error_mapper,
            request_options=request_options,
        )

    async def analytics_get_top_open_opportunities_19_fbf97_e(
        self,
        *,
        start: RFC3339DateTime | None = None,
        end: RFC3339DateTime | None = None,
        date_type: int | None = None,
        value_type: int | None = None,
        probability_value: int | None = None,
        probability_operation: str | None = None,
        amount_value: float | None = None,
        amount_operation: str | None = None,
        omit_private: bool | None = None,
        max_: int | None = None,
        type_ids: list[str] | None = None,
        user_ids: list[str] | None = None,
        stage_ids: list[str] | None = None,
        pick_list_item_ids: list[str] | None = None,
        statuses: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsAnalyticsPipelineOpportunity], AnalyticsGetTopOpenOpportunities19Fbf97EErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            start: Value sent with the request.
            end: Value sent with the request.
            date_type: Value sent with the request.
            value_type: Value sent with the request.
            probability_value: Value sent with the request.
            probability_operation: Value sent with the request.
            amount_value: Value sent with the request.
            amount_operation: Value sent with the request.
            omit_private: Value sent with the request.
            max_: Value sent with the request.
            type_ids: Value sent with the request.
            user_ids: Value sent with the request.
            stage_ids: Value sent with the request.
            pick_list_item_ids: Value sent with the request.
            statuses: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/analytics/top-open"),
            query_params=[
                param[RFC3339DateTime | None]("start", start),
                param[RFC3339DateTime | None]("end", end),
                param[int | None]("dateType", date_type),
                param[int | None]("valueType", value_type),
                param[int | None]("probabilityValue", probability_value),
                param[str | None]("probabilityOperation", probability_operation),
                param[float | None]("amountValue", amount_value),
                param[str | None]("amountOperation", amount_operation),
                param[bool | None]("omitPrivate", omit_private),
                param[int | None]("max", max_),
                param[list[str] | None]("typeIds", type_ids),
                param[list[str] | None]("userIds", user_ids),
                param[list[str] | None]("stageIds", stage_ids),
                param[list[str] | None]("pickListItemIds", pick_list_item_ids),
                param[list[str] | None]("statuses", statuses),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsAnalyticsPipelineOpportunity]],
            error_mapper=analytics_get_top_open_opportunities19_fbf97_e_error_mapper,
            request_options=request_options,
        )
