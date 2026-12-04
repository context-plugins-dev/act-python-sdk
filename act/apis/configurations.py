from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_json_decoder,
    form_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.configurations_delete_analytic_configuration_insight_view_definitions49_fef34_f_error import (
    ConfigurationsDeleteAnalyticConfigurationInsightViewDefinitions49Fef34FErrorBody,
    configurations_delete_analytic_configuration_insight_view_definitions49_fef34_f_error_mapper,
)
from ..errors.configurations_delete_analytic_configuration_my_act_view_definitions09_b0834_e_error import (
    ConfigurationsDeleteAnalyticConfigurationMyActViewDefinitions09B0834EErrorBody,
    configurations_delete_analytic_configuration_my_act_view_definitions09_b0834_e_error_mapper,
)
from ..errors.configurations_get_analytic_configuration_insight_view_definitions393_bfedd_error import (
    ConfigurationsGetAnalyticConfigurationInsightViewDefinitions393BfeddErrorBody,
    configurations_get_analytic_configuration_insight_view_definitions393_bfedd_error_mapper,
)
from ..errors.configurations_get_analytic_configuration_kpi_view_definitions8_c0032_c7_error import (
    ConfigurationsGetAnalyticConfigurationKpiViewDefinitions8C0032C7ErrorBody,
    configurations_get_analytic_configuration_kpi_view_definitions8_c0032_c7_error_mapper,
)
from ..errors.configurations_get_analytic_configuration_my_act_view_definitions64469_cb9_error import (
    ConfigurationsGetAnalyticConfigurationMyActViewDefinitions64469Cb9ErrorBody,
    configurations_get_analytic_configuration_my_act_view_definitions64469_cb9_error_mapper,
)
from ..errors.configurations_get_analytic_configuration_opportunity_pipeline_view_settings6_aeeaaa0_error import (
    ConfigurationsGetAnalyticConfigurationOpportunityPipelineViewSettings6Aeeaaa0ErrorBody,
    configurations_get_analytic_configuration_opportunity_pipeline_view_settings6_aeeaaa0_error_mapper,
)
from ..errors.configurations_put_analytic_configuration_insight_view_definitions_d6450485_error import (
    ConfigurationsPutAnalyticConfigurationInsightViewDefinitionsD6450485ErrorBody,
    configurations_put_analytic_configuration_insight_view_definitions_d6450485_error_mapper,
)
from ..errors.configurations_put_analytic_configuration_kpi_view_definitions7_f2_f92_d8_error import (
    ConfigurationsPutAnalyticConfigurationKpiViewDefinitions7F2F92D8ErrorBody,
    configurations_put_analytic_configuration_kpi_view_definitions7_f2_f92_d8_error_mapper,
)
from ..errors.configurations_put_analytic_configuration_my_act_view_definitions63_cd19_dc_error import (
    ConfigurationsPutAnalyticConfigurationMyActViewDefinitions63Cd19DcErrorBody,
    configurations_put_analytic_configuration_my_act_view_definitions63_cd19_dc_error_mapper,
)
from ..errors.configurations_put_analytic_configuration_opportunity_pipeline_view_settings6_b0_fe79_a_error import (
    ConfigurationsPutAnalyticConfigurationOpportunityPipelineViewSettings6B0Fe79AErrorBody,
    configurations_put_analytic_configuration_opportunity_pipeline_view_settings6_b0_fe79_a_error_mapper,
)
from ..models.act_web_api_models_configuration_configuration_definition import (
    ActWebApiModelsConfigurationConfigurationDefinition,
)
from ..models.act_web_api_models_users_opportunity_pipeline_view_settings import (
    ActWebApiModelsUsersOpportunityPipelineViewSettings,
)
from ..server.server import Server


