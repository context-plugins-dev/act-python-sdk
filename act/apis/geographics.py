from __future__ import annotations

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
    json_decoder,
    param,
    unwrap,
)
from ..errors.geographics_delete_phone_mask6_e1968_fc_error import (
    GeographicsDeletePhoneMask6E1968FcErrorBody,
    geographics_delete_phone_mask6_e1968_fc_error_mapper,
)
from ..errors.geographics_get_contact_geolocations88_fa78_ba_error import (
    GeographicsGetContactGeolocations88Fa78BaErrorBody,
    geographics_get_contact_geolocations88_fa78_ba_error_mapper,
)
from ..errors.geographics_get_countries36346831_error import (
    GeographicsGetCountries36346831ErrorBody,
    geographics_get_countries36346831_error_mapper,
)
from ..errors.geographics_get_phone_formats_df3_dde31_error import (
    GeographicsGetPhoneFormatsDf3Dde31ErrorBody,
    geographics_get_phone_formats_df3_dde31_error_mapper,
)
from ..errors.geographics_put_default_phone_mask_b645_f864_error import (
    GeographicsPutDefaultPhoneMaskB645F864ErrorBody,
    geographics_put_default_phone_mask_b645_f864_error_mapper,
)
from ..models.act_web_api_models_geographics_contact_count_by_location import (
    ActWebApiModelsGeographicsContactCountByLocation,
)
from ..models.act_web_api_models_geographics_country import ActWebApiModelsGeographicsCountry
from ..models.act_web_api_models_geographics_mask import ActWebApiModelsGeographicsMask
from ..server.server import Server


