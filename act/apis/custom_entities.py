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
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.custom_entities_delete_b426_ab4_b_error import (
    CustomEntitiesDeleteB426Ab4BErrorBody,
    custom_entities_delete_b426_ab4_b_error_mapper,
)
from ..errors.custom_entities_get534_e3316_error import (
    CustomEntitiesGet534E3316ErrorBody,
    custom_entities_get534_e3316_error_mapper,
)
from ..errors.custom_entities_get_e50407_cc_error import (
    CustomEntitiesGetE50407CcErrorBody,
    custom_entities_get_e50407_cc_error_mapper,
)
from ..errors.custom_entities_post4_be499_f1_error import (
    CustomEntitiesPost4Be499F1ErrorBody,
    custom_entities_post4_be499_f1_error_mapper,
)
from ..errors.custom_entities_put_e2_ee1_d22_error import (
    CustomEntitiesPutE2Ee1D22ErrorBody,
    custom_entities_put_e2_ee1_d22_error_mapper,
)
from ..models.act_web_api_models_custom_entity import ActWebApiModelsCustomEntity
from ..server.server import Server


class CustomEntities:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = CustomEntitiesWithRawResponse(client, server)

    def custom_entities_delete_b426_ab4_b(
        self, entity_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given custom entity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.custom_entities_delete_b426_ab4_b(entity_name, id_, request_options=request_options)
        )

    def custom_entities_get_534_e3316(
        self, entity_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsCustomEntity]:
        """Send a ``GET`` request.

        Args:
            entity_name: The name of the custom entity.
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
            self._with_raw_response.custom_entities_get_534_e3316(entity_name, request_options=request_options)
        )

    def custom_entities_get_e50407_cc(
        self, entity_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsCustomEntity:
        """Send a ``GET`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given custom entity.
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
            self._with_raw_response.custom_entities_get_e50407_cc(entity_name, id_, request_options=request_options)
        )

    def custom_entities_post_4_be499_f1(
        self, entity_name: str, body: dict[str, dict[str, Any]], *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsCustomEntity:
        """Send a ``POST`` request.

        Args:
            entity_name: The name of the custom entity.
            body: The company definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created indicates that the request resulted in a new resource created before the response was sent.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.custom_entities_post_4_be499_f1(entity_name, body, request_options=request_options)
        )

    def custom_entities_put_e2_ee1_d22(
        self,
        entity_name: str,
        id_: str,
        body: dict[str, dict[str, Any]],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsCustomEntity:
        """Send a ``PUT`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given custom entity.
            body: The company definition.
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
            self._with_raw_response.custom_entities_put_e2_ee1_d22(
                entity_name, id_, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> CustomEntitiesWithRawResponse:
        return self._with_raw_response


class AsyncCustomEntities:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncCustomEntitiesWithRawResponse(client, server)

    async def custom_entities_delete_b426_ab4_b(
        self, entity_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given custom entity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.custom_entities_delete_b426_ab4_b(
                entity_name, id_, request_options=request_options
            ),
        )

    async def custom_entities_get_534_e3316(
        self, entity_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsCustomEntity]:
        """Send a ``GET`` request.

        Args:
            entity_name: The name of the custom entity.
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
            await self._with_raw_response.custom_entities_get_534_e3316(entity_name, request_options=request_options)
        )

    async def custom_entities_get_e50407_cc(
        self, entity_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsCustomEntity:
        """Send a ``GET`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given custom entity.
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
            await self._with_raw_response.custom_entities_get_e50407_cc(
                entity_name, id_, request_options=request_options
            ),
        )

    async def custom_entities_post_4_be499_f1(
        self,
        entity_name: str,
        body: dict[str, dict[str, Any]],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsCustomEntity:
        """Send a ``POST`` request.

        Args:
            entity_name: The name of the custom entity.
            body: The company definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created indicates that the request resulted in a new resource created before the response was sent.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.custom_entities_post_4_be499_f1(
                entity_name, body, request_options=request_options
            ),
        )

    async def custom_entities_put_e2_ee1_d22(
        self,
        entity_name: str,
        id_: str,
        body: dict[str, dict[str, Any]],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsCustomEntity:
        """Send a ``PUT`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given custom entity.
            body: The company definition.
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
            await self._with_raw_response.custom_entities_put_e2_ee1_d22(
                entity_name, id_, body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCustomEntitiesWithRawResponse:
        return self._with_raw_response


class CustomEntitiesWithRawResponse(BaseRawResponse[RawClient, Server]):
    def custom_entities_delete_b426_ab4_b(
        self, entity_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CustomEntitiesDeleteB426Ab4BErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given custom entity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/custom/entities/{entityName}/{id}"),
            path_params=[param[str]("entityName", entity_name), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=custom_entities_delete_b426_ab4_b_error_mapper,
            request_options=request_options,
        )

    def custom_entities_get_534_e3316(
        self, entity_name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsCustomEntity], CustomEntitiesGet534E3316ErrorBody]:
        """Send a ``GET`` request.

        Args:
            entity_name: The name of the custom entity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/custom/entities/{entityName}"),
            path_params=[param[str]("entityName", entity_name)],
            decoder=json_decoder[list[ActWebApiModelsCustomEntity]],
            error_mapper=custom_entities_get534_e3316_error_mapper,
            request_options=request_options,
        )

    def custom_entities_get_e50407_cc(
        self, entity_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsCustomEntity, CustomEntitiesGetE50407CcErrorBody]:
        """Send a ``GET`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given custom entity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/custom/entities/{entityName}/{id}"),
            path_params=[param[str]("entityName", entity_name), param[str]("id", id_)],
            decoder=json_decoder[ActWebApiModelsCustomEntity],
            error_mapper=custom_entities_get_e50407_cc_error_mapper,
            request_options=request_options,
        )

    def custom_entities_post_4_be499_f1(
        self, entity_name: str, body: dict[str, dict[str, Any]], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsCustomEntity, CustomEntitiesPost4Be499F1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            entity_name: The name of the custom entity.
            body: The company definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/custom/entities/{entityName}"),
            path_params=[param[str]("entityName", entity_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, dict[str, Any]]](body),
            decoder=json_decoder[ActWebApiModelsCustomEntity],
            error_mapper=custom_entities_post4_be499_f1_error_mapper,
            request_options=request_options,
        )

    def custom_entities_put_e2_ee1_d22(
        self,
        entity_name: str,
        id_: str,
        body: dict[str, dict[str, Any]],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsCustomEntity, CustomEntitiesPutE2Ee1D22ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given custom entity.
            body: The company definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/custom/entities/{entityName}/{id}"),
            path_params=[param[str]("entityName", entity_name), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, dict[str, Any]]](body),
            decoder=json_decoder[ActWebApiModelsCustomEntity],
            error_mapper=custom_entities_put_e2_ee1_d22_error_mapper,
            request_options=request_options,
        )


class AsyncCustomEntitiesWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def custom_entities_delete_b426_ab4_b(
        self, entity_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CustomEntitiesDeleteB426Ab4BErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given custom entity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/custom/entities/{entityName}/{id}"),
            path_params=[param[str]("entityName", entity_name), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=custom_entities_delete_b426_ab4_b_error_mapper,
            request_options=request_options,
        )

    async def custom_entities_get_534_e3316(
        self, entity_name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsCustomEntity], CustomEntitiesGet534E3316ErrorBody]:
        """Send a ``GET`` request.

        Args:
            entity_name: The name of the custom entity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/custom/entities/{entityName}"),
            path_params=[param[str]("entityName", entity_name)],
            decoder=async_json_decoder[list[ActWebApiModelsCustomEntity]],
            error_mapper=custom_entities_get534_e3316_error_mapper,
            request_options=request_options,
        )

    async def custom_entities_get_e50407_cc(
        self, entity_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsCustomEntity, CustomEntitiesGetE50407CcErrorBody]:
        """Send a ``GET`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given custom entity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/custom/entities/{entityName}/{id}"),
            path_params=[param[str]("entityName", entity_name), param[str]("id", id_)],
            decoder=async_json_decoder[ActWebApiModelsCustomEntity],
            error_mapper=custom_entities_get_e50407_cc_error_mapper,
            request_options=request_options,
        )

    async def custom_entities_post_4_be499_f1(
        self,
        entity_name: str,
        body: dict[str, dict[str, Any]],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsCustomEntity, CustomEntitiesPost4Be499F1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            entity_name: The name of the custom entity.
            body: The company definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/custom/entities/{entityName}"),
            path_params=[param[str]("entityName", entity_name)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, dict[str, Any]]](body),
            decoder=async_json_decoder[ActWebApiModelsCustomEntity],
            error_mapper=custom_entities_post4_be499_f1_error_mapper,
            request_options=request_options,
        )

    async def custom_entities_put_e2_ee1_d22(
        self,
        entity_name: str,
        id_: str,
        body: dict[str, dict[str, Any]],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsCustomEntity, CustomEntitiesPutE2Ee1D22ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given custom entity.
            body: The company definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/custom/entities/{entityName}/{id}"),
            path_params=[param[str]("entityName", entity_name), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[dict[str, dict[str, Any]]](body),
            decoder=async_json_decoder[ActWebApiModelsCustomEntity],
            error_mapper=custom_entities_put_e2_ee1_d22_error_mapper,
            request_options=request_options,
        )