class Configurations:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = ConfigurationsWithRawResponse(client, server)

    def configurations_delete_analytic_configuration_insight_view_definitions_49_fef34_f(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.configurations_delete_analytic_configuration_insight_view_definitions_49_fef34_f(
                request_options=request_options
            ),
        )

    def configurations_delete_analytic_configuration_my_act_view_definitions_09_b0834_e(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.configurations_delete_analytic_configuration_my_act_view_definitions_09_b0834_e(
                request_options=request_options
            ),
        )

    def configurations_get_analytic_configuration_insight_view_definitions_393_bfedd(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsConfigurationConfigurationDefinition:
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
            self._with_raw_response.configurations_get_analytic_configuration_insight_view_definitions_393_bfedd(
                request_options=request_options
            ),
        )

    def configurations_get_analytic_configuration_kpi_view_definitions_8_c0032_c7(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsConfigurationConfigurationDefinition:
        """Send a ``GET`` request.

        Args:
            name: The kpi view container name.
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
            self._with_raw_response.configurations_get_analytic_configuration_kpi_view_definitions_8_c0032_c7(
                name, request_options=request_options
            ),
        )

    def configurations_get_analytic_configuration_my_act_view_definitions_64469_cb9(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsConfigurationConfigurationDefinition:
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
            self._with_raw_response.configurations_get_analytic_configuration_my_act_view_definitions_64469_cb9(
                request_options=request_options
            ),
        )

    def configurations_get_analytic_configuration_opportunity_pipeline_view_settings_6_aeeaaa0(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUsersOpportunityPipelineViewSettings:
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
            self._with_raw_response.configurations_get_analytic_configuration_opportunity_pipeline_view_settings_6_aeeaaa0(
                request_options=request_options
            ),
        )

    def configurations_put_analytic_configuration_insight_view_definitions_d6450485(
        self,
        *,
        user_id: str | None = None,
        definition: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            user_id: The unique identifier (id) for the user.
            definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.configurations_put_analytic_configuration_insight_view_definitions_d6450485(
                user_id=user_id, definition=definition, request_options=request_options
            ),
        )

    def configurations_put_analytic_configuration_kpi_view_definitions_7_f2_f92_d8(
        self,
        name: str,
        *,
        user_id: str | None = None,
        definition: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            name: The kpi container name
            user_id: The unique identifier (id) for the user.
            definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.configurations_put_analytic_configuration_kpi_view_definitions_7_f2_f92_d8(
                name, user_id=user_id, definition=definition, request_options=request_options
            ),
        )

    def configurations_put_analytic_configuration_my_act_view_definitions_63_cd19_dc(
        self,
        *,
        user_id: str | None = None,
        definition: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            user_id: The unique identifier (id) for the user.
            definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.configurations_put_analytic_configuration_my_act_view_definitions_63_cd19_dc(
                user_id=user_id, definition=definition, request_options=request_options
            ),
        )

    def configurations_put_analytic_configuration_opportunity_pipeline_view_settings_6_b0_fe79_a(
        self,
        *,
        user_id: str | None = None,
        settings_definition: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            user_id: The unique identifier (id) the user.
            settings_definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.configurations_put_analytic_configuration_opportunity_pipeline_view_settings_6_b0_fe79_a(
                user_id=user_id, settings_definition=settings_definition, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ConfigurationsWithRawResponse:
        return self._with_raw_response


class AsyncConfigurations:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncConfigurationsWithRawResponse(client, server)

    async def configurations_delete_analytic_configuration_insight_view_definitions_49_fef34_f(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.configurations_delete_analytic_configuration_insight_view_definitions_49_fef34_f(
                request_options=request_options
            ),
        )

    async def configurations_delete_analytic_configuration_my_act_view_definitions_09_b0834_e(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.configurations_delete_analytic_configuration_my_act_view_definitions_09_b0834_e(
                request_options=request_options
            ),
        )

    async def configurations_get_analytic_configuration_insight_view_definitions_393_bfedd(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsConfigurationConfigurationDefinition:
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
            await self._with_raw_response.configurations_get_analytic_configuration_insight_view_definitions_393_bfedd(
                request_options=request_options
            ),
        )

    async def configurations_get_analytic_configuration_kpi_view_definitions_8_c0032_c7(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsConfigurationConfigurationDefinition:
        """Send a ``GET`` request.

        Args:
            name: The kpi view container name.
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
            await self._with_raw_response.configurations_get_analytic_configuration_kpi_view_definitions_8_c0032_c7(
                name, request_options=request_options
            ),
        )

    async def configurations_get_analytic_configuration_my_act_view_definitions_64469_cb9(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsConfigurationConfigurationDefinition:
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
            await self._with_raw_response.configurations_get_analytic_configuration_my_act_view_definitions_64469_cb9(
                request_options=request_options
            ),
        )

    async def configurations_get_analytic_configuration_opportunity_pipeline_view_settings_6_aeeaaa0(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUsersOpportunityPipelineViewSettings:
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
            await self._with_raw_response.configurations_get_analytic_configuration_opportunity_pipeline_view_settings_6_aeeaaa0(
                request_options=request_options
            ),
        )

    async def configurations_put_analytic_configuration_insight_view_definitions_d6450485(
        self,
        *,
        user_id: str | None = None,
        definition: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            user_id: The unique identifier (id) for the user.
            definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.configurations_put_analytic_configuration_insight_view_definitions_d6450485(
                user_id=user_id, definition=definition, request_options=request_options
            ),
        )

    async def configurations_put_analytic_configuration_kpi_view_definitions_7_f2_f92_d8(
        self,
        name: str,
        *,
        user_id: str | None = None,
        definition: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            name: The kpi container name
            user_id: The unique identifier (id) for the user.
            definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.configurations_put_analytic_configuration_kpi_view_definitions_7_f2_f92_d8(
                name, user_id=user_id, definition=definition, request_options=request_options
            ),
        )

    async def configurations_put_analytic_configuration_my_act_view_definitions_63_cd19_dc(
        self,
        *,
        user_id: str | None = None,
        definition: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            user_id: The unique identifier (id) for the user.
            definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.configurations_put_analytic_configuration_my_act_view_definitions_63_cd19_dc(
                user_id=user_id, definition=definition, request_options=request_options
            ),
        )

    async def configurations_put_analytic_configuration_opportunity_pipeline_view_settings_6_b0_fe79_a(
        self,
        *,
        user_id: str | None = None,
        settings_definition: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            user_id: The unique identifier (id) the user.
            settings_definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.configurations_put_analytic_configuration_opportunity_pipeline_view_settings_6_b0_fe79_a(
                user_id=user_id, settings_definition=settings_definition, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncConfigurationsWithRawResponse:
        return self._with_raw_response


class ConfigurationsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def configurations_delete_analytic_configuration_insight_view_definitions_49_fef34_f(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ConfigurationsDeleteAnalyticConfigurationInsightViewDefinitions49Fef34FErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/analytics/definitions/insight-views"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=configurations_delete_analytic_configuration_insight_view_definitions49_fef34_f_error_mapper,
            request_options=request_options,
        )

    def configurations_delete_analytic_configuration_my_act_view_definitions_09_b0834_e(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ConfigurationsDeleteAnalyticConfigurationMyActViewDefinitions09B0834EErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/analytics/definitions/myact-views"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=configurations_delete_analytic_configuration_my_act_view_definitions09_b0834_e_error_mapper,
            request_options=request_options,
        )

    def configurations_get_analytic_configuration_insight_view_definitions_393_bfedd(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsConfigurationConfigurationDefinition,
        ConfigurationsGetAnalyticConfigurationInsightViewDefinitions393BfeddErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/analytics/definitions/insight-views"),
            decoder=json_decoder[ActWebApiModelsConfigurationConfigurationDefinition],
            error_mapper=configurations_get_analytic_configuration_insight_view_definitions393_bfedd_error_mapper,
            request_options=request_options,
        )

    def configurations_get_analytic_configuration_kpi_view_definitions_8_c0032_c7(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsConfigurationConfigurationDefinition,
        ConfigurationsGetAnalyticConfigurationKpiViewDefinitions8C0032C7ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            name: The kpi view container name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/analytics/definitions/kpi-views/{name}"),
            path_params=[param[str]("name", name)],
            decoder=json_decoder[ActWebApiModelsConfigurationConfigurationDefinition],
            error_mapper=configurations_get_analytic_configuration_kpi_view_definitions8_c0032_c7_error_mapper,
            request_options=request_options,
        )

    def configurations_get_analytic_configuration_my_act_view_definitions_64469_cb9(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsConfigurationConfigurationDefinition,
        ConfigurationsGetAnalyticConfigurationMyActViewDefinitions64469Cb9ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/analytics/definitions/myact-views"),
            decoder=json_decoder[ActWebApiModelsConfigurationConfigurationDefinition],
            error_mapper=configurations_get_analytic_configuration_my_act_view_definitions64469_cb9_error_mapper,
            request_options=request_options,
        )

    def configurations_get_analytic_configuration_opportunity_pipeline_view_settings_6_aeeaaa0(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsUsersOpportunityPipelineViewSettings,
        ConfigurationsGetAnalyticConfigurationOpportunityPipelineViewSettings6Aeeaaa0ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/analytics/settings/opportunity-pipeline"),
            decoder=json_decoder[ActWebApiModelsUsersOpportunityPipelineViewSettings],
            error_mapper=configurations_get_analytic_configuration_opportunity_pipeline_view_settings6_aeeaaa0_error_mapper,
            request_options=request_options,
        )

    def configurations_put_analytic_configuration_insight_view_definitions_d6450485(
        self,
        *,
        user_id: str | None = None,
        definition: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ConfigurationsPutAnalyticConfigurationInsightViewDefinitionsD6450485ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            user_id: The unique identifier (id) for the user.
            definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/analytics/definitions/insight-views"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("userId", user_id), param[str | None]("definition", definition)),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=configurations_put_analytic_configuration_insight_view_definitions_d6450485_error_mapper,
            request_options=request_options,
        )

    def configurations_put_analytic_configuration_kpi_view_definitions_7_f2_f92_d8(
        self,
        name: str,
        *,
        user_id: str | None = None,
        definition: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ConfigurationsPutAnalyticConfigurationKpiViewDefinitions7F2F92D8ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            name: The kpi container name
            user_id: The unique identifier (id) for the user.
            definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/analytics/definitions/kpi-views/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("userId", user_id), param[str | None]("definition", definition)),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=configurations_put_analytic_configuration_kpi_view_definitions7_f2_f92_d8_error_mapper,
            request_options=request_options,
        )

    def configurations_put_analytic_configuration_my_act_view_definitions_63_cd19_dc(
        self,
        *,
        user_id: str | None = None,
        definition: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ConfigurationsPutAnalyticConfigurationMyActViewDefinitions63Cd19DcErrorBody]:
        """Send a ``PUT`` request.

        Args:
            user_id: The unique identifier (id) for the user.
            definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/analytics/definitions/myact-views"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("userId", user_id), param[str | None]("definition", definition)),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=configurations_put_analytic_configuration_my_act_view_definitions63_cd19_dc_error_mapper,
            request_options=request_options,
        )

    def configurations_put_analytic_configuration_opportunity_pipeline_view_settings_6_b0_fe79_a(
        self,
        *,
        user_id: str | None = None,
        settings_definition: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        dict[str, Any], ConfigurationsPutAnalyticConfigurationOpportunityPipelineViewSettings6B0Fe79AErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            user_id: The unique identifier (id) the user.
            settings_definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/analytics/settings/opportunity-pipeline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("userId", user_id), param[str | None]("settingsDefinition", settings_definition)
            ),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=configurations_put_analytic_configuration_opportunity_pipeline_view_settings6_b0_fe79_a_error_mapper,
            request_options=request_options,
        )


class AsyncConfigurationsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def configurations_delete_analytic_configuration_insight_view_definitions_49_fef34_f(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ConfigurationsDeleteAnalyticConfigurationInsightViewDefinitions49Fef34FErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/analytics/definitions/insight-views"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=configurations_delete_analytic_configuration_insight_view_definitions49_fef34_f_error_mapper,
            request_options=request_options,
        )

    async def configurations_delete_analytic_configuration_my_act_view_definitions_09_b0834_e(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ConfigurationsDeleteAnalyticConfigurationMyActViewDefinitions09B0834EErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/analytics/definitions/myact-views"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=configurations_delete_analytic_configuration_my_act_view_definitions09_b0834_e_error_mapper,
            request_options=request_options,
        )

    async def configurations_get_analytic_configuration_insight_view_definitions_393_bfedd(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsConfigurationConfigurationDefinition,
        ConfigurationsGetAnalyticConfigurationInsightViewDefinitions393BfeddErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/analytics/definitions/insight-views"),
            decoder=async_json_decoder[ActWebApiModelsConfigurationConfigurationDefinition],
            error_mapper=configurations_get_analytic_configuration_insight_view_definitions393_bfedd_error_mapper,
            request_options=request_options,
        )

    async def configurations_get_analytic_configuration_kpi_view_definitions_8_c0032_c7(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsConfigurationConfigurationDefinition,
        ConfigurationsGetAnalyticConfigurationKpiViewDefinitions8C0032C7ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            name: The kpi view container name.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/analytics/definitions/kpi-views/{name}"),
            path_params=[param[str]("name", name)],
            decoder=async_json_decoder[ActWebApiModelsConfigurationConfigurationDefinition],
            error_mapper=configurations_get_analytic_configuration_kpi_view_definitions8_c0032_c7_error_mapper,
            request_options=request_options,
        )

    async def configurations_get_analytic_configuration_my_act_view_definitions_64469_cb9(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsConfigurationConfigurationDefinition,
        ConfigurationsGetAnalyticConfigurationMyActViewDefinitions64469Cb9ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/analytics/definitions/myact-views"),
            decoder=async_json_decoder[ActWebApiModelsConfigurationConfigurationDefinition],
            error_mapper=configurations_get_analytic_configuration_my_act_view_definitions64469_cb9_error_mapper,
            request_options=request_options,
        )

    async def configurations_get_analytic_configuration_opportunity_pipeline_view_settings_6_aeeaaa0(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsUsersOpportunityPipelineViewSettings,
        ConfigurationsGetAnalyticConfigurationOpportunityPipelineViewSettings6Aeeaaa0ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/analytics/settings/opportunity-pipeline"),
            decoder=async_json_decoder[ActWebApiModelsUsersOpportunityPipelineViewSettings],
            error_mapper=configurations_get_analytic_configuration_opportunity_pipeline_view_settings6_aeeaaa0_error_mapper,
            request_options=request_options,
        )

    async def configurations_put_analytic_configuration_insight_view_definitions_d6450485(
        self,
        *,
        user_id: str | None = None,
        definition: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ConfigurationsPutAnalyticConfigurationInsightViewDefinitionsD6450485ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            user_id: The unique identifier (id) for the user.
            definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/analytics/definitions/insight-views"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("userId", user_id), param[str | None]("definition", definition)),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=configurations_put_analytic_configuration_insight_view_definitions_d6450485_error_mapper,
            request_options=request_options,
        )

    async def configurations_put_analytic_configuration_kpi_view_definitions_7_f2_f92_d8(
        self,
        name: str,
        *,
        user_id: str | None = None,
        definition: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ConfigurationsPutAnalyticConfigurationKpiViewDefinitions7F2F92D8ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            name: The kpi container name
            user_id: The unique identifier (id) for the user.
            definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/analytics/definitions/kpi-views/{name}"),
            path_params=[param[str]("name", name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("userId", user_id), param[str | None]("definition", definition)),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=configurations_put_analytic_configuration_kpi_view_definitions7_f2_f92_d8_error_mapper,
            request_options=request_options,
        )

    async def configurations_put_analytic_configuration_my_act_view_definitions_63_cd19_dc(
        self,
        *,
        user_id: str | None = None,
        definition: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ConfigurationsPutAnalyticConfigurationMyActViewDefinitions63Cd19DcErrorBody]:
        """Send a ``PUT`` request.

        Args:
            user_id: The unique identifier (id) for the user.
            definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/analytics/definitions/myact-views"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("userId", user_id), param[str | None]("definition", definition)),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=configurations_put_analytic_configuration_my_act_view_definitions63_cd19_dc_error_mapper,
            request_options=request_options,
        )

    async def configurations_put_analytic_configuration_opportunity_pipeline_view_settings_6_b0_fe79_a(
        self,
        *,
        user_id: str | None = None,
        settings_definition: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        dict[str, Any], ConfigurationsPutAnalyticConfigurationOpportunityPipelineViewSettings6B0Fe79AErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            user_id: The unique identifier (id) the user.
            settings_definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/analytics/settings/opportunity-pipeline"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("userId", user_id), param[str | None]("settingsDefinition", settings_definition)
            ),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=configurations_put_analytic_configuration_opportunity_pipeline_view_settings6_b0_fe79_a_error_mapper,
            request_options=request_options,
        )
