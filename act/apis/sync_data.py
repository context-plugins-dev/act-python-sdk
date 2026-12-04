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
from ..errors.sync_data_post_refresh_email_integarion_cache480299_e9_error import (
    SyncDataPostRefreshEmailIntegarionCache480299E9ErrorBody,
    sync_data_post_refresh_email_integarion_cache480299_e9_error_mapper,
)
from ..errors.sync_data_post_search_contacts_by_business_email094_fd90_d_error import (
    SyncDataPostSearchContactsByBusinessEmail094Fd90DErrorBody,
    sync_data_post_search_contacts_by_business_email094_fd90_d_error_mapper,
)
from ..errors.sync_data_post_search_synced_calendar_uids_ac7119_f4_error import (
    SyncDataPostSearchSyncedCalendarUidsAc7119F4ErrorBody,
    sync_data_post_search_synced_calendar_uids_ac7119_f4_error_mapper,
)
from ..errors.sync_data_post_search_synced_external_id8_f2_c702_d_error import (
    SyncDataPostSearchSyncedExternalId8F2C702DErrorBody,
    sync_data_post_search_synced_external_id8_f2_c702_d_error_mapper,
)
from ..models.act_web_api_models_sync_data_activity_sync_info import ActWebApiModelsSyncDataActivitySyncInfo
from ..server.server import Server


class SyncData:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = SyncDataWithRawResponse(client, server)

    def sync_data_post_refresh_email_integarion_cache_480299_e9(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created indicates that the request resulted in a new resource created for non-authenticated user before the
            response was sent.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.sync_data_post_refresh_email_integarion_cache_480299_e9(
                request_options=request_options
            ),
        )

    def sync_data_post_search_contacts_by_business_email_094_fd90_d(
        self, body: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, str]:
        """Send a ``POST`` request.

        Args:
            body: Array of business emails.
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
            self._with_raw_response.sync_data_post_search_contacts_by_business_email_094_fd90_d(
                body, request_options=request_options
            ),
        )

    def sync_data_post_search_synced_calendar_uids_ac7119_f4(
        self, body: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsSyncDataActivitySyncInfo]:
        """Send a ``POST`` request.

        Args:
            body: Array of calendar uids.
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
            self._with_raw_response.sync_data_post_search_synced_calendar_uids_ac7119_f4(
                body, request_options=request_options
            ),
        )

    def sync_data_post_search_synced_external_id_8_f2_c702_d(
        self, body: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> list[str]:
        """Send a ``POST`` request.

        Args:
            body: Array of external ids.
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
            self._with_raw_response.sync_data_post_search_synced_external_id_8_f2_c702_d(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> SyncDataWithRawResponse:
        return self._with_raw_response


class AsyncSyncData:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncSyncDataWithRawResponse(client, server)

    async def sync_data_post_refresh_email_integarion_cache_480299_e9(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created indicates that the request resulted in a new resource created for non-authenticated user before the
            response was sent.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.sync_data_post_refresh_email_integarion_cache_480299_e9(
                request_options=request_options
            ),
        )

    async def sync_data_post_search_contacts_by_business_email_094_fd90_d(
        self, body: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, str]:
        """Send a ``POST`` request.

        Args:
            body: Array of business emails.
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
            await self._with_raw_response.sync_data_post_search_contacts_by_business_email_094_fd90_d(
                body, request_options=request_options
            ),
        )

    async def sync_data_post_search_synced_calendar_uids_ac7119_f4(
        self, body: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsSyncDataActivitySyncInfo]:
        """Send a ``POST`` request.

        Args:
            body: Array of calendar uids.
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
            await self._with_raw_response.sync_data_post_search_synced_calendar_uids_ac7119_f4(
                body, request_options=request_options
            ),
        )

    async def sync_data_post_search_synced_external_id_8_f2_c702_d(
        self, body: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[str]:
        """Send a ``POST`` request.

        Args:
            body: Array of external ids.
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
            await self._with_raw_response.sync_data_post_search_synced_external_id_8_f2_c702_d(
                body, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncSyncDataWithRawResponse:
        return self._with_raw_response


class SyncDataWithRawResponse(BaseRawResponse[RawClient, Server]):
    def sync_data_post_refresh_email_integarion_cache_480299_e9(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SyncDataPostRefreshEmailIntegarionCache480299E9ErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/email-integration-cache-refresh"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=sync_data_post_refresh_email_integarion_cache480299_e9_error_mapper,
            request_options=request_options,
        )

    def sync_data_post_search_contacts_by_business_email_094_fd90_d(
        self, body: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, str], SyncDataPostSearchContactsByBusinessEmail094Fd90DErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: Array of business emails.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/sync-data/search-contacts-by-business-email"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[str]](body),
            decoder=json_decoder[dict[str, str]],
            error_mapper=sync_data_post_search_contacts_by_business_email094_fd90_d_error_mapper,
            request_options=request_options,
        )

    def sync_data_post_search_synced_calendar_uids_ac7119_f4(
        self, body: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsSyncDataActivitySyncInfo], SyncDataPostSearchSyncedCalendarUidsAc7119F4ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            body: Array of calendar uids.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/sync-data/search-synced-calendar-uids"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[str]](body),
            decoder=json_decoder[list[ActWebApiModelsSyncDataActivitySyncInfo]],
            error_mapper=sync_data_post_search_synced_calendar_uids_ac7119_f4_error_mapper,
            request_options=request_options,
        )

    def sync_data_post_search_synced_external_id_8_f2_c702_d(
        self, body: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[str], SyncDataPostSearchSyncedExternalId8F2C702DErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: Array of external ids.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/sync-data/search-synced-external-ids"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[str]](body),
            decoder=json_decoder[list[str]],
            error_mapper=sync_data_post_search_synced_external_id8_f2_c702_d_error_mapper,
            request_options=request_options,
        )


class AsyncSyncDataWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def sync_data_post_refresh_email_integarion_cache_480299_e9(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], SyncDataPostRefreshEmailIntegarionCache480299E9ErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/email-integration-cache-refresh"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=sync_data_post_refresh_email_integarion_cache480299_e9_error_mapper,
            request_options=request_options,
        )

    async def sync_data_post_search_contacts_by_business_email_094_fd90_d(
        self, body: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, str], SyncDataPostSearchContactsByBusinessEmail094Fd90DErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: Array of business emails.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/sync-data/search-contacts-by-business-email"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[str]](body),
            decoder=async_json_decoder[dict[str, str]],
            error_mapper=sync_data_post_search_contacts_by_business_email094_fd90_d_error_mapper,
            request_options=request_options,
        )

    async def sync_data_post_search_synced_calendar_uids_ac7119_f4(
        self, body: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsSyncDataActivitySyncInfo], SyncDataPostSearchSyncedCalendarUidsAc7119F4ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            body: Array of calendar uids.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/sync-data/search-synced-calendar-uids"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[str]](body),
            decoder=async_json_decoder[list[ActWebApiModelsSyncDataActivitySyncInfo]],
            error_mapper=sync_data_post_search_synced_calendar_uids_ac7119_f4_error_mapper,
            request_options=request_options,
        )

    async def sync_data_post_search_synced_external_id_8_f2_c702_d(
        self, body: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[str], SyncDataPostSearchSyncedExternalId8F2C702DErrorBody]:
        """Send a ``POST`` request.

        Args:
            body: Array of external ids.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/sync-data/search-synced-external-ids"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[str]](body),
            decoder=async_json_decoder[list[str]],
            error_mapper=sync_data_post_search_synced_external_id8_f2_c702_d_error_mapper,
            request_options=request_options,
        )
