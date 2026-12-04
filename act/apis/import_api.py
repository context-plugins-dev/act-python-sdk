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
from ..errors.import_get_import_result0_bf82_a0_a_error import (
    ImportGetImportResult0Bf82A0AErrorBody,
    import_get_import_result0_bf82_a0_a_error_mapper,
)
from ..errors.import_post_import_ff1_f73_f5_error import (
    ImportPostImportFf1F73F5ErrorBody,
    import_post_import_ff1_f73_f5_error_mapper,
)
from ..errors.import_post_import_mapping_c381049_d_error import (
    ImportPostImportMappingC381049DErrorBody,
    import_post_import_mapping_c381049_d_error_mapper,
)
from ..errors.import_post_start_import39_edcfd5_error import (
    ImportPostStartImport39Edcfd5ErrorBody,
    import_post_start_import39_edcfd5_error_mapper,
)
from ..models.act_web_api_models_import_generate_import import ActWebApiModelsImportGenerateImport
from ..models.act_web_api_models_import_import_result import ActWebApiModelsImportImportResult
from ..models.act_web_api_models_import_mapping_data import ActWebApiModelsImportMappingData
from ..models.act_web_api_models_import_resolved_mapping import (
    ActWebApiModelsImportResolvedMapping,
    ActWebApiModelsImportResolvedMappingDict,
)
from ..models.enums.entity_type import EntityTypeOrStr
from ..server.server import Server


class ImportApi:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = ImportApiWithRawResponse(client, server)

    def import_get_import_result_0_bf82_a0_a(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsImportImportResult:
        """Send a ``GET`` request.

        Args:
            id_: Unique import identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.import_get_import_result_0_bf82_a0_a(id_, request_options=request_options)
        )

    def import_post_import_mapping_c381049_d(
        self,
        entity_type: EntityTypeOrStr,
        *,
        headers: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsImportMappingData:
        """Send a ``POST`` request.

        Args:
            entity_type: Type of entity (Contact, Company ectc.).
            headers: Array of headers to map with fields
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.import_post_import_mapping_c381049_d(
                entity_type, headers=headers, request_options=request_options
            ),
        )

    def import_post_import_ff1_f73_f5(
        self,
        *,
        mappings: list[ActWebApiModelsImportResolvedMapping | ActWebApiModelsImportResolvedMappingDict] | None = None,
        has_headers: bool | None = None,
        content_type: str | None = None,
        entity_type: EntityTypeOrStr | None = None,
        temp_file_path: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsImportGenerateImport:
        """Send a ``POST`` request.

        Args:
            mappings: Value sent with the request.
            has_headers: Value sent with the request.
            content_type: Value sent with the request.
            entity_type: Value sent with the request.
            temp_file_path: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.import_post_import_ff1_f73_f5(
                mappings=mappings,
                has_headers=has_headers,
                content_type=content_type,
                entity_type=entity_type,
                temp_file_path=temp_file_path,
                request_options=request_options,
            ),
        )

    def import_post_start_import_39_edcfd5(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            id_: Unique import identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.import_post_start_import_39_edcfd5(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> ImportApiWithRawResponse:
        return self._with_raw_response


class AsyncImportApi:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncImportApiWithRawResponse(client, server)

    async def import_get_import_result_0_bf82_a0_a(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsImportImportResult:
        """Send a ``GET`` request.

        Args:
            id_: Unique import identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.import_get_import_result_0_bf82_a0_a(id_, request_options=request_options)
        )

    async def import_post_import_mapping_c381049_d(
        self,
        entity_type: EntityTypeOrStr,
        *,
        headers: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsImportMappingData:
        """Send a ``POST`` request.

        Args:
            entity_type: Type of entity (Contact, Company ectc.).
            headers: Array of headers to map with fields
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.import_post_import_mapping_c381049_d(
                entity_type, headers=headers, request_options=request_options
            ),
        )

    async def import_post_import_ff1_f73_f5(
        self,
        *,
        mappings: list[ActWebApiModelsImportResolvedMapping | ActWebApiModelsImportResolvedMappingDict] | None = None,
        has_headers: bool | None = None,
        content_type: str | None = None,
        entity_type: EntityTypeOrStr | None = None,
        temp_file_path: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsImportGenerateImport:
        """Send a ``POST`` request.

        Args:
            mappings: Value sent with the request.
            has_headers: Value sent with the request.
            content_type: Value sent with the request.
            entity_type: Value sent with the request.
            temp_file_path: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.import_post_import_ff1_f73_f5(
                mappings=mappings,
                has_headers=has_headers,
                content_type=content_type,
                entity_type=entity_type,
                temp_file_path=temp_file_path,
                request_options=request_options,
            ),
        )

    async def import_post_start_import_39_edcfd5(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            id_: Unique import identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.import_post_start_import_39_edcfd5(id_, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncImportApiWithRawResponse:
        return self._with_raw_response


class ImportApiWithRawResponse(BaseRawResponse[RawClient, Server]):
    def import_get_import_result_0_bf82_a0_a(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsImportImportResult, ImportGetImportResult0Bf82A0AErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: Unique import identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/s3-import/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[ActWebApiModelsImportImportResult],
            error_mapper=import_get_import_result0_bf82_a0_a_error_mapper,
            request_options=request_options,
        )

    def import_post_import_mapping_c381049_d(
        self,
        entity_type: EntityTypeOrStr,
        *,
        headers: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsImportMappingData, ImportPostImportMappingC381049DErrorBody]:
        """Send a ``POST`` request.

        Args:
            entity_type: Type of entity (Contact, Company ectc.).
            headers: Array of headers to map with fields
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/import/mapping/{entityType}"),
            path_params=[param[EntityTypeOrStr]("entityType", entity_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("headers", headers)),
            decoder=json_decoder[ActWebApiModelsImportMappingData],
            error_mapper=import_post_import_mapping_c381049_d_error_mapper,
            request_options=request_options,
        )

    def import_post_import_ff1_f73_f5(
        self,
        *,
        mappings: list[ActWebApiModelsImportResolvedMapping | ActWebApiModelsImportResolvedMappingDict] | None = None,
        has_headers: bool | None = None,
        content_type: str | None = None,
        entity_type: EntityTypeOrStr | None = None,
        temp_file_path: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsImportGenerateImport, ImportPostImportFf1F73F5ErrorBody]:
        """Send a ``POST`` request.

        Args:
            mappings: Value sent with the request.
            has_headers: Value sent with the request.
            content_type: Value sent with the request.
            entity_type: Value sent with the request.
            temp_file_path: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/s3-import"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[list[ActWebApiModelsImportResolvedMapping | ActWebApiModelsImportResolvedMappingDict] | None](
                    "mappings", mappings
                ),
                param[bool | None]("hasHeaders", has_headers),
                param[str | None]("contentType", content_type),
                param[EntityTypeOrStr | None]("entityType", entity_type),
                param[str | None]("tempFilePath", temp_file_path),
            ),
            decoder=json_decoder[ActWebApiModelsImportGenerateImport],
            error_mapper=import_post_import_ff1_f73_f5_error_mapper,
            request_options=request_options,
        )

    def import_post_start_import_39_edcfd5(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ImportPostStartImport39Edcfd5ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: Unique import identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/s3-import/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=import_post_start_import39_edcfd5_error_mapper,
            request_options=request_options,
        )


class AsyncImportApiWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def import_get_import_result_0_bf82_a0_a(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsImportImportResult, ImportGetImportResult0Bf82A0AErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: Unique import identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/s3-import/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[ActWebApiModelsImportImportResult],
            error_mapper=import_get_import_result0_bf82_a0_a_error_mapper,
            request_options=request_options,
        )

    async def import_post_import_mapping_c381049_d(
        self,
        entity_type: EntityTypeOrStr,
        *,
        headers: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsImportMappingData, ImportPostImportMappingC381049DErrorBody]:
        """Send a ``POST`` request.

        Args:
            entity_type: Type of entity (Contact, Company ectc.).
            headers: Array of headers to map with fields
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/import/mapping/{entityType}"),
            path_params=[param[EntityTypeOrStr]("entityType", entity_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("headers", headers)),
            decoder=async_json_decoder[ActWebApiModelsImportMappingData],
            error_mapper=import_post_import_mapping_c381049_d_error_mapper,
            request_options=request_options,
        )

    async def import_post_import_ff1_f73_f5(
        self,
        *,
        mappings: list[ActWebApiModelsImportResolvedMapping | ActWebApiModelsImportResolvedMappingDict] | None = None,
        has_headers: bool | None = None,
        content_type: str | None = None,
        entity_type: EntityTypeOrStr | None = None,
        temp_file_path: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsImportGenerateImport, ImportPostImportFf1F73F5ErrorBody]:
        """Send a ``POST`` request.

        Args:
            mappings: Value sent with the request.
            has_headers: Value sent with the request.
            content_type: Value sent with the request.
            entity_type: Value sent with the request.
            temp_file_path: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/s3-import"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[list[ActWebApiModelsImportResolvedMapping | ActWebApiModelsImportResolvedMappingDict] | None](
                    "mappings", mappings
                ),
                param[bool | None]("hasHeaders", has_headers),
                param[str | None]("contentType", content_type),
                param[EntityTypeOrStr | None]("entityType", entity_type),
                param[str | None]("tempFilePath", temp_file_path),
            ),
            decoder=async_json_decoder[ActWebApiModelsImportGenerateImport],
            error_mapper=import_post_import_ff1_f73_f5_error_mapper,
            request_options=request_options,
        )

    async def import_post_start_import_39_edcfd5(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ImportPostStartImport39Edcfd5ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: Unique import identifier.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/s3-import/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=import_post_start_import39_edcfd5_error_mapper,
            request_options=request_options,
        )
