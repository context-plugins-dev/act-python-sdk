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
from ..errors.supplemental_files_delete_by_activity6_e842025_error import (
    SupplementalFilesDeleteByActivity6E842025ErrorBody,
    supplemental_files_delete_by_activity6_e842025_error_mapper,
)
from ..errors.supplemental_files_delete_by_document_d3_d6_ec90_error import (
    SupplementalFilesDeleteByDocumentD3D6Ec90ErrorBody,
    supplemental_files_delete_by_document_d3_d6_ec90_error_mapper,
)
from ..errors.supplemental_files_delete_by_history_a660565_d_error import (
    SupplementalFilesDeleteByHistoryA660565DErrorBody,
    supplemental_files_delete_by_history_a660565_d_error_mapper,
)
from ..errors.supplemental_files_delete_by_note6_c96060_f_error import (
    SupplementalFilesDeleteByNote6C96060FErrorBody,
    supplemental_files_delete_by_note6_c96060_f_error_mapper,
)
from ..errors.supplemental_files_get_by_activity_cf24_b225_error import (
    SupplementalFilesGetByActivityCf24B225ErrorBody,
    supplemental_files_get_by_activity_cf24_b225_error_mapper,
)
from ..errors.supplemental_files_get_by_document969374_c4_error import (
    SupplementalFilesGetByDocument969374C4ErrorBody,
    supplemental_files_get_by_document969374_c4_error_mapper,
)
from ..errors.supplemental_files_get_by_history_c6_fd6_d97_error import (
    SupplementalFilesGetByHistoryC6Fd6D97ErrorBody,
    supplemental_files_get_by_history_c6_fd6_d97_error_mapper,
)
from ..errors.supplemental_files_get_by_note_e6495_e1_b_error import (
    SupplementalFilesGetByNoteE6495E1BErrorBody,
    supplemental_files_get_by_note_e6495_e1_b_error_mapper,
)
from ..errors.supplemental_files_get_layout_definition_b202_bfc9_error import (
    SupplementalFilesGetLayoutDefinitionB202Bfc9ErrorBody,
    supplemental_files_get_layout_definition_b202_bfc9_error_mapper,
)
from ..errors.supplemental_files_get_layout_definitions_a76_a2_fac_error import (
    SupplementalFilesGetLayoutDefinitionsA76A2FacErrorBody,
    supplemental_files_get_layout_definitions_a76_a2_fac_error_mapper,
)
from ..errors.supplemental_files_get_upload_status_a24_af9_d4_error import (
    SupplementalFilesGetUploadStatusA24Af9D4ErrorBody,
    supplemental_files_get_upload_status_a24_af9_d4_error_mapper,
)
from ..errors.supplemental_files_post_activity_attachment1_e201089_error import (
    SupplementalFilesPostActivityAttachment1E201089ErrorBody,
    supplemental_files_post_activity_attachment1_e201089_error_mapper,
)
from ..errors.supplemental_files_post_document_attachments32_fdfb20_error import (
    SupplementalFilesPostDocumentAttachments32Fdfb20ErrorBody,
    supplemental_files_post_document_attachments32_fdfb20_error_mapper,
)
from ..errors.supplemental_files_post_history_attachments_b509_af9_d_error import (
    SupplementalFilesPostHistoryAttachmentsB509Af9DErrorBody,
    supplemental_files_post_history_attachments_b509_af9_d_error_mapper,
)
from ..errors.supplemental_files_post_note_attachments_acc89468_error import (
    SupplementalFilesPostNoteAttachmentsAcc89468ErrorBody,
    supplemental_files_post_note_attachments_acc89468_error_mapper,
)
from ..errors.supplemental_files_post_templates_e92_ab914_error import (
    SupplementalFilesPostTemplatesE92Ab914ErrorBody,
    supplemental_files_post_templates_e92_ab914_error_mapper,
)
from ..models.act_web_api_models_attachments_attachment import ActWebApiModelsAttachmentsAttachment
from ..models.act_web_api_models_supplemental_files_layout import ActWebApiModelsSupplementalFilesLayout
from ..server.server import Server


