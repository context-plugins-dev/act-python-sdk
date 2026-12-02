from __future__ import annotations

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    async_json_decoder,
    json_decoder,
    param,
    unwrap,
)
from ..errors.history_types_get_deprecated_history_type_by_name3232927_f_error import (
    HistoryTypesGetDeprecatedHistoryTypeByName3232927FErrorBody,
    history_types_get_deprecated_history_type_by_name3232927_f_error_mapper,
)
from ..errors.history_types_get_deprecated_history_types76_f493_ab_error import (
    HistoryTypesGetDeprecatedHistoryTypes76F493AbErrorBody,
    history_types_get_deprecated_history_types76_f493_ab_error_mapper,
)
from ..errors.history_types_get_history_type_by_id4_e0_af16_e_error import (
    HistoryTypesGetHistoryTypeById4E0Af16EErrorBody,
    history_types_get_history_type_by_id4_e0_af16_e_error_mapper,
)
from ..errors.history_types_get_history_types2691_b741_error import (
    HistoryTypesGetHistoryTypes2691B741ErrorBody,
    history_types_get_history_types2691_b741_error_mapper,
)
from ..errors.history_types_get_history_types_by_task_type_id_c004_badf_error import (
    HistoryTypesGetHistoryTypesByTaskTypeIdC004BadfErrorBody,
    history_types_get_history_types_by_task_type_id_c004_badf_error_mapper,
)
from ..models.act_web_api_models_meta_data_type_codes_activity_type import ActWebApiModelsMetaDataTypeCodesActivityType
from ..models.act_web_api_models_meta_data_type_codes_history_type import ActWebApiModelsMetaDataTypeCodesHistoryType
from ..server.server import Server


class HistoryTypes:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = HistoryTypesWithRawResponse(client, server)

    def history_types_get_deprecated_history_type_by_name_3232927_f(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataTypeCodesActivityType]:
        """Send a ``GET`` request.

        Args:
            name: The name of the history document type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.history_types_get_deprecated_history_type_by_name_3232927_f(
                name, request_options=request_options
            ),
        )

    def history_types_get_deprecated_history_types_76_f493_ab(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataTypeCodesHistoryType]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.history_types_get_deprecated_history_types_76_f493_ab(
                request_options=request_options
            ),
        )

    def history_types_get_history_type_by_id_4_e0_af16_e(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsMetaDataTypeCodesHistoryType:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given history type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.history_types_get_history_type_by_id_4_e0_af16_e(
                id_, request_options=request_options
            ),
        )

    def history_types_get_history_types_by_task_type_id_c004_badf(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataTypeCodesHistoryType]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given activity type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.history_types_get_history_types_by_task_type_id_c004_badf(
                id_, request_options=request_options
            ),
        )

    def history_types_get_history_types_2691_b741(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataTypeCodesHistoryType]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.history_types_get_history_types_2691_b741(request_options=request_options)
        )

    @property
    def with_raw_response(self) -> HistoryTypesWithRawResponse:
        return self._with_raw_response


class AsyncHistoryTypes:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncHistoryTypesWithRawResponse(client, server)

    async def history_types_get_deprecated_history_type_by_name_3232927_f(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataTypeCodesActivityType]:
        """Send a ``GET`` request.

        Args:
            name: The name of the history document type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.history_types_get_deprecated_history_type_by_name_3232927_f(
                name, request_options=request_options
            ),
        )

    async def history_types_get_deprecated_history_types_76_f493_ab(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataTypeCodesHistoryType]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.history_types_get_deprecated_history_types_76_f493_ab(
                request_options=request_options
            ),
        )

    async def history_types_get_history_type_by_id_4_e0_af16_e(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsMetaDataTypeCodesHistoryType:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given history type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.history_types_get_history_type_by_id_4_e0_af16_e(
                id_, request_options=request_options
            ),
        )

    async def history_types_get_history_types_by_task_type_id_c004_badf(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataTypeCodesHistoryType]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given activity type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.history_types_get_history_types_by_task_type_id_c004_badf(
                id_, request_options=request_options
            ),
        )

    async def history_types_get_history_types_2691_b741(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataTypeCodesHistoryType]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.history_types_get_history_types_2691_b741(request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncHistoryTypesWithRawResponse:
        return self._with_raw_response


class HistoryTypesWithRawResponse(BaseRawResponse[RawClient, Server]):
    def history_types_get_deprecated_history_type_by_name_3232927_f(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMetaDataTypeCodesActivityType], HistoryTypesGetDeprecatedHistoryTypeByName3232927FErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            name: The name of the history document type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/historytypes/{name}"),
            path_params=[param[str]("name", name)],
            decoder=json_decoder[list[ActWebApiModelsMetaDataTypeCodesActivityType]],
            error_mapper=history_types_get_deprecated_history_type_by_name3232927_f_error_mapper,
            request_options=request_options,
        )

    def history_types_get_deprecated_history_types_76_f493_ab(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMetaDataTypeCodesHistoryType], HistoryTypesGetDeprecatedHistoryTypes76F493AbErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/historytypes"),
            decoder=json_decoder[list[ActWebApiModelsMetaDataTypeCodesHistoryType]],
            error_mapper=history_types_get_deprecated_history_types76_f493_ab_error_mapper,
            request_options=request_options,
        )

    def history_types_get_history_type_by_id_4_e0_af16_e(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsMetaDataTypeCodesHistoryType, HistoryTypesGetHistoryTypeById4E0Af16EErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given history type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/history-types/{id}"),
            path_params=[param[int]("id", id_)],
            decoder=json_decoder[ActWebApiModelsMetaDataTypeCodesHistoryType],
            error_mapper=history_types_get_history_type_by_id4_e0_af16_e_error_mapper,
            request_options=request_options,
        )

    def history_types_get_history_types_by_task_type_id_c004_badf(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMetaDataTypeCodesHistoryType], HistoryTypesGetHistoryTypesByTaskTypeIdC004BadfErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given activity type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/task-types/{id}/history-types"),
            path_params=[param[int]("id", id_)],
            decoder=json_decoder[list[ActWebApiModelsMetaDataTypeCodesHistoryType]],
            error_mapper=history_types_get_history_types_by_task_type_id_c004_badf_error_mapper,
            request_options=request_options,
        )

    def history_types_get_history_types_2691_b741(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsMetaDataTypeCodesHistoryType], HistoryTypesGetHistoryTypes2691B741ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/history-types"),
            decoder=json_decoder[list[ActWebApiModelsMetaDataTypeCodesHistoryType]],
            error_mapper=history_types_get_history_types2691_b741_error_mapper,
            request_options=request_options,
        )


class AsyncHistoryTypesWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def history_types_get_deprecated_history_type_by_name_3232927_f(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMetaDataTypeCodesActivityType], HistoryTypesGetDeprecatedHistoryTypeByName3232927FErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            name: The name of the history document type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/historytypes/{name}"),
            path_params=[param[str]("name", name)],
            decoder=async_json_decoder[list[ActWebApiModelsMetaDataTypeCodesActivityType]],
            error_mapper=history_types_get_deprecated_history_type_by_name3232927_f_error_mapper,
            request_options=request_options,
        )

    async def history_types_get_deprecated_history_types_76_f493_ab(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMetaDataTypeCodesHistoryType], HistoryTypesGetDeprecatedHistoryTypes76F493AbErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/historytypes"),
            decoder=async_json_decoder[list[ActWebApiModelsMetaDataTypeCodesHistoryType]],
            error_mapper=history_types_get_deprecated_history_types76_f493_ab_error_mapper,
            request_options=request_options,
        )

    async def history_types_get_history_type_by_id_4_e0_af16_e(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsMetaDataTypeCodesHistoryType, HistoryTypesGetHistoryTypeById4E0Af16EErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given history type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/history-types/{id}"),
            path_params=[param[int]("id", id_)],
            decoder=async_json_decoder[ActWebApiModelsMetaDataTypeCodesHistoryType],
            error_mapper=history_types_get_history_type_by_id4_e0_af16_e_error_mapper,
            request_options=request_options,
        )

    async def history_types_get_history_types_by_task_type_id_c004_badf(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMetaDataTypeCodesHistoryType], HistoryTypesGetHistoryTypesByTaskTypeIdC004BadfErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given activity type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/task-types/{id}/history-types"),
            path_params=[param[int]("id", id_)],
            decoder=async_json_decoder[list[ActWebApiModelsMetaDataTypeCodesHistoryType]],
            error_mapper=history_types_get_history_types_by_task_type_id_c004_badf_error_mapper,
            request_options=request_options,
        )

    async def history_types_get_history_types_2691_b741(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsMetaDataTypeCodesHistoryType], HistoryTypesGetHistoryTypes2691B741ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/history-types"),
            decoder=async_json_decoder[list[ActWebApiModelsMetaDataTypeCodesHistoryType]],
            error_mapper=history_types_get_history_types2691_b741_error_mapper,
            request_options=request_options,
        )
