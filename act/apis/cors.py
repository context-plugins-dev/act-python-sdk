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
    json_decoder,
    param,
    unwrap,
)
from ..errors.cors_delete_allowed_cors_origin_c0_a842_d5_error import (
    CorsDeleteAllowedCorsOriginC0A842D5ErrorBody,
    cors_delete_allowed_cors_origin_c0_a842_d5_error_mapper,
)
from ..errors.cors_get_allowed_cors656_a6_dca_error import (
    CorsGetAllowedCors656A6DcaErrorBody,
    cors_get_allowed_cors656_a6_dca_error_mapper,
)
from ..errors.cors_get_allowed_cors949584_d1_error import (
    CorsGetAllowedCors949584D1ErrorBody,
    cors_get_allowed_cors949584_d1_error_mapper,
)
from ..errors.cors_put_allowed_cors_origin_fd355_c2_f_error import (
    CorsPutAllowedCorsOriginFd355C2FErrorBody,
    cors_put_allowed_cors_origin_fd355_c2_f_error_mapper,
)
from ..server.server import Server


class Cors:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = CorsWithRawResponse(client, server)

    def cors_delete_allowed_cors_origin_c0_a842_d5(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The cors domain entry. sample( http://mydomain:8080)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.cors_delete_allowed_cors_origin_c0_a842_d5(id_, request_options=request_options)
        )

    def cors_get_allowed_cors_656_a6_dca(self, *, request_options: RequestOptionsOrDict | None = None) -> str:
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
        return unwrap(self._with_raw_response.cors_get_allowed_cors_656_a6_dca(request_options=request_options))

    def cors_get_allowed_cors_949584_d1(self, id_: str, *, request_options: RequestOptionsOrDict | None = None) -> str:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.cors_get_allowed_cors_949584_d1(id_, request_options=request_options))

    def cors_put_allowed_cors_origin_fd355_c2_f(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> str:
        """Send a ``PUT`` request.

        Args:
            id_: The cors domain entry. sample( http://mydomain:8080)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.cors_put_allowed_cors_origin_fd355_c2_f(id_, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> CorsWithRawResponse:
        return self._with_raw_response


class AsyncCors:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncCorsWithRawResponse(client, server)

    async def cors_delete_allowed_cors_origin_c0_a842_d5(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The cors domain entry. sample( http://mydomain:8080)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.cors_delete_allowed_cors_origin_c0_a842_d5(
                id_, request_options=request_options
            ),
        )

    async def cors_get_allowed_cors_656_a6_dca(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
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
        return unwrap(await self._with_raw_response.cors_get_allowed_cors_656_a6_dca(request_options=request_options))

    async def cors_get_allowed_cors_949584_d1(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.cors_get_allowed_cors_949584_d1(id_, request_options=request_options)
        )

    async def cors_put_allowed_cors_origin_fd355_c2_f(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> str:
        """Send a ``PUT`` request.

        Args:
            id_: The cors domain entry. sample( http://mydomain:8080)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.cors_put_allowed_cors_origin_fd355_c2_f(id_, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncCorsWithRawResponse:
        return self._with_raw_response


class CorsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def cors_delete_allowed_cors_origin_c0_a842_d5(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CorsDeleteAllowedCorsOriginC0A842D5ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The cors domain entry. sample( http://mydomain:8080)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/Cors/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=cors_delete_allowed_cors_origin_c0_a842_d5_error_mapper,
            request_options=request_options,
        )

    def cors_get_allowed_cors_656_a6_dca(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, CorsGetAllowedCors656A6DcaErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/Cors"),
            decoder=json_decoder[str],
            error_mapper=cors_get_allowed_cors656_a6_dca_error_mapper,
            request_options=request_options,
        )

    def cors_get_allowed_cors_949584_d1(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, CorsGetAllowedCors949584D1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/Cors/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[str],
            error_mapper=cors_get_allowed_cors949584_d1_error_mapper,
            request_options=request_options,
        )

    def cors_put_allowed_cors_origin_fd355_c2_f(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[str, CorsPutAllowedCorsOriginFd355C2FErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The cors domain entry. sample( http://mydomain:8080)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/Cors/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[str],
            error_mapper=cors_put_allowed_cors_origin_fd355_c2_f_error_mapper,
            request_options=request_options,
        )


class AsyncCorsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def cors_delete_allowed_cors_origin_c0_a842_d5(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CorsDeleteAllowedCorsOriginC0A842D5ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The cors domain entry. sample( http://mydomain:8080)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/Cors/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=cors_delete_allowed_cors_origin_c0_a842_d5_error_mapper,
            request_options=request_options,
        )

    async def cors_get_allowed_cors_656_a6_dca(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, CorsGetAllowedCors656A6DcaErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/Cors"),
            decoder=async_json_decoder[str],
            error_mapper=cors_get_allowed_cors656_a6_dca_error_mapper,
            request_options=request_options,
        )

    async def cors_get_allowed_cors_949584_d1(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, CorsGetAllowedCors949584D1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/Cors/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[str],
            error_mapper=cors_get_allowed_cors949584_d1_error_mapper,
            request_options=request_options,
        )

    async def cors_put_allowed_cors_origin_fd355_c2_f(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[str, CorsPutAllowedCorsOriginFd355C2FErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The cors domain entry. sample( http://mydomain:8080)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/Cors/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[str],
            error_mapper=cors_put_allowed_cors_origin_fd355_c2_f_error_mapper,
            request_options=request_options,
        )