class SupplementalFiles:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = SupplementalFilesWithRawResponse(client, server)

    def supplemental_files_delete_by_activity_6_e842025(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given activity.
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
                resource does not exist on the server. Locked indicates that an upload is currently in progress for this
                resource. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.supplemental_files_delete_by_activity_6_e842025(
                id_, request_options=request_options
            ),
        )

    def supplemental_files_delete_by_document_d3_d6_ec90(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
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
                resource does not exist on the server. Locked indicates that an upload is currently in progress for this
                resource. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.supplemental_files_delete_by_document_d3_d6_ec90(
                id_, request_options=request_options
            ),
        )

    def supplemental_files_delete_by_history_a660565_d(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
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
            self._with_raw_response.supplemental_files_delete_by_history_a660565_d(id_, request_options=request_options)
        )

    def supplemental_files_delete_by_note_6_c96060_f(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given note.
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
                resource does not exist on the server. Locked indicates that an upload is currently in progress for this
                resource. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.supplemental_files_delete_by_note_6_c96060_f(id_, request_options=request_options)
        )

    def supplemental_files_get_by_activity_cf24_b225(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier for the activity.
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
            self._with_raw_response.supplemental_files_get_by_activity_cf24_b225(id_, request_options=request_options)
        )

    def supplemental_files_get_by_document_969374_c4(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier for the history item.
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
            self._with_raw_response.supplemental_files_get_by_document_969374_c4(id_, request_options=request_options)
        )

    def supplemental_files_get_by_history_c6_fd6_d97(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier for the history item.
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
            self._with_raw_response.supplemental_files_get_by_history_c6_fd6_d97(id_, request_options=request_options)
        )

    def supplemental_files_get_by_note_e6495_e1_b(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier for the note.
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
            self._with_raw_response.supplemental_files_get_by_note_e6495_e1_b(id_, request_options=request_options)
        )

    def supplemental_files_get_layout_definition_b202_bfc9(
        self, filename: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            filename: The filename for the layout definition.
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
            self._with_raw_response.supplemental_files_get_layout_definition_b202_bfc9(
                filename, request_options=request_options
            ),
        )

    def supplemental_files_get_layout_definitions_a76_a2_fac(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsSupplementalFilesLayout]:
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
            self._with_raw_response.supplemental_files_get_layout_definitions_a76_a2_fac(
                request_options=request_options
            ),
        )

    def supplemental_files_get_upload_status_a24_af9_d4(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier of the entity being uploaded to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.supplemental_files_get_upload_status_a24_af9_d4(
                id_, request_options=request_options
            ),
        )

    def supplemental_files_post_activity_attachment_1_e201089(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsAttachmentsAttachment:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted indicates that the request has been accepted for processing, but the processing may or may not been
            completed.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Conflict indicates that the request could not be completed due to
                a conflict with the current state of the resource. UnsupportedMediaType indicates that the entity of the
                request is in a format not supported by the requested resource. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.supplemental_files_post_activity_attachment_1_e201089(
                id_, request_options=request_options
            ),
        )

    def supplemental_files_post_document_attachments_32_fdfb20(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsAttachmentsAttachment:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted indicates that the request has been accepted for processing, but the processing may or may not been
            completed.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Conflict indicates that the request could not be completed due to
                a conflict with the current state of the resource. UnsupportedMediaType indicates that the entity of the
                request is in a format not supported by the requested resource. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.supplemental_files_post_document_attachments_32_fdfb20(
                id_, request_options=request_options
            ),
        )

    def supplemental_files_post_history_attachments_b509_af9_d(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsAttachmentsAttachment:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted indicates that the request has been accepted for processing, but the processing may or may not been
            completed.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Conflict indicates that the request could not be completed due to
                a conflict with the current state of the resource. UnsupportedMediaType indicates that the entity of the
                request is in a format not supported by the requested resource. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.supplemental_files_post_history_attachments_b509_af9_d(
                id_, request_options=request_options
            ),
        )

    def supplemental_files_post_note_attachments_acc89468(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsAttachmentsAttachment:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted indicates that the request has been accepted for processing, but the processing may or may not been
            completed.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Conflict indicates that the request could not be completed due to
                a conflict with the current state of the resource. UnsupportedMediaType indicates that the entity of the
                request is in a format not supported by the requested resource. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.supplemental_files_post_note_attachments_acc89468(
                id_, request_options=request_options
            ),
        )

    def supplemental_files_post_templates_e92_ab914(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsAttachmentsAttachment:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted indicates that the request has been accepted for processing, but the processing may or may not been
            completed.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Conflict indicates that the request could not be completed due to
                a conflict with the current state of the resource. UnsupportedMediaType indicates that the entity of the
                request is in a format not supported by the requested resource. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.supplemental_files_post_templates_e92_ab914(request_options=request_options)
        )

    @property
    def with_raw_response(self) -> SupplementalFilesWithRawResponse:
        return self._with_raw_response


