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
from ..errors.document_types_get_history_types_by_document_type82_e4_f41_a_error import (
    DocumentTypesGetHistoryTypesByDocumentType82E4F41AErrorBody,
    document_types_get_history_types_by_document_type82_e4_f41_a_error_mapper,
)
from ..errors.document_types_get_history_types_by_document_types9824_c3_ca_error import (
    DocumentTypesGetHistoryTypesByDocumentTypes9824C3CaErrorBody,
    document_types_get_history_types_by_document_types9824_c3_ca_error_mapper,
)
from ..errors.document_types_get_library_document_history_type_by_name59_c45724_error import (
    DocumentTypesGetLibraryDocumentHistoryTypeByName59C45724ErrorBody,
    document_types_get_library_document_history_type_by_name59_c45724_error_mapper,
)
from ..errors.document_types_get_library_document_history_types51035_bb4_error import (
    DocumentTypesGetLibraryDocumentHistoryTypes51035Bb4ErrorBody,
    document_types_get_library_document_history_types51035_bb4_error_mapper,
)
from ..models.act_web_api_models_meta_data_type_codes_activity_type import ActWebApiModelsMetaDataTypeCodesActivityType
from ..models.act_web_api_models_meta_data_type_codes_history_type import ActWebApiModelsMetaDataTypeCodesHistoryType
from ..server.server import Server


class DocumentTypes:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = DocumentTypesWithRawResponse(client, server)

    def document_types_get_history_types_by_document_type_82_e4_f41_a(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsMetaDataTypeCodesHistoryType:
        """Send a ``GET`` request.

        Args:
            name: The name of the history document type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.document_types_get_history_types_by_document_type_82_e4_f41_a(
                name, request_options=request_options
            ),
        )

    def document_types_get_history_types_by_document_types_9824_c3_ca(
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
            self._with_raw_response.document_types_get_history_types_by_document_types_9824_c3_ca(
                request_options=request_options
            ),
        )

    def document_types_get_library_document_history_type_by_name_59_c45724(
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
            self._with_raw_response.document_types_get_library_document_history_type_by_name_59_c45724(
                name, request_options=request_options
            ),
        )

    def document_types_get_library_document_history_types_51035_bb4(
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
            self._with_raw_response.document_types_get_library_document_history_types_51035_bb4(
                request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> DocumentTypesWithRawResponse:
        return self._with_raw_response


class AsyncDocumentTypes:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncDocumentTypesWithRawResponse(client, server)

    async def document_types_get_history_types_by_document_type_82_e4_f41_a(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsMetaDataTypeCodesHistoryType:
        """Send a ``GET`` request.

        Args:
            name: The name of the history document type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.document_types_get_history_types_by_document_type_82_e4_f41_a(
                name, request_options=request_options
            ),
        )

    async def document_types_get_history_types_by_document_types_9824_c3_ca(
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
            await self._with_raw_response.document_types_get_history_types_by_document_types_9824_c3_ca(
                request_options=request_options
            ),
        )

    async def document_types_get_library_document_history_type_by_name_59_c45724(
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
            await self._with_raw_response.document_types_get_library_document_history_type_by_name_59_c45724(
                name, request_options=request_options
            ),
        )

    async def document_types_get_library_document_history_types_51035_bb4(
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
            await self._with_raw_response.document_types_get_library_document_history_types_51035_bb4(
                request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDocumentTypesWithRawResponse:
        return self._with_raw_response


class DocumentTypesWithRawResponse(BaseRawResponse[RawClient, Server]):
    def document_types_get_history_types_by_document_type_82_e4_f41_a(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsMetaDataTypeCodesHistoryType, DocumentTypesGetHistoryTypesByDocumentType82E4F41AErrorBody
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
            url_template=self._server.default("/api/documents/history-types/{name}"),
            path_params=[param[str]("name", name)],
            decoder=json_decoder[ActWebApiModelsMetaDataTypeCodesHistoryType],
            error_mapper=document_types_get_history_types_by_document_type82_e4_f41_a_error_mapper,
            request_options=request_options,
        )

    def document_types_get_history_types_by_document_types_9824_c3_ca(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMetaDataTypeCodesHistoryType], DocumentTypesGetHistoryTypesByDocumentTypes9824C3CaErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/documents/history-types"),
            decoder=json_decoder[list[ActWebApiModelsMetaDataTypeCodesHistoryType]],
            error_mapper=document_types_get_history_types_by_document_types9824_c3_ca_error_mapper,
            request_options=request_options,
        )

    def document_types_get_library_document_history_type_by_name_59_c45724(
        self, name: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMetaDataTypeCodesActivityType],
        DocumentTypesGetLibraryDocumentHistoryTypeByName59C45724ErrorBody,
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
            url_template=self._server.default("/api/documents/historytypes/{name}"),
            path_params=[param[str]("name", name)],
            decoder=json_decoder[list[ActWebApiModelsMetaDataTypeCodesActivityType]],
            error_mapper=document_types_get_library_document_history_type_by_name59_c45724_error_mapper,
            request_options=request_options,
        )

    def document_types_get_library_document_history_types_51035_bb4(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMetaDataTypeCodesHistoryType], DocumentTypesGetLibraryDocumentHistoryTypes51035Bb4ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/documents/historytypes"),
            decoder=json_decoder[list[ActWebApiModelsMetaDataTypeCodesHistoryType]],
            error_mapper=document_types_get_library_document_history_types51035_bb4_error_mapper,
            request_options=request_options,
        )


class AsyncDocumentTypesWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def document_types_get_history_types_by_document_type_82_e4_f41_a(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsMetaDataTypeCodesHistoryType, DocumentTypesGetHistoryTypesByDocumentType82E4F41AErrorBody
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
            url_template=self._server.default("/api/documents/history-types/{name}"),
            path_params=[param[str]("name", name)],
            decoder=async_json_decoder[ActWebApiModelsMetaDataTypeCodesHistoryType],
            error_mapper=document_types_get_history_types_by_document_type82_e4_f41_a_error_mapper,
            request_options=request_options,
        )

    async def document_types_get_history_types_by_document_types_9824_c3_ca(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMetaDataTypeCodesHistoryType], DocumentTypesGetHistoryTypesByDocumentTypes9824C3CaErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/documents/history-types"),
            decoder=async_json_decoder[list[ActWebApiModelsMetaDataTypeCodesHistoryType]],
            error_mapper=document_types_get_history_types_by_document_types9824_c3_ca_error_mapper,
            request_options=request_options,
        )

    async def document_types_get_library_document_history_type_by_name_59_c45724(
        self, name: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMetaDataTypeCodesActivityType],
        DocumentTypesGetLibraryDocumentHistoryTypeByName59C45724ErrorBody,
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
            url_template=self._server.default("/api/documents/historytypes/{name}"),
            path_params=[param[str]("name", name)],
            decoder=async_json_decoder[list[ActWebApiModelsMetaDataTypeCodesActivityType]],
            error_mapper=document_types_get_library_document_history_type_by_name59_c45724_error_mapper,
            request_options=request_options,
        )

    async def document_types_get_library_document_history_types_51035_bb4(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMetaDataTypeCodesHistoryType], DocumentTypesGetLibraryDocumentHistoryTypes51035Bb4ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/documents/historytypes"),
            decoder=async_json_decoder[list[ActWebApiModelsMetaDataTypeCodesHistoryType]],
            error_mapper=document_types_get_library_document_history_types51035_bb4_error_mapper,
            request_options=request_options,
        )
