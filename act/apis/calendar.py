from __future__ import annotations

from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    async_json_decoder,
    form_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.calendar_get4342_d274_error import CalendarGet4342D274ErrorBody, calendar_get4342_d274_error_mapper
from ..errors.calendar_get_preferences_ad38_d5_be_error import (
    CalendarGetPreferencesAd38D5BeErrorBody,
    calendar_get_preferences_ad38_d5_be_error_mapper,
)
from ..errors.calendar_post_preference4_e44150_a_error import (
    CalendarPostPreference4E44150AErrorBody,
    calendar_post_preference4_e44150_a_error_mapper,
)
from ..errors.calendar_put_preference_de71004_c_error import (
    CalendarPutPreferenceDe71004CErrorBody,
    calendar_put_preference_de71004_c_error_mapper,
)
from ..models.act_web_api_models_calendar_calendar_preferences import ActWebApiModelsCalendarCalendarPreferences
from ..models.act_web_api_models_calendar_schedule import ActWebApiModelsCalendarSchedule
from ..models.enums.firs_day_of_week import FirsDayOfWeekOrStr
from ..models.enums.firs_day_of_work_week import FirsDayOfWorkWeekOrStr
from ..server.server import Server


class Calendar:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = CalendarWithRawResponse(client, server)

    def calendar_get_preferences_ad38_d5_be(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsCalendarCalendarPreferences:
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
        return unwrap(self._with_raw_response.calendar_get_preferences_ad38_d5_be(request_options=request_options))

    def calendar_get_4342_d274(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsCalendarSchedule:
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
        return unwrap(self._with_raw_response.calendar_get_4342_d274(request_options=request_options))

    def calendar_post_preference_4_e44150_a(
        self,
        *,
        firs_day_of_work_week: FirsDayOfWorkWeekOrStr | None = None,
        number_of_work_week_days: int | None = None,
        start_time: RFC3339DateTime | None = None,
        end_tme: RFC3339DateTime | None = None,
        daily_calendar_increment: int | None = None,
        work_week_calendar_increment: int | None = None,
        firs_day_of_week: FirsDayOfWeekOrStr | None = None,
        first_week_of_year_month: int | None = None,
        first_week_of_year_day: int | None = None,
        calendar_show_on: str | None = None,
        enable_popups_for: str | None = None,
        activity_duration_banner: int | None = None,
        display_events: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsCalendarCalendarPreferences:
        """Send a ``POST`` request.

        Args:
            firs_day_of_work_week: Value sent with the request.
            number_of_work_week_days: Value sent with the request.
            start_time: Value sent with the request.
            end_tme: Value sent with the request.
            daily_calendar_increment: Value sent with the request.
            work_week_calendar_increment: Value sent with the request.
            firs_day_of_week: Value sent with the request.
            first_week_of_year_month: Value sent with the request.
            first_week_of_year_day: Value sent with the request.
            calendar_show_on: Value sent with the request.
            enable_popups_for: Value sent with the request.
            activity_duration_banner: Value sent with the request.
            display_events: Value sent with the request.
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
            self._with_raw_response.calendar_post_preference_4_e44150_a(
                firs_day_of_work_week=firs_day_of_work_week,
                number_of_work_week_days=number_of_work_week_days,
                start_time=start_time,
                end_tme=end_tme,
                daily_calendar_increment=daily_calendar_increment,
                work_week_calendar_increment=work_week_calendar_increment,
                firs_day_of_week=firs_day_of_week,
                first_week_of_year_month=first_week_of_year_month,
                first_week_of_year_day=first_week_of_year_day,
                calendar_show_on=calendar_show_on,
                enable_popups_for=enable_popups_for,
                activity_duration_banner=activity_duration_banner,
                display_events=display_events,
                request_options=request_options,
            ),
        )

    def calendar_put_preference_de71004_c(
        self,
        *,
        firs_day_of_work_week: FirsDayOfWorkWeekOrStr | None = None,
        number_of_work_week_days: int | None = None,
        start_time: RFC3339DateTime | None = None,
        end_tme: RFC3339DateTime | None = None,
        daily_calendar_increment: int | None = None,
        work_week_calendar_increment: int | None = None,
        firs_day_of_week: FirsDayOfWeekOrStr | None = None,
        first_week_of_year_month: int | None = None,
        first_week_of_year_day: int | None = None,
        calendar_show_on: str | None = None,
        enable_popups_for: str | None = None,
        activity_duration_banner: int | None = None,
        display_events: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsCalendarCalendarPreferences:
        """Send a ``PUT`` request.

        Args:
            firs_day_of_work_week: Value sent with the request.
            number_of_work_week_days: Value sent with the request.
            start_time: Value sent with the request.
            end_tme: Value sent with the request.
            daily_calendar_increment: Value sent with the request.
            work_week_calendar_increment: Value sent with the request.
            firs_day_of_week: Value sent with the request.
            first_week_of_year_month: Value sent with the request.
            first_week_of_year_day: Value sent with the request.
            calendar_show_on: Value sent with the request.
            enable_popups_for: Value sent with the request.
            activity_duration_banner: Value sent with the request.
            display_events: Value sent with the request.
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
            self._with_raw_response.calendar_put_preference_de71004_c(
                firs_day_of_work_week=firs_day_of_work_week,
                number_of_work_week_days=number_of_work_week_days,
                start_time=start_time,
                end_tme=end_tme,
                daily_calendar_increment=daily_calendar_increment,
                work_week_calendar_increment=work_week_calendar_increment,
                firs_day_of_week=firs_day_of_week,
                first_week_of_year_month=first_week_of_year_month,
                first_week_of_year_day=first_week_of_year_day,
                calendar_show_on=calendar_show_on,
                enable_popups_for=enable_popups_for,
                activity_duration_banner=activity_duration_banner,
                display_events=display_events,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> CalendarWithRawResponse:
        return self._with_raw_response


class AsyncCalendar:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncCalendarWithRawResponse(client, server)

    async def calendar_get_preferences_ad38_d5_be(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsCalendarCalendarPreferences:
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
            await self._with_raw_response.calendar_get_preferences_ad38_d5_be(request_options=request_options)
        )

    async def calendar_get_4342_d274(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsCalendarSchedule:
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
        return unwrap(await self._with_raw_response.calendar_get_4342_d274(request_options=request_options))

    async def calendar_post_preference_4_e44150_a(
        self,
        *,
        firs_day_of_work_week: FirsDayOfWorkWeekOrStr | None = None,
        number_of_work_week_days: int | None = None,
        start_time: RFC3339DateTime | None = None,
        end_tme: RFC3339DateTime | None = None,
        daily_calendar_increment: int | None = None,
        work_week_calendar_increment: int | None = None,
        firs_day_of_week: FirsDayOfWeekOrStr | None = None,
        first_week_of_year_month: int | None = None,
        first_week_of_year_day: int | None = None,
        calendar_show_on: str | None = None,
        enable_popups_for: str | None = None,
        activity_duration_banner: int | None = None,
        display_events: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsCalendarCalendarPreferences:
        """Send a ``POST`` request.

        Args:
            firs_day_of_work_week: Value sent with the request.
            number_of_work_week_days: Value sent with the request.
            start_time: Value sent with the request.
            end_tme: Value sent with the request.
            daily_calendar_increment: Value sent with the request.
            work_week_calendar_increment: Value sent with the request.
            firs_day_of_week: Value sent with the request.
            first_week_of_year_month: Value sent with the request.
            first_week_of_year_day: Value sent with the request.
            calendar_show_on: Value sent with the request.
            enable_popups_for: Value sent with the request.
            activity_duration_banner: Value sent with the request.
            display_events: Value sent with the request.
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
            await self._with_raw_response.calendar_post_preference_4_e44150_a(
                firs_day_of_work_week=firs_day_of_work_week,
                number_of_work_week_days=number_of_work_week_days,
                start_time=start_time,
                end_tme=end_tme,
                daily_calendar_increment=daily_calendar_increment,
                work_week_calendar_increment=work_week_calendar_increment,
                firs_day_of_week=firs_day_of_week,
                first_week_of_year_month=first_week_of_year_month,
                first_week_of_year_day=first_week_of_year_day,
                calendar_show_on=calendar_show_on,
                enable_popups_for=enable_popups_for,
                activity_duration_banner=activity_duration_banner,
                display_events=display_events,
                request_options=request_options,
            ),
        )

    async def calendar_put_preference_de71004_c(
        self,
        *,
        firs_day_of_work_week: FirsDayOfWorkWeekOrStr | None = None,
        number_of_work_week_days: int | None = None,
        start_time: RFC3339DateTime | None = None,
        end_tme: RFC3339DateTime | None = None,
        daily_calendar_increment: int | None = None,
        work_week_calendar_increment: int | None = None,
        firs_day_of_week: FirsDayOfWeekOrStr | None = None,
        first_week_of_year_month: int | None = None,
        first_week_of_year_day: int | None = None,
        calendar_show_on: str | None = None,
        enable_popups_for: str | None = None,
        activity_duration_banner: int | None = None,
        display_events: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsCalendarCalendarPreferences:
        """Send a ``PUT`` request.

        Args:
            firs_day_of_work_week: Value sent with the request.
            number_of_work_week_days: Value sent with the request.
            start_time: Value sent with the request.
            end_tme: Value sent with the request.
            daily_calendar_increment: Value sent with the request.
            work_week_calendar_increment: Value sent with the request.
            firs_day_of_week: Value sent with the request.
            first_week_of_year_month: Value sent with the request.
            first_week_of_year_day: Value sent with the request.
            calendar_show_on: Value sent with the request.
            enable_popups_for: Value sent with the request.
            activity_duration_banner: Value sent with the request.
            display_events: Value sent with the request.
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
            await self._with_raw_response.calendar_put_preference_de71004_c(
                firs_day_of_work_week=firs_day_of_work_week,
                number_of_work_week_days=number_of_work_week_days,
                start_time=start_time,
                end_tme=end_tme,
                daily_calendar_increment=daily_calendar_increment,
                work_week_calendar_increment=work_week_calendar_increment,
                firs_day_of_week=firs_day_of_week,
                first_week_of_year_month=first_week_of_year_month,
                first_week_of_year_day=first_week_of_year_day,
                calendar_show_on=calendar_show_on,
                enable_popups_for=enable_popups_for,
                activity_duration_banner=activity_duration_banner,
                display_events=display_events,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncCalendarWithRawResponse:
        return self._with_raw_response


class CalendarWithRawResponse(BaseRawResponse[RawClient, Server]):
    def calendar_get_preferences_ad38_d5_be(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsCalendarCalendarPreferences, CalendarGetPreferencesAd38D5BeErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/calendar/preferences"),
            decoder=json_decoder[ActWebApiModelsCalendarCalendarPreferences],
            error_mapper=calendar_get_preferences_ad38_d5_be_error_mapper,
            request_options=request_options,
        )

    def calendar_get_4342_d274(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsCalendarSchedule, CalendarGet4342D274ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/calendar"),
            decoder=json_decoder[ActWebApiModelsCalendarSchedule],
            error_mapper=calendar_get4342_d274_error_mapper,
            request_options=request_options,
        )

    def calendar_post_preference_4_e44150_a(
        self,
        *,
        firs_day_of_work_week: FirsDayOfWorkWeekOrStr | None = None,
        number_of_work_week_days: int | None = None,
        start_time: RFC3339DateTime | None = None,
        end_tme: RFC3339DateTime | None = None,
        daily_calendar_increment: int | None = None,
        work_week_calendar_increment: int | None = None,
        firs_day_of_week: FirsDayOfWeekOrStr | None = None,
        first_week_of_year_month: int | None = None,
        first_week_of_year_day: int | None = None,
        calendar_show_on: str | None = None,
        enable_popups_for: str | None = None,
        activity_duration_banner: int | None = None,
        display_events: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsCalendarCalendarPreferences, CalendarPostPreference4E44150AErrorBody]:
        """Send a ``POST`` request.

        Args:
            firs_day_of_work_week: Value sent with the request.
            number_of_work_week_days: Value sent with the request.
            start_time: Value sent with the request.
            end_tme: Value sent with the request.
            daily_calendar_increment: Value sent with the request.
            work_week_calendar_increment: Value sent with the request.
            firs_day_of_week: Value sent with the request.
            first_week_of_year_month: Value sent with the request.
            first_week_of_year_day: Value sent with the request.
            calendar_show_on: Value sent with the request.
            enable_popups_for: Value sent with the request.
            activity_duration_banner: Value sent with the request.
            display_events: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/calendar/preferences"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[FirsDayOfWorkWeekOrStr | None]("firsDayOfWorkWeek", firs_day_of_work_week),
                param[int | None]("numberOfWorkWeekDays", number_of_work_week_days),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTme", end_tme),
                param[int | None]("dailyCalendarIncrement", daily_calendar_increment),
                param[int | None]("workWeekCalendarIncrement", work_week_calendar_increment),
                param[FirsDayOfWeekOrStr | None]("firsDayOfWeek", firs_day_of_week),
                param[int | None]("firstWeekOfYearMonth", first_week_of_year_month),
                param[int | None]("firstWeekOfYearDay", first_week_of_year_day),
                param[str | None]("calendarShowOn", calendar_show_on),
                param[str | None]("enablePopupsFor", enable_popups_for),
                param[int | None]("activityDurationBanner", activity_duration_banner),
                param[bool | None]("displayEvents", display_events),
            ),
            decoder=json_decoder[ActWebApiModelsCalendarCalendarPreferences],
            error_mapper=calendar_post_preference4_e44150_a_error_mapper,
            request_options=request_options,
        )

    def calendar_put_preference_de71004_c(
        self,
        *,
        firs_day_of_work_week: FirsDayOfWorkWeekOrStr | None = None,
        number_of_work_week_days: int | None = None,
        start_time: RFC3339DateTime | None = None,
        end_tme: RFC3339DateTime | None = None,
        daily_calendar_increment: int | None = None,
        work_week_calendar_increment: int | None = None,
        firs_day_of_week: FirsDayOfWeekOrStr | None = None,
        first_week_of_year_month: int | None = None,
        first_week_of_year_day: int | None = None,
        calendar_show_on: str | None = None,
        enable_popups_for: str | None = None,
        activity_duration_banner: int | None = None,
        display_events: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsCalendarCalendarPreferences, CalendarPutPreferenceDe71004CErrorBody]:
        """Send a ``PUT`` request.

        Args:
            firs_day_of_work_week: Value sent with the request.
            number_of_work_week_days: Value sent with the request.
            start_time: Value sent with the request.
            end_tme: Value sent with the request.
            daily_calendar_increment: Value sent with the request.
            work_week_calendar_increment: Value sent with the request.
            firs_day_of_week: Value sent with the request.
            first_week_of_year_month: Value sent with the request.
            first_week_of_year_day: Value sent with the request.
            calendar_show_on: Value sent with the request.
            enable_popups_for: Value sent with the request.
            activity_duration_banner: Value sent with the request.
            display_events: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/calendar/preferences"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[FirsDayOfWorkWeekOrStr | None]("firsDayOfWorkWeek", firs_day_of_work_week),
                param[int | None]("numberOfWorkWeekDays", number_of_work_week_days),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTme", end_tme),
                param[int | None]("dailyCalendarIncrement", daily_calendar_increment),
                param[int | None]("workWeekCalendarIncrement", work_week_calendar_increment),
                param[FirsDayOfWeekOrStr | None]("firsDayOfWeek", firs_day_of_week),
                param[int | None]("firstWeekOfYearMonth", first_week_of_year_month),
                param[int | None]("firstWeekOfYearDay", first_week_of_year_day),
                param[str | None]("calendarShowOn", calendar_show_on),
                param[str | None]("enablePopupsFor", enable_popups_for),
                param[int | None]("activityDurationBanner", activity_duration_banner),
                param[bool | None]("displayEvents", display_events),
            ),
            decoder=json_decoder[ActWebApiModelsCalendarCalendarPreferences],
            error_mapper=calendar_put_preference_de71004_c_error_mapper,
            request_options=request_options,
        )


class AsyncCalendarWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def calendar_get_preferences_ad38_d5_be(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsCalendarCalendarPreferences, CalendarGetPreferencesAd38D5BeErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/calendar/preferences"),
            decoder=async_json_decoder[ActWebApiModelsCalendarCalendarPreferences],
            error_mapper=calendar_get_preferences_ad38_d5_be_error_mapper,
            request_options=request_options,
        )

    async def calendar_get_4342_d274(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsCalendarSchedule, CalendarGet4342D274ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/calendar"),
            decoder=async_json_decoder[ActWebApiModelsCalendarSchedule],
            error_mapper=calendar_get4342_d274_error_mapper,
            request_options=request_options,
        )

    async def calendar_post_preference_4_e44150_a(
        self,
        *,
        firs_day_of_work_week: FirsDayOfWorkWeekOrStr | None = None,
        number_of_work_week_days: int | None = None,
        start_time: RFC3339DateTime | None = None,
        end_tme: RFC3339DateTime | None = None,
        daily_calendar_increment: int | None = None,
        work_week_calendar_increment: int | None = None,
        firs_day_of_week: FirsDayOfWeekOrStr | None = None,
        first_week_of_year_month: int | None = None,
        first_week_of_year_day: int | None = None,
        calendar_show_on: str | None = None,
        enable_popups_for: str | None = None,
        activity_duration_banner: int | None = None,
        display_events: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsCalendarCalendarPreferences, CalendarPostPreference4E44150AErrorBody]:
        """Send a ``POST`` request.

        Args:
            firs_day_of_work_week: Value sent with the request.
            number_of_work_week_days: Value sent with the request.
            start_time: Value sent with the request.
            end_tme: Value sent with the request.
            daily_calendar_increment: Value sent with the request.
            work_week_calendar_increment: Value sent with the request.
            firs_day_of_week: Value sent with the request.
            first_week_of_year_month: Value sent with the request.
            first_week_of_year_day: Value sent with the request.
            calendar_show_on: Value sent with the request.
            enable_popups_for: Value sent with the request.
            activity_duration_banner: Value sent with the request.
            display_events: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/calendar/preferences"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[FirsDayOfWorkWeekOrStr | None]("firsDayOfWorkWeek", firs_day_of_work_week),
                param[int | None]("numberOfWorkWeekDays", number_of_work_week_days),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTme", end_tme),
                param[int | None]("dailyCalendarIncrement", daily_calendar_increment),
                param[int | None]("workWeekCalendarIncrement", work_week_calendar_increment),
                param[FirsDayOfWeekOrStr | None]("firsDayOfWeek", firs_day_of_week),
                param[int | None]("firstWeekOfYearMonth", first_week_of_year_month),
                param[int | None]("firstWeekOfYearDay", first_week_of_year_day),
                param[str | None]("calendarShowOn", calendar_show_on),
                param[str | None]("enablePopupsFor", enable_popups_for),
                param[int | None]("activityDurationBanner", activity_duration_banner),
                param[bool | None]("displayEvents", display_events),
            ),
            decoder=async_json_decoder[ActWebApiModelsCalendarCalendarPreferences],
            error_mapper=calendar_post_preference4_e44150_a_error_mapper,
            request_options=request_options,
        )

    async def calendar_put_preference_de71004_c(
        self,
        *,
        firs_day_of_work_week: FirsDayOfWorkWeekOrStr | None = None,
        number_of_work_week_days: int | None = None,
        start_time: RFC3339DateTime | None = None,
        end_tme: RFC3339DateTime | None = None,
        daily_calendar_increment: int | None = None,
        work_week_calendar_increment: int | None = None,
        firs_day_of_week: FirsDayOfWeekOrStr | None = None,
        first_week_of_year_month: int | None = None,
        first_week_of_year_day: int | None = None,
        calendar_show_on: str | None = None,
        enable_popups_for: str | None = None,
        activity_duration_banner: int | None = None,
        display_events: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsCalendarCalendarPreferences, CalendarPutPreferenceDe71004CErrorBody]:
        """Send a ``PUT`` request.

        Args:
            firs_day_of_work_week: Value sent with the request.
            number_of_work_week_days: Value sent with the request.
            start_time: Value sent with the request.
            end_tme: Value sent with the request.
            daily_calendar_increment: Value sent with the request.
            work_week_calendar_increment: Value sent with the request.
            firs_day_of_week: Value sent with the request.
            first_week_of_year_month: Value sent with the request.
            first_week_of_year_day: Value sent with the request.
            calendar_show_on: Value sent with the request.
            enable_popups_for: Value sent with the request.
            activity_duration_banner: Value sent with the request.
            display_events: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/calendar/preferences"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[FirsDayOfWorkWeekOrStr | None]("firsDayOfWorkWeek", firs_day_of_work_week),
                param[int | None]("numberOfWorkWeekDays", number_of_work_week_days),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTme", end_tme),
                param[int | None]("dailyCalendarIncrement", daily_calendar_increment),
                param[int | None]("workWeekCalendarIncrement", work_week_calendar_increment),
                param[FirsDayOfWeekOrStr | None]("firsDayOfWeek", firs_day_of_week),
                param[int | None]("firstWeekOfYearMonth", first_week_of_year_month),
                param[int | None]("firstWeekOfYearDay", first_week_of_year_day),
                param[str | None]("calendarShowOn", calendar_show_on),
                param[str | None]("enablePopupsFor", enable_popups_for),
                param[int | None]("activityDurationBanner", activity_duration_banner),
                param[bool | None]("displayEvents", display_events),
            ),
            decoder=async_json_decoder[ActWebApiModelsCalendarCalendarPreferences],
            error_mapper=calendar_put_preference_de71004_c_error_mapper,
            request_options=request_options,
        )