class AsyncSupplementalFiles:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncSupplementalFilesWithRawResponse(client, server)

    async def supplemental_files_delete_by_activity_6_e842025(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given activity.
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
                resource does not exist on the server. Locked indicates that an upload is currently in progress for this
                resource. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.supplemental_files_delete_by_activity_6_e842025(
                id_, request_options=request_options
            ),
        )

    async def supplemental_files_delete_by_document_d3_d6_ec90(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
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
                resource does not exist on the server. Locked indicates that an upload is currently in progress for this
                resource. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.supplemental_files_delete_by_document_d3_d6_ec90(
                id_, request_options=request_options
            ),
        )

    async def supplemental_files_delete_by_history_a660565_d(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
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
            await self._with_raw_response.supplemental_files_delete_by_history_a660565_d(
                id_, request_options=request_options
            ),
        )

    async def supplemental_files_delete_by_note_6_c96060_f(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given note.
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
                resource does not exist on the server. Locked indicates that an upload is currently in progress for this
                resource. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.supplemental_files_delete_by_note_6_c96060_f(
                id_, request_options=request_options
            ),
        )

    async def supplemental_files_get_by_activity_cf24_b225(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier for the activity.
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
            await self._with_raw_response.supplemental_files_get_by_activity_cf24_b225(
                id_, request_options=request_options
            ),
        )

    async def supplemental_files_get_by_document_969374_c4(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier for the history item.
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
            await self._with_raw_response.supplemental_files_get_by_document_969374_c4(
                id_, request_options=request_options
            ),
        )

    async def supplemental_files_get_by_history_c6_fd6_d97(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier for the history item.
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
            await self._with_raw_response.supplemental_files_get_by_history_c6_fd6_d97(
                id_, request_options=request_options
            ),
        )

    async def supplemental_files_get_by_note_e6495_e1_b(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier for the note.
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
            await self._with_raw_response.supplemental_files_get_by_note_e6495_e1_b(
                id_, request_options=request_options
            ),
        )

    async def supplemental_files_get_layout_definition_b202_bfc9(
        self, filename: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            filename: The filename for the layout definition.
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
            await self._with_raw_response.supplemental_files_get_layout_definition_b202_bfc9(
                filename, request_options=request_options
            ),
        )

    async def supplemental_files_get_layout_definitions_a76_a2_fac(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsSupplementalFilesLayout]:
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
            await self._with_raw_response.supplemental_files_get_layout_definitions_a76_a2_fac(
                request_options=request_options
            ),
        )

    async def supplemental_files_get_upload_status_a24_af9_d4(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier of the entity being uploaded to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.supplemental_files_get_upload_status_a24_af9_d4(
                id_, request_options=request_options
            ),
        )

    async def supplemental_files_post_activity_attachment_1_e201089(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsAttachmentsAttachment:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted indicates that the request has been accepted for processing, but the processing may or may not been
            completed.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Conflict indicates that the request could not be completed due to
                a conflict with the current state of the resource. UnsupportedMediaType indicates that the entity of the
                request is in a format not supported by the requested resource. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.supplemental_files_post_activity_attachment_1_e201089(
                id_, request_options=request_options
            ),
        )

    async def supplemental_files_post_document_attachments_32_fdfb20(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsAttachmentsAttachment:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted indicates that the request has been accepted for processing, but the processing may or may not been
            completed.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Conflict indicates that the request could not be completed due to
                a conflict with the current state of the resource. UnsupportedMediaType indicates that the entity of the
                request is in a format not supported by the requested resource. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.supplemental_files_post_document_attachments_32_fdfb20(
                id_, request_options=request_options
            ),
        )

    async def supplemental_files_post_history_attachments_b509_af9_d(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsAttachmentsAttachment:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted indicates that the request has been accepted for processing, but the processing may or may not been
            completed.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Conflict indicates that the request could not be completed due to
                a conflict with the current state of the resource. UnsupportedMediaType indicates that the entity of the
                request is in a format not supported by the requested resource. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.supplemental_files_post_history_attachments_b509_af9_d(
                id_, request_options=request_options
            ),
        )

    async def supplemental_files_post_note_attachments_acc89468(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsAttachmentsAttachment:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted indicates that the request has been accepted for processing, but the processing may or may not been
            completed.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Conflict indicates that the request could not be completed due to
                a conflict with the current state of the resource. UnsupportedMediaType indicates that the entity of the
                request is in a format not supported by the requested resource. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.supplemental_files_post_note_attachments_acc89468(
                id_, request_options=request_options
            ),
        )

    async def supplemental_files_post_templates_e92_ab914(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsAttachmentsAttachment:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted indicates that the request has been accepted for processing, but the processing may or may not been
            completed.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Conflict indicates that the request could not be completed due to
                a conflict with the current state of the resource. UnsupportedMediaType indicates that the entity of the
                request is in a format not supported by the requested resource. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.supplemental_files_post_templates_e92_ab914(request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncSupplementalFilesWithRawResponse:
        return self._with_raw_response


class SupplementalFilesWithRawResponse(BaseRawResponse[RawClient, Server]):
    def supplemental_files_delete_by_activity_6_e842025(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesDeleteByActivity6E842025ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/attachments/activities/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_delete_by_activity6_e842025_error_mapper,
            request_options=request_options,
        )

    def supplemental_files_delete_by_document_d3_d6_ec90(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesDeleteByDocumentD3D6Ec90ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/attachments/documents/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_delete_by_document_d3_d6_ec90_error_mapper,
            request_options=request_options,
        )

    def supplemental_files_delete_by_history_a660565_d(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesDeleteByHistoryA660565DErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/attachments/history/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_delete_by_history_a660565_d_error_mapper,
            request_options=request_options,
        )

    def supplemental_files_delete_by_note_6_c96060_f(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesDeleteByNote6C96060FErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/attachments/notes/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_delete_by_note6_c96060_f_error_mapper,
            request_options=request_options,
        )

    def supplemental_files_get_by_activity_cf24_b225(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesGetByActivityCf24B225ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier for the activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/attachments/activities/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_get_by_activity_cf24_b225_error_mapper,
            request_options=request_options,
        )

    def supplemental_files_get_by_document_969374_c4(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesGetByDocument969374C4ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier for the history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/attachments/documents/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_get_by_document969374_c4_error_mapper,
            request_options=request_options,
        )

    def supplemental_files_get_by_history_c6_fd6_d97(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesGetByHistoryC6Fd6D97ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier for the history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/attachments/history/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_get_by_history_c6_fd6_d97_error_mapper,
            request_options=request_options,
        )

    def supplemental_files_get_by_note_e6495_e1_b(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesGetByNoteE6495E1BErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier for the note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/attachments/notes/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_get_by_note_e6495_e1_b_error_mapper,
            request_options=request_options,
        )

    def supplemental_files_get_layout_definition_b202_bfc9(
        self, filename: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesGetLayoutDefinitionB202Bfc9ErrorBody]:
        """Send a ``GET`` request.

        Args:
            filename: The filename for the layout definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/layouts/{filename}"),
            path_params=[param[str]("filename", filename)],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_get_layout_definition_b202_bfc9_error_mapper,
            request_options=request_options,
        )

    def supplemental_files_get_layout_definitions_a76_a2_fac(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsSupplementalFilesLayout], SupplementalFilesGetLayoutDefinitionsA76A2FacErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/layouts"),
            decoder=json_decoder[list[ActWebApiModelsSupplementalFilesLayout]],
            error_mapper=supplemental_files_get_layout_definitions_a76_a2_fac_error_mapper,
            request_options=request_options,
        )

    def supplemental_files_get_upload_status_a24_af9_d4(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesGetUploadStatusA24Af9D4ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier of the entity being uploaded to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/attachments/{id}/upload-status"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_get_upload_status_a24_af9_d4_error_mapper,
            request_options=request_options,
        )

    def supplemental_files_post_activity_attachment_1_e201089(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsAttachmentsAttachment, SupplementalFilesPostActivityAttachment1E201089ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/attachments/activities/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[ActWebApiModelsAttachmentsAttachment],
            error_mapper=supplemental_files_post_activity_attachment1_e201089_error_mapper,
            request_options=request_options,
        )

    def supplemental_files_post_document_attachments_32_fdfb20(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsAttachmentsAttachment, SupplementalFilesPostDocumentAttachments32Fdfb20ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/attachments/documents/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[ActWebApiModelsAttachmentsAttachment],
            error_mapper=supplemental_files_post_document_attachments32_fdfb20_error_mapper,
            request_options=request_options,
        )

    def supplemental_files_post_history_attachments_b509_af9_d(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsAttachmentsAttachment, SupplementalFilesPostHistoryAttachmentsB509Af9DErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/attachments/history/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[ActWebApiModelsAttachmentsAttachment],
            error_mapper=supplemental_files_post_history_attachments_b509_af9_d_error_mapper,
            request_options=request_options,
        )

    def supplemental_files_post_note_attachments_acc89468(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsAttachmentsAttachment, SupplementalFilesPostNoteAttachmentsAcc89468ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/attachments/notes/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[ActWebApiModelsAttachmentsAttachment],
            error_mapper=supplemental_files_post_note_attachments_acc89468_error_mapper,
            request_options=request_options,
        )

    def supplemental_files_post_templates_e92_ab914(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsAttachmentsAttachment, SupplementalFilesPostTemplatesE92Ab914ErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/templates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[ActWebApiModelsAttachmentsAttachment],
            error_mapper=supplemental_files_post_templates_e92_ab914_error_mapper,
            request_options=request_options,
        )


class AsyncSupplementalFilesWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def supplemental_files_delete_by_activity_6_e842025(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesDeleteByActivity6E842025ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/attachments/activities/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_delete_by_activity6_e842025_error_mapper,
            request_options=request_options,
        )

    async def supplemental_files_delete_by_document_d3_d6_ec90(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesDeleteByDocumentD3D6Ec90ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/attachments/documents/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_delete_by_document_d3_d6_ec90_error_mapper,
            request_options=request_options,
        )

    async def supplemental_files_delete_by_history_a660565_d(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesDeleteByHistoryA660565DErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/attachments/history/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_delete_by_history_a660565_d_error_mapper,
            request_options=request_options,
        )

    async def supplemental_files_delete_by_note_6_c96060_f(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesDeleteByNote6C96060FErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/attachments/notes/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_delete_by_note6_c96060_f_error_mapper,
            request_options=request_options,
        )

    async def supplemental_files_get_by_activity_cf24_b225(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesGetByActivityCf24B225ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier for the activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/attachments/activities/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_get_by_activity_cf24_b225_error_mapper,
            request_options=request_options,
        )

    async def supplemental_files_get_by_document_969374_c4(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesGetByDocument969374C4ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier for the history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/attachments/documents/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_get_by_document969374_c4_error_mapper,
            request_options=request_options,
        )

    async def supplemental_files_get_by_history_c6_fd6_d97(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesGetByHistoryC6Fd6D97ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier for the history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/attachments/history/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_get_by_history_c6_fd6_d97_error_mapper,
            request_options=request_options,
        )

    async def supplemental_files_get_by_note_e6495_e1_b(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesGetByNoteE6495E1BErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier for the note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/attachments/notes/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_get_by_note_e6495_e1_b_error_mapper,
            request_options=request_options,
        )

    async def supplemental_files_get_layout_definition_b202_bfc9(
        self, filename: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesGetLayoutDefinitionB202Bfc9ErrorBody]:
        """Send a ``GET`` request.

        Args:
            filename: The filename for the layout definition.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/layouts/{filename}"),
            path_params=[param[str]("filename", filename)],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_get_layout_definition_b202_bfc9_error_mapper,
            request_options=request_options,
        )

    async def supplemental_files_get_layout_definitions_a76_a2_fac(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsSupplementalFilesLayout], SupplementalFilesGetLayoutDefinitionsA76A2FacErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/layouts"),
            decoder=async_json_decoder[list[ActWebApiModelsSupplementalFilesLayout]],
            error_mapper=supplemental_files_get_layout_definitions_a76_a2_fac_error_mapper,
            request_options=request_options,
        )

    async def supplemental_files_get_upload_status_a24_af9_d4(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SupplementalFilesGetUploadStatusA24Af9D4ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier of the entity being uploaded to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/attachments/{id}/upload-status"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=supplemental_files_get_upload_status_a24_af9_d4_error_mapper,
            request_options=request_options,
        )

    async def supplemental_files_post_activity_attachment_1_e201089(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsAttachmentsAttachment, SupplementalFilesPostActivityAttachment1E201089ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/attachments/activities/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[ActWebApiModelsAttachmentsAttachment],
            error_mapper=supplemental_files_post_activity_attachment1_e201089_error_mapper,
            request_options=request_options,
        )

    async def supplemental_files_post_document_attachments_32_fdfb20(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsAttachmentsAttachment, SupplementalFilesPostDocumentAttachments32Fdfb20ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/attachments/documents/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[ActWebApiModelsAttachmentsAttachment],
            error_mapper=supplemental_files_post_document_attachments32_fdfb20_error_mapper,
            request_options=request_options,
        )

    async def supplemental_files_post_history_attachments_b509_af9_d(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsAttachmentsAttachment, SupplementalFilesPostHistoryAttachmentsB509Af9DErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/attachments/history/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[ActWebApiModelsAttachmentsAttachment],
            error_mapper=supplemental_files_post_history_attachments_b509_af9_d_error_mapper,
            request_options=request_options,
        )

    async def supplemental_files_post_note_attachments_acc89468(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsAttachmentsAttachment, SupplementalFilesPostNoteAttachmentsAcc89468ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/attachments/notes/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[ActWebApiModelsAttachmentsAttachment],
            error_mapper=supplemental_files_post_note_attachments_acc89468_error_mapper,
            request_options=request_options,
        )

    async def supplemental_files_post_templates_e92_ab914(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsAttachmentsAttachment, SupplementalFilesPostTemplatesE92Ab914ErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/templates"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[ActWebApiModelsAttachmentsAttachment],
            error_mapper=supplemental_files_post_templates_e92_ab914_error_mapper,
            request_options=request_options,
        )
