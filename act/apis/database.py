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
    async_empty_response,
    async_json_decoder,
    empty_response,
    form_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.database_delete_database_backup13928_ffb_error import (
    DatabaseDeleteDatabaseBackup13928FfbErrorBody,
    database_delete_database_backup13928_ffb_error_mapper,
)
from ..errors.database_delete_demo_data_e0546_cc6_error import (
    DatabaseDeleteDemoDataE0546Cc6ErrorBody,
    database_delete_demo_data_e0546_cc6_error_mapper,
)
from ..errors.database_get_database_backup_a1_f60887_error import (
    DatabaseGetDatabaseBackupA1F60887ErrorBody,
    database_get_database_backup_a1_f60887_error_mapper,
)
from ..errors.database_get_database_backups202_fe0_bb_error import (
    DatabaseGetDatabaseBackups202Fe0BbErrorBody,
    database_get_database_backups202_fe0_bb_error_mapper,
)
from ..errors.database_get_demo_data_status_d1_cd9_d1_f_error import (
    DatabaseGetDemoDataStatusD1Cd9D1FErrorBody,
    database_get_demo_data_status_d1_cd9_d1_f_error_mapper,
)
from ..errors.database_get_lock1_b68_f9_f3_error import (
    DatabaseGetLock1B68F9F3ErrorBody,
    database_get_lock1_b68_f9_f3_error_mapper,
)
from ..errors.database_get_open_sessions_e10_d6976_error import (
    DatabaseGetOpenSessionsE10D6976ErrorBody,
    database_get_open_sessions_e10_d6976_error_mapper,
)
from ..errors.database_post_database2_ebcd826_error import (
    DatabasePostDatabase2Ebcd826ErrorBody,
    database_post_database2_ebcd826_error_mapper,
)
from ..errors.database_post_database_backup_c5_ec02_be_error import (
    DatabasePostDatabaseBackupC5Ec02BeErrorBody,
    database_post_database_backup_c5_ec02_be_error_mapper,
)
from ..errors.database_post_demo_data8_bc3_a811_error import (
    DatabasePostDemoData8Bc3A811ErrorBody,
    database_post_demo_data8_bc3_a811_error_mapper,
)
from ..errors.database_post_lock59_b1_c239_error import (
    DatabasePostLock59B1C239ErrorBody,
    database_post_lock59_b1_c239_error_mapper,
)
from ..errors.database_post_unlock2_cd3_dc88_error import (
    DatabasePostUnlock2Cd3Dc88ErrorBody,
    database_post_unlock2_cd3_dc88_error_mapper,
)
from ..errors.database_put_database_backup7_e76_a423_error import (
    DatabasePutDatabaseBackup7E76A423ErrorBody,
    database_put_database_backup7_e76_a423_error_mapper,
)
from ..models.act_web_api_models_database_database_backup_info import ActWebApiModelsDatabaseDatabaseBackupInfo
from ..models.act_web_api_models_database_database_backup_user import ActWebApiModelsDatabaseDatabaseBackupUser
from ..models.act_web_api_models_database_lock_result import ActWebApiModelsDatabaseLockResult
from ..models.enums.reason import ReasonOrStr
from ..server.server import Server


