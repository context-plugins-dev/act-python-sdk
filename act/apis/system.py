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
    unwrap,
)
from ..errors.system_get_multilanguage_currencies56_f2_b4_ed_error import (
    SystemGetMultilanguageCurrencies56F2B4EdErrorBody,
    system_get_multilanguage_currencies56_f2_b4_ed_error_mapper,
)
from ..errors.system_get_multilanguage_currency403_c990_d_error import (
    SystemGetMultilanguageCurrency403C990DErrorBody,
    system_get_multilanguage_currency403_c990_d_error_mapper,
)
from ..errors.system_get_multilanguage_currency_deprecated_f1_f71_f04_error import (
    SystemGetMultilanguageCurrencyDeprecatedF1F71F04ErrorBody,
    system_get_multilanguage_currency_deprecated_f1_f71_f04_error_mapper,
)
from ..errors.system_get_serial_number_d9_ef7725_error import (
    SystemGetSerialNumberD9Ef7725ErrorBody,
    system_get_serial_number_d9_ef7725_error_mapper,
)
from ..errors.system_get_version2833248_c_error import (
    SystemGetVersion2833248CErrorBody,
    system_get_version2833248_c_error_mapper,
)
from ..models.act_web_api_models_database_currency import ActWebApiModelsDatabaseCurrency
from ..models.act_web_api_models_utilities_license_info import ActWebApiModelsUtilitiesLicenseInfo
from ..models.act_web_api_models_utilities_system_info import ActWebApiModelsUtilitiesSystemInfo
from ..server.server import Server


class System:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = SystemWithRawResponse(client, server)

    def system_get_multilanguage_currencies_56_f2_b4_ed(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsDatabaseCurrency]:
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
            self._with_raw_response.system_get_multilanguage_currencies_56_f2_b4_ed(request_options=request_options)
        )

    def system_get_multilanguage_currency_deprecated_f1_f71_f04(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsDatabaseCurrency:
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
            self._with_raw_response.system_get_multilanguage_currency_deprecated_f1_f71_f04(
                request_options=request_options
            ),
        )

    def system_get_multilanguage_currency_403_c990_d(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsDatabaseCurrency:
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
            self._with_raw_response.system_get_multilanguage_currency_403_c990_d(request_options=request_options)
        )

    def system_get_serial_number_d9_ef7725(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUtilitiesLicenseInfo:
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
        return unwrap(self._with_raw_response.system_get_serial_number_d9_ef7725(request_options=request_options))

    def system_get_version_2833248_c(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUtilitiesSystemInfo:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unexpected error. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.system_get_version_2833248_c(request_options=request_options))

    @property
    def with_raw_response(self) -> SystemWithRawResponse:
        return self._with_raw_response


class AsyncSystem:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncSystemWithRawResponse(client, server)

    async def system_get_multilanguage_currencies_56_f2_b4_ed(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsDatabaseCurrency]:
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
            await self._with_raw_response.system_get_multilanguage_currencies_56_f2_b4_ed(
                request_options=request_options
            ),
        )

    async def system_get_multilanguage_currency_deprecated_f1_f71_f04(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsDatabaseCurrency:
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
            await self._with_raw_response.system_get_multilanguage_currency_deprecated_f1_f71_f04(
                request_options=request_options
            ),
        )

    async def system_get_multilanguage_currency_403_c990_d(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsDatabaseCurrency:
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
            await self._with_raw_response.system_get_multilanguage_currency_403_c990_d(request_options=request_options)
        )

    async def system_get_serial_number_d9_ef7725(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUtilitiesLicenseInfo:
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
        return unwrap(await self._with_raw_response.system_get_serial_number_d9_ef7725(request_options=request_options))

    async def system_get_version_2833248_c(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUtilitiesSystemInfo:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: Unexpected error. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.system_get_version_2833248_c(request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncSystemWithRawResponse:
        return self._with_raw_response


class SystemWithRawResponse(BaseRawResponse[RawClient, Server]):
    def system_get_multilanguage_currencies_56_f2_b4_ed(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsDatabaseCurrency], SystemGetMultilanguageCurrencies56F2B4EdErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/multilanguage/currencies"),
            decoder=json_decoder[list[ActWebApiModelsDatabaseCurrency]],
            error_mapper=system_get_multilanguage_currencies56_f2_b4_ed_error_mapper,
            request_options=request_options,
        )

    def system_get_multilanguage_currency_deprecated_f1_f71_f04(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsDatabaseCurrency, SystemGetMultilanguageCurrencyDeprecatedF1F71F04ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/multilanguage/currency"),
            decoder=json_decoder[ActWebApiModelsDatabaseCurrency],
            error_mapper=system_get_multilanguage_currency_deprecated_f1_f71_f04_error_mapper,
            request_options=request_options,
        )

    def system_get_multilanguage_currency_403_c990_d(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsDatabaseCurrency, SystemGetMultilanguageCurrency403C990DErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/multilanguage/currencies/current"),
            decoder=json_decoder[ActWebApiModelsDatabaseCurrency],
            error_mapper=system_get_multilanguage_currency403_c990_d_error_mapper,
            request_options=request_options,
        )

    def system_get_serial_number_d9_ef7725(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsUtilitiesLicenseInfo, SystemGetSerialNumberD9Ef7725ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/registration"),
            decoder=json_decoder[ActWebApiModelsUtilitiesLicenseInfo],
            error_mapper=system_get_serial_number_d9_ef7725_error_mapper,
            request_options=request_options,
        )

    def system_get_version_2833248_c(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsUtilitiesSystemInfo, SystemGetVersion2833248CErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/system"),
            decoder=json_decoder[ActWebApiModelsUtilitiesSystemInfo],
            error_mapper=system_get_version2833248_c_error_mapper,
            request_options=request_options,
        )


class AsyncSystemWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def system_get_multilanguage_currencies_56_f2_b4_ed(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsDatabaseCurrency], SystemGetMultilanguageCurrencies56F2B4EdErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/multilanguage/currencies"),
            decoder=async_json_decoder[list[ActWebApiModelsDatabaseCurrency]],
            error_mapper=system_get_multilanguage_currencies56_f2_b4_ed_error_mapper,
            request_options=request_options,
        )

    async def system_get_multilanguage_currency_deprecated_f1_f71_f04(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsDatabaseCurrency, SystemGetMultilanguageCurrencyDeprecatedF1F71F04ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/multilanguage/currency"),
            decoder=async_json_decoder[ActWebApiModelsDatabaseCurrency],
            error_mapper=system_get_multilanguage_currency_deprecated_f1_f71_f04_error_mapper,
            request_options=request_options,
        )

    async def system_get_multilanguage_currency_403_c990_d(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsDatabaseCurrency, SystemGetMultilanguageCurrency403C990DErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/multilanguage/currencies/current"),
            decoder=async_json_decoder[ActWebApiModelsDatabaseCurrency],
            error_mapper=system_get_multilanguage_currency403_c990_d_error_mapper,
            request_options=request_options,
        )

    async def system_get_serial_number_d9_ef7725(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsUtilitiesLicenseInfo, SystemGetSerialNumberD9Ef7725ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/registration"),
            decoder=async_json_decoder[ActWebApiModelsUtilitiesLicenseInfo],
            error_mapper=system_get_serial_number_d9_ef7725_error_mapper,
            request_options=request_options,
        )

    async def system_get_version_2833248_c(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsUtilitiesSystemInfo, SystemGetVersion2833248CErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/system"),
            decoder=async_json_decoder[ActWebApiModelsUtilitiesSystemInfo],
            error_mapper=system_get_version2833248_c_error_mapper,
            request_options=request_options,
        )