class Geographics:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = GeographicsWithRawResponse(client, server)

    def geographics_delete_phone_mask_6_e1968_fc(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given mask.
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
            self._with_raw_response.geographics_delete_phone_mask_6_e1968_fc(id_, request_options=request_options)
        )

    def geographics_get_contact_geolocations_88_fa78_ba(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsGeographicsContactCountByLocation]:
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
            self._with_raw_response.geographics_get_contact_geolocations_88_fa78_ba(request_options=request_options)
        )

    def geographics_get_countries_36346831(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsGeographicsCountry]:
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
        return unwrap(self._with_raw_response.geographics_get_countries_36346831(request_options=request_options))

    def geographics_get_phone_formats_df3_dde31(
        self, *, refresh: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsGeographicsMask]:
        """Send a ``GET`` request.

        Args:
            refresh: Refreshing the Act! phone format mask cache.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.geographics_get_phone_formats_df3_dde31(
                refresh=refresh, request_options=request_options
            ),
        )

    def geographics_put_default_phone_mask_b645_f864(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsGeographicsMask:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given mask.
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
            self._with_raw_response.geographics_put_default_phone_mask_b645_f864(id_, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> GeographicsWithRawResponse:
        return self._with_raw_response


class AsyncGeographics:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncGeographicsWithRawResponse(client, server)

    async def geographics_delete_phone_mask_6_e1968_fc(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given mask.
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
            await self._with_raw_response.geographics_delete_phone_mask_6_e1968_fc(id_, request_options=request_options)
        )

    async def geographics_get_contact_geolocations_88_fa78_ba(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsGeographicsContactCountByLocation]:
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
            await self._with_raw_response.geographics_get_contact_geolocations_88_fa78_ba(
                request_options=request_options
            ),
        )

    async def geographics_get_countries_36346831(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsGeographicsCountry]:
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
        return unwrap(await self._with_raw_response.geographics_get_countries_36346831(request_options=request_options))

    async def geographics_get_phone_formats_df3_dde31(
        self, *, refresh: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsGeographicsMask]:
        """Send a ``GET`` request.

        Args:
            refresh: Refreshing the Act! phone format mask cache.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.geographics_get_phone_formats_df3_dde31(
                refresh=refresh, request_options=request_options
            ),
        )

    async def geographics_put_default_phone_mask_b645_f864(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsGeographicsMask:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given mask.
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
            await self._with_raw_response.geographics_put_default_phone_mask_b645_f864(
                id_, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGeographicsWithRawResponse:
        return self._with_raw_response


class GeographicsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def geographics_delete_phone_mask_6_e1968_fc(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GeographicsDeletePhoneMask6E1968FcErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given mask.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/geographics/phonenumber/masks/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=geographics_delete_phone_mask6_e1968_fc_error_mapper,
            request_options=request_options,
        )

    def geographics_get_contact_geolocations_88_fa78_ba(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsGeographicsContactCountByLocation], GeographicsGetContactGeolocations88Fa78BaErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/geographics/contact-geolocation"),
            decoder=json_decoder[list[ActWebApiModelsGeographicsContactCountByLocation]],
            error_mapper=geographics_get_contact_geolocations88_fa78_ba_error_mapper,
            request_options=request_options,
        )

    def geographics_get_countries_36346831(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsGeographicsCountry], GeographicsGetCountries36346831ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/geographics/phonenumber/countries"),
            decoder=json_decoder[list[ActWebApiModelsGeographicsCountry]],
            error_mapper=geographics_get_countries36346831_error_mapper,
            request_options=request_options,
        )

    def geographics_get_phone_formats_df3_dde31(
        self, *, refresh: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsGeographicsMask], GeographicsGetPhoneFormatsDf3Dde31ErrorBody]:
        """Send a ``GET`` request.

        Args:
            refresh: Refreshing the Act! phone format mask cache.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/geographics/phonenumber/masks"),
            query_params=[param[bool | None]("refresh", refresh)],
            decoder=json_decoder[list[ActWebApiModelsGeographicsMask]],
            error_mapper=geographics_get_phone_formats_df3_dde31_error_mapper,
            request_options=request_options,
        )

    def geographics_put_default_phone_mask_b645_f864(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsGeographicsMask, GeographicsPutDefaultPhoneMaskB645F864ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given mask.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/geographics/phonenumber/default-masks/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[ActWebApiModelsGeographicsMask],
            error_mapper=geographics_put_default_phone_mask_b645_f864_error_mapper,
            request_options=request_options,
        )


class AsyncGeographicsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def geographics_delete_phone_mask_6_e1968_fc(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, GeographicsDeletePhoneMask6E1968FcErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given mask.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/geographics/phonenumber/masks/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=geographics_delete_phone_mask6_e1968_fc_error_mapper,
            request_options=request_options,
        )

    async def geographics_get_contact_geolocations_88_fa78_ba(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsGeographicsContactCountByLocation], GeographicsGetContactGeolocations88Fa78BaErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/geographics/contact-geolocation"),
            decoder=async_json_decoder[list[ActWebApiModelsGeographicsContactCountByLocation]],
            error_mapper=geographics_get_contact_geolocations88_fa78_ba_error_mapper,
            request_options=request_options,
        )

    async def geographics_get_countries_36346831(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsGeographicsCountry], GeographicsGetCountries36346831ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/geographics/phonenumber/countries"),
            decoder=async_json_decoder[list[ActWebApiModelsGeographicsCountry]],
            error_mapper=geographics_get_countries36346831_error_mapper,
            request_options=request_options,
        )

    async def geographics_get_phone_formats_df3_dde31(
        self, *, refresh: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsGeographicsMask], GeographicsGetPhoneFormatsDf3Dde31ErrorBody]:
        """Send a ``GET`` request.

        Args:
            refresh: Refreshing the Act! phone format mask cache.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/geographics/phonenumber/masks"),
            query_params=[param[bool | None]("refresh", refresh)],
            decoder=async_json_decoder[list[ActWebApiModelsGeographicsMask]],
            error_mapper=geographics_get_phone_formats_df3_dde31_error_mapper,
            request_options=request_options,
        )

    async def geographics_put_default_phone_mask_b645_f864(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsGeographicsMask, GeographicsPutDefaultPhoneMaskB645F864ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given mask.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/geographics/phonenumber/default-masks/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[ActWebApiModelsGeographicsMask],
            error_mapper=geographics_put_default_phone_mask_b645_f864_error_mapper,
            request_options=request_options,
        )