class Database:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = DatabaseWithRawResponse(client, server)

    def database_delete_database_backup_13928_ffb(
        self, filename: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            filename: The unique identifier (filename) for a given database backupUser file.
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
            self._with_raw_response.database_delete_database_backup_13928_ffb(filename, request_options=request_options)
        )

    def database_delete_demo_data_e0546_cc6(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.database_delete_demo_data_e0546_cc6(request_options=request_options))

    def database_get_database_backup_a1_f60887(
        self, filename: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsDatabaseDatabaseBackupInfo:
        """Send a ``GET`` request.

        Args:
            filename: The unique identifier (filename) for a given database backupUser file.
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
            self._with_raw_response.database_get_database_backup_a1_f60887(filename, request_options=request_options)
        )

    def database_get_database_backups_202_fe0_bb(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsDatabaseDatabaseBackupInfo:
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
        return unwrap(self._with_raw_response.database_get_database_backups_202_fe0_bb(request_options=request_options))

    def database_get_demo_data_status_d1_cd9_d1_f(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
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
            self._with_raw_response.database_get_demo_data_status_d1_cd9_d1_f(request_options=request_options)
        )

    def database_get_lock_1_b68_f9_f3(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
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
        return unwrap(self._with_raw_response.database_get_lock_1_b68_f9_f3(request_options=request_options))

    def database_get_open_sessions_e10_d6976(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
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
        return unwrap(self._with_raw_response.database_get_open_sessions_e10_d6976(request_options=request_options))

    def database_post_database_backup_c5_ec02_be(
        self,
        *,
        username: str | None = None,
        password: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsDatabaseDatabaseBackupUser:
        """Send a ``POST`` request.

        Args:
            username: An Act! user that has administrative privileges
            password: The password that will be used to secure the database basckup file.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted indicates that the request is accepted for processing, but the processing has not been completed.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.database_post_database_backup_c5_ec02_be(
                username=username, password=password, request_options=request_options
            ),
        )

    def database_post_database_2_ebcd826(
        self,
        database_name: str,
        username: str,
        password: str,
        *,
        shared: bool | None = None,
        currency: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Send a ``POST`` request.

        Args:
            database_name: Database name (no spaces, punctuation, and must begin with a letter) Maximum length is 32
                characters.
            username: The database administrator
            password: The database administrator's password.
            shared: Database will be a shared
            currency: The currency format that will be used (default if not supplied). api/multilanguage/currencies --
                (DisplayText)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.database_post_database_2_ebcd826(
                database_name, username, password, shared=shared, currency=currency, request_options=request_options
            ),
        )

    def database_post_demo_data_8_bc3_a811(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.database_post_demo_data_8_bc3_a811(request_options=request_options))

    def database_post_lock_59_b1_c239(
        self,
        *,
        comments: str | None = None,
        delay_until_lock: int | None = None,
        reason: ReasonOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsDatabaseLockResult:
        """Send a ``POST`` request.

        Args:
            comments: A brief description for the database lock.
            delay_until_lock: The number of minutes to delay before a lock is placed on the database.
            reason: The reason for the lock.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.database_post_lock_59_b1_c239(
                comments=comments, delay_until_lock=delay_until_lock, reason=reason, request_options=request_options
            ),
        )

    def database_post_unlock_2_cd3_dc88(self, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.database_post_unlock_2_cd3_dc88(request_options=request_options))

    def database_put_database_backup_7_e76_a423(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsDatabaseDatabaseBackupUser:
        """Send a ``PUT`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted indicates that the request is accepted for processing, but the processing has not been completed.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.database_put_database_backup_7_e76_a423(request_options=request_options))

    @property
    def with_raw_response(self) -> DatabaseWithRawResponse:
        return self._with_raw_response


class AsyncDatabase:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncDatabaseWithRawResponse(client, server)

    async def database_delete_database_backup_13928_ffb(
        self, filename: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            filename: The unique identifier (filename) for a given database backupUser file.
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
            await self._with_raw_response.database_delete_database_backup_13928_ffb(
                filename, request_options=request_options
            ),
        )

    async def database_delete_demo_data_e0546_cc6(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.database_delete_demo_data_e0546_cc6(request_options=request_options)
        )

    async def database_get_database_backup_a1_f60887(
        self, filename: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsDatabaseDatabaseBackupInfo:
        """Send a ``GET`` request.

        Args:
            filename: The unique identifier (filename) for a given database backupUser file.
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
            await self._with_raw_response.database_get_database_backup_a1_f60887(
                filename, request_options=request_options
            ),
        )

    async def database_get_database_backups_202_fe0_bb(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsDatabaseDatabaseBackupInfo:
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
            await self._with_raw_response.database_get_database_backups_202_fe0_bb(request_options=request_options)
        )

    async def database_get_demo_data_status_d1_cd9_d1_f(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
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
            await self._with_raw_response.database_get_demo_data_status_d1_cd9_d1_f(request_options=request_options)
        )

    async def database_get_lock_1_b68_f9_f3(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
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
        return unwrap(await self._with_raw_response.database_get_lock_1_b68_f9_f3(request_options=request_options))

    async def database_get_open_sessions_e10_d6976(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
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
            await self._with_raw_response.database_get_open_sessions_e10_d6976(request_options=request_options)
        )

    async def database_post_database_backup_c5_ec02_be(
        self,
        *,
        username: str | None = None,
        password: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsDatabaseDatabaseBackupUser:
        """Send a ``POST`` request.

        Args:
            username: An Act! user that has administrative privileges
            password: The password that will be used to secure the database basckup file.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted indicates that the request is accepted for processing, but the processing has not been completed.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.database_post_database_backup_c5_ec02_be(
                username=username, password=password, request_options=request_options
            ),
        )

    async def database_post_database_2_ebcd826(
        self,
        database_name: str,
        username: str,
        password: str,
        *,
        shared: bool | None = None,
        currency: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Send a ``POST`` request.

        Args:
            database_name: Database name (no spaces, punctuation, and must begin with a letter) Maximum length is 32
                characters.
            username: The database administrator
            password: The database administrator's password.
            shared: Database will be a shared
            currency: The currency format that will be used (default if not supplied). api/multilanguage/currencies --
                (DisplayText)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.database_post_database_2_ebcd826(
                database_name, username, password, shared=shared, currency=currency, request_options=request_options
            ),
        )

    async def database_post_demo_data_8_bc3_a811(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.database_post_demo_data_8_bc3_a811(request_options=request_options))

    async def database_post_lock_59_b1_c239(
        self,
        *,
        comments: str | None = None,
        delay_until_lock: int | None = None,
        reason: ReasonOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsDatabaseLockResult:
        """Send a ``POST`` request.

        Args:
            comments: A brief description for the database lock.
            delay_until_lock: The number of minutes to delay before a lock is placed on the database.
            reason: The reason for the lock.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.database_post_lock_59_b1_c239(
                comments=comments, delay_until_lock=delay_until_lock, reason=reason, request_options=request_options
            ),
        )

    async def database_post_unlock_2_cd3_dc88(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.database_post_unlock_2_cd3_dc88(request_options=request_options))

    async def database_put_database_backup_7_e76_a423(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsDatabaseDatabaseBackupUser:
        """Send a ``PUT`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Accepted indicates that the request is accepted for processing, but the processing has not been completed.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.database_put_database_backup_7_e76_a423(request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncDatabaseWithRawResponse:
        return self._with_raw_response


class DatabaseWithRawResponse(BaseRawResponse[RawClient, Server]):
    def database_delete_database_backup_13928_ffb(
        self, filename: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DatabaseDeleteDatabaseBackup13928FfbErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            filename: The unique identifier (filename) for a given database backupUser file.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/database/backups/{filename}"),
            path_params=[param[str]("filename", filename)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=database_delete_database_backup13928_ffb_error_mapper,
            request_options=request_options,
        )

    def database_delete_demo_data_e0546_cc6(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DatabaseDeleteDemoDataE0546Cc6ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/database/demo-data"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=database_delete_demo_data_e0546_cc6_error_mapper,
            request_options=request_options,
        )

    def database_get_database_backup_a1_f60887(
        self, filename: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsDatabaseDatabaseBackupInfo, DatabaseGetDatabaseBackupA1F60887ErrorBody]:
        """Send a ``GET`` request.

        Args:
            filename: The unique identifier (filename) for a given database backupUser file.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/database/backups/{filename}"),
            path_params=[param[str]("filename", filename)],
            decoder=json_decoder[ActWebApiModelsDatabaseDatabaseBackupInfo],
            error_mapper=database_get_database_backup_a1_f60887_error_mapper,
            request_options=request_options,
        )

    def database_get_database_backups_202_fe0_bb(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsDatabaseDatabaseBackupInfo, DatabaseGetDatabaseBackups202Fe0BbErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/database/backups"),
            decoder=json_decoder[ActWebApiModelsDatabaseDatabaseBackupInfo],
            error_mapper=database_get_database_backups202_fe0_bb_error_mapper,
            request_options=request_options,
        )

    def database_get_demo_data_status_d1_cd9_d1_f(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DatabaseGetDemoDataStatusD1Cd9D1FErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/database/demo-data-status"),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=database_get_demo_data_status_d1_cd9_d1_f_error_mapper,
            request_options=request_options,
        )

    def database_get_lock_1_b68_f9_f3(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DatabaseGetLock1B68F9F3ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/database/maintenance/lock"),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=database_get_lock1_b68_f9_f3_error_mapper,
            request_options=request_options,
        )

    def database_get_open_sessions_e10_d6976(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DatabaseGetOpenSessionsE10D6976ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opened/sessions"),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=database_get_open_sessions_e10_d6976_error_mapper,
            request_options=request_options,
        )

    def database_post_database_backup_c5_ec02_be(
        self,
        *,
        username: str | None = None,
        password: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsDatabaseDatabaseBackupUser, DatabasePostDatabaseBackupC5Ec02BeErrorBody]:
        """Send a ``POST`` request.

        Args:
            username: An Act! user that has administrative privileges
            password: The password that will be used to secure the database basckup file.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/database/backups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("username", username), param[str | None]("password", password)),
            decoder=json_decoder[ActWebApiModelsDatabaseDatabaseBackupUser],
            error_mapper=database_post_database_backup_c5_ec02_be_error_mapper,
            request_options=request_options,
        )

    def database_post_database_2_ebcd826(
        self,
        database_name: str,
        username: str,
        password: str,
        *,
        shared: bool | None = None,
        currency: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DatabasePostDatabase2Ebcd826ErrorBody]:
        """Send a ``POST`` request.

        Args:
            database_name: Database name (no spaces, punctuation, and must begin with a letter) Maximum length is 32
                characters.
            username: The database administrator
            password: The database administrator's password.
            shared: Database will be a shared
            currency: The currency format that will be used (default if not supplied). api/multilanguage/currencies --
                (DisplayText)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/database"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str]("databaseName", database_name),
                param[str]("username", username),
                param[str]("password", password),
                param[bool | None]("shared", shared),
                param[str | None]("currency", currency),
            ),
            decoder=empty_response,
            error_mapper=database_post_database2_ebcd826_error_mapper,
            request_options=request_options,
        )

    def database_post_demo_data_8_bc3_a811(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DatabasePostDemoData8Bc3A811ErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/database/demo-data"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=database_post_demo_data8_bc3_a811_error_mapper,
            request_options=request_options,
        )

    def database_post_lock_59_b1_c239(
        self,
        *,
        comments: str | None = None,
        delay_until_lock: int | None = None,
        reason: ReasonOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsDatabaseLockResult, DatabasePostLock59B1C239ErrorBody]:
        """Send a ``POST`` request.

        Args:
            comments: A brief description for the database lock.
            delay_until_lock: The number of minutes to delay before a lock is placed on the database.
            reason: The reason for the lock.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/database/maintenance/lock"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("comments", comments),
                param[int | None]("delayUntilLock", delay_until_lock),
                param[ReasonOrStr | None]("reason", reason),
            ),
            decoder=json_decoder[ActWebApiModelsDatabaseLockResult],
            error_mapper=database_post_lock59_b1_c239_error_mapper,
            request_options=request_options,
        )

    def database_post_unlock_2_cd3_dc88(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DatabasePostUnlock2Cd3Dc88ErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/database/maintenance/unlock"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=database_post_unlock2_cd3_dc88_error_mapper,
            request_options=request_options,
        )

    def database_put_database_backup_7_e76_a423(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsDatabaseDatabaseBackupUser, DatabasePutDatabaseBackup7E76A423ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/database/backups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[ActWebApiModelsDatabaseDatabaseBackupUser],
            error_mapper=database_put_database_backup7_e76_a423_error_mapper,
            request_options=request_options,
        )


class AsyncDatabaseWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def database_delete_database_backup_13928_ffb(
        self, filename: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DatabaseDeleteDatabaseBackup13928FfbErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            filename: The unique identifier (filename) for a given database backupUser file.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/database/backups/{filename}"),
            path_params=[param[str]("filename", filename)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=database_delete_database_backup13928_ffb_error_mapper,
            request_options=request_options,
        )

    async def database_delete_demo_data_e0546_cc6(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DatabaseDeleteDemoDataE0546Cc6ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/database/demo-data"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=database_delete_demo_data_e0546_cc6_error_mapper,
            request_options=request_options,
        )

    async def database_get_database_backup_a1_f60887(
        self, filename: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsDatabaseDatabaseBackupInfo, DatabaseGetDatabaseBackupA1F60887ErrorBody]:
        """Send a ``GET`` request.

        Args:
            filename: The unique identifier (filename) for a given database backupUser file.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/database/backups/{filename}"),
            path_params=[param[str]("filename", filename)],
            decoder=async_json_decoder[ActWebApiModelsDatabaseDatabaseBackupInfo],
            error_mapper=database_get_database_backup_a1_f60887_error_mapper,
            request_options=request_options,
        )

    async def database_get_database_backups_202_fe0_bb(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsDatabaseDatabaseBackupInfo, DatabaseGetDatabaseBackups202Fe0BbErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/database/backups"),
            decoder=async_json_decoder[ActWebApiModelsDatabaseDatabaseBackupInfo],
            error_mapper=database_get_database_backups202_fe0_bb_error_mapper,
            request_options=request_options,
        )

    async def database_get_demo_data_status_d1_cd9_d1_f(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DatabaseGetDemoDataStatusD1Cd9D1FErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/database/demo-data-status"),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=database_get_demo_data_status_d1_cd9_d1_f_error_mapper,
            request_options=request_options,
        )

    async def database_get_lock_1_b68_f9_f3(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DatabaseGetLock1B68F9F3ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/database/maintenance/lock"),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=database_get_lock1_b68_f9_f3_error_mapper,
            request_options=request_options,
        )

    async def database_get_open_sessions_e10_d6976(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DatabaseGetOpenSessionsE10D6976ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opened/sessions"),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=database_get_open_sessions_e10_d6976_error_mapper,
            request_options=request_options,
        )

    async def database_post_database_backup_c5_ec02_be(
        self,
        *,
        username: str | None = None,
        password: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsDatabaseDatabaseBackupUser, DatabasePostDatabaseBackupC5Ec02BeErrorBody]:
        """Send a ``POST`` request.

        Args:
            username: An Act! user that has administrative privileges
            password: The password that will be used to secure the database basckup file.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/database/backups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("username", username), param[str | None]("password", password)),
            decoder=async_json_decoder[ActWebApiModelsDatabaseDatabaseBackupUser],
            error_mapper=database_post_database_backup_c5_ec02_be_error_mapper,
            request_options=request_options,
        )

    async def database_post_database_2_ebcd826(
        self,
        database_name: str,
        username: str,
        password: str,
        *,
        shared: bool | None = None,
        currency: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DatabasePostDatabase2Ebcd826ErrorBody]:
        """Send a ``POST`` request.

        Args:
            database_name: Database name (no spaces, punctuation, and must begin with a letter) Maximum length is 32
                characters.
            username: The database administrator
            password: The database administrator's password.
            shared: Database will be a shared
            currency: The currency format that will be used (default if not supplied). api/multilanguage/currencies --
                (DisplayText)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/database"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str]("databaseName", database_name),
                param[str]("username", username),
                param[str]("password", password),
                param[bool | None]("shared", shared),
                param[str | None]("currency", currency),
            ),
            decoder=async_empty_response,
            error_mapper=database_post_database2_ebcd826_error_mapper,
            request_options=request_options,
        )

    async def database_post_demo_data_8_bc3_a811(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DatabasePostDemoData8Bc3A811ErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/database/demo-data"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=database_post_demo_data8_bc3_a811_error_mapper,
            request_options=request_options,
        )

    async def database_post_lock_59_b1_c239(
        self,
        *,
        comments: str | None = None,
        delay_until_lock: int | None = None,
        reason: ReasonOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsDatabaseLockResult, DatabasePostLock59B1C239ErrorBody]:
        """Send a ``POST`` request.

        Args:
            comments: A brief description for the database lock.
            delay_until_lock: The number of minutes to delay before a lock is placed on the database.
            reason: The reason for the lock.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/database/maintenance/lock"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("comments", comments),
                param[int | None]("delayUntilLock", delay_until_lock),
                param[ReasonOrStr | None]("reason", reason),
            ),
            decoder=async_json_decoder[ActWebApiModelsDatabaseLockResult],
            error_mapper=database_post_lock59_b1_c239_error_mapper,
            request_options=request_options,
        )

    async def database_post_unlock_2_cd3_dc88(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DatabasePostUnlock2Cd3Dc88ErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/database/maintenance/unlock"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=database_post_unlock2_cd3_dc88_error_mapper,
            request_options=request_options,
        )

    async def database_put_database_backup_7_e76_a423(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsDatabaseDatabaseBackupUser, DatabasePutDatabaseBackup7E76A423ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/database/backups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[ActWebApiModelsDatabaseDatabaseBackupUser],
            error_mapper=database_put_database_backup7_e76_a423_error_mapper,
            request_options=request_options,
        )
