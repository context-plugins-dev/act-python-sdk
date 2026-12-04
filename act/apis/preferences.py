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
from ..errors.preferences_delete_preferences_dac20_ccd_error import (
    PreferencesDeletePreferencesDac20CcdErrorBody,
    preferences_delete_preferences_dac20_ccd_error_mapper,
)
from ..errors.preferences_get_color_palette_cd5_a7_dac_error import (
    PreferencesGetColorPaletteCd5A7DacErrorBody,
    preferences_get_color_palette_cd5_a7_dac_error_mapper,
)
from ..errors.preferences_get_contact_salutation_preferences2_c8_e9_c92_error import (
    PreferencesGetContactSalutationPreferences2C8E9C92ErrorBody,
    preferences_get_contact_salutation_preferences2_c8_e9_c92_error_mapper,
)
from ..errors.preferences_get_contacts_duplicates_settings35_c0_db85_error import (
    PreferencesGetContactsDuplicatesSettings35C0Db85ErrorBody,
    preferences_get_contacts_duplicates_settings35_c0_db85_error_mapper,
)
from ..errors.preferences_get_duplicate_fields_d08_c6_e56_error import (
    PreferencesGetDuplicateFieldsD08C6E56ErrorBody,
    preferences_get_duplicate_fields_d08_c6_e56_error_mapper,
)
from ..errors.preferences_get_preferences1_be4_a240_error import (
    PreferencesGetPreferences1Be4A240ErrorBody,
    preferences_get_preferences1_be4_a240_error_mapper,
)
from ..errors.preferences_get_tasks_preferences0_d5_d4992_error import (
    PreferencesGetTasksPreferences0D5D4992ErrorBody,
    preferences_get_tasks_preferences0_d5_d4992_error_mapper,
)
from ..errors.preferences_post_preferences_ac8_ae5_e2_error import (
    PreferencesPostPreferencesAc8Ae5E2ErrorBody,
    preferences_post_preferences_ac8_ae5_e2_error_mapper,
)
from ..errors.preferences_put_contact_salutation_preferences610_e1_a3_f_error import (
    PreferencesPutContactSalutationPreferences610E1A3FErrorBody,
    preferences_put_contact_salutation_preferences610_e1_a3_f_error_mapper,
)
from ..errors.preferences_put_contacts_duplicates_settings331_ae30_f_error import (
    PreferencesPutContactsDuplicatesSettings331Ae30FErrorBody,
    preferences_put_contacts_duplicates_settings331_ae30_f_error_mapper,
)
from ..errors.preferences_put_preferences6_dbb04_e0_error import (
    PreferencesPutPreferences6Dbb04E0ErrorBody,
    preferences_put_preferences6_dbb04_e0_error_mapper,
)
from ..errors.preferences_put_tasks_preferences33_bb4_f54_error import (
    PreferencesPutTasksPreferences33Bb4F54ErrorBody,
    preferences_put_tasks_preferences33_bb4_f54_error_mapper,
)
from ..models.act_web_api_models_preferences_calendar_color_palette import (
    ActWebApiModelsPreferencesCalendarColorPalette,
)
from ..models.act_web_api_models_preferences_duplicates_field import ActWebApiModelsPreferencesDuplicatesField
from ..models.act_web_api_models_preferences_duplicates_preferences import (
    ActWebApiModelsPreferencesDuplicatesPreferences,
)
from ..models.act_web_api_models_preferences_name_affix_setting import (
    ActWebApiModelsPreferencesNameAffixSetting,
    ActWebApiModelsPreferencesNameAffixSettingDict,
)
from ..models.act_web_api_models_preferences_salutation_name_preferences import (
    ActWebApiModelsPreferencesSalutationNamePreferences,
)
from ..models.act_web_api_models_preferences_salutation_setting import (
    ActWebApiModelsPreferencesSalutationSetting,
    ActWebApiModelsPreferencesSalutationSettingDict,
)
from ..models.act_web_api_models_preferences_task_preferences import ActWebApiModelsPreferencesTaskPreferences
from ..models.act_web_api_models_users_preference import ActWebApiModelsUsersPreference
from ..models.enums.clearing_tasks import ClearingTasksOrStr
from ..models.enums.record_type_act_web_api_preferences_api import RecordTypeActWebApiPreferencesApiOrStr
from ..server.server import Server


class Preferences:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = PreferencesWithRawResponse(client, server)

    def preferences_delete_preferences_dac20_ccd(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given user preference.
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
            self._with_raw_response.preferences_delete_preferences_dac20_ccd(id_, request_options=request_options)
        )

    def preferences_get_color_palette_cd5_a7_dac(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsPreferencesCalendarColorPalette]:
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
        return unwrap(self._with_raw_response.preferences_get_color_palette_cd5_a7_dac(request_options=request_options))

    def preferences_get_contact_salutation_preferences_2_c8_e9_c92(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsPreferencesSalutationNamePreferences:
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
            self._with_raw_response.preferences_get_contact_salutation_preferences_2_c8_e9_c92(
                request_options=request_options
            ),
        )

    def preferences_get_contacts_duplicates_settings_35_c0_db85(
        self,
        record_type: RecordTypeActWebApiPreferencesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsPreferencesDuplicatesPreferences:
        """Send a ``GET`` request.

        Args:
            record_type: Record type identifier (Contact|Company|Group).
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
            self._with_raw_response.preferences_get_contacts_duplicates_settings_35_c0_db85(
                record_type, request_options=request_options
            ),
        )

    def preferences_get_duplicate_fields_d08_c6_e56(
        self,
        record_type: RecordTypeActWebApiPreferencesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsPreferencesDuplicatesField]:
        """Send a ``GET`` request.

        Args:
            record_type: Record type identifier (Contact|Company|Group).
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
            self._with_raw_response.preferences_get_duplicate_fields_d08_c6_e56(
                record_type, request_options=request_options
            ),
        )

    def preferences_get_preferences_1_be4_a240(
        self, *, search: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUsersPreference:
        """Send a ``GET`` request.

        Args:
            search: A comma delimited base64 string of preference keys.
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
            self._with_raw_response.preferences_get_preferences_1_be4_a240(
                search=search, request_options=request_options
            ),
        )

    def preferences_get_tasks_preferences_0_d5_d4992(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsPreferencesTaskPreferences:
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
            self._with_raw_response.preferences_get_tasks_preferences_0_d5_d4992(request_options=request_options)
        )

    def preferences_post_preferences_ac8_ae5_e2(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        value: dict[str, Any] | None = None,
        is_admin: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsUsersPreference:
        """Send a ``POST`` request.

        Args:
            id_: A base64 representation of the unique identifier (name).
            name: A unique identifier (key) for this preference.
            value: The preference setting.
            is_admin: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.preferences_post_preferences_ac8_ae5_e2(
                id_=id_, name=name, value=value, is_admin=is_admin, request_options=request_options
            ),
        )

    def preferences_put_contact_salutation_preferences_610_e1_a3_f(
        self,
        *,
        name_affix_settings: (
            list[ActWebApiModelsPreferencesNameAffixSetting | ActWebApiModelsPreferencesNameAffixSettingDict] | None
        ) = None,
        salutation_settings: (
            list[ActWebApiModelsPreferencesSalutationSetting | ActWebApiModelsPreferencesSalutationSettingDict] | None
        ) = None,
        auto_show_dialog: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsPreferencesSalutationNamePreferences:
        """Send a ``PUT`` request.

        Args:
            name_affix_settings: List of affix types and values.
            salutation_settings: List of salutation types.
            auto_show_dialog: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server or item not found.
                BadRequest is sent when no other error is applicable, or if the exact error is unknown or does not have
                its own error code. Unauthorized indicates that the requested resource requires authentication. The
                WWW-Authenticate header contains the details of how to perform the authentication. Unexpected error.
                ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.preferences_put_contact_salutation_preferences_610_e1_a3_f(
                name_affix_settings=name_affix_settings,
                salutation_settings=salutation_settings,
                auto_show_dialog=auto_show_dialog,
                request_options=request_options,
            ),
        )

    def preferences_put_contacts_duplicates_settings_331_ae30_f(
        self,
        record_type: RecordTypeActWebApiPreferencesApiOrStr,
        *,
        fields: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsPreferencesDuplicatesPreferences:
        """Send a ``PUT`` request.

        Args:
            record_type: Record type identifier (Contact|Company|Group).
            fields: List of selected indexes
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
            self._with_raw_response.preferences_put_contacts_duplicates_settings_331_ae30_f(
                record_type, fields=fields, request_options=request_options
            ),
        )

    def preferences_put_preferences_6_dbb04_e0(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        value: dict[str, Any] | None = None,
        is_admin: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsUsersPreference:
        """Send a ``PUT`` request.

        Args:
            id_template: Value sent with the request.
            id_: A base64 representation of the unique identifier (name).
            name: A unique identifier (key) for this preference.
            value: The preference setting.
            is_admin: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.preferences_put_preferences_6_dbb04_e0(
                id_template, id_=id_, name=name, value=value, is_admin=is_admin, request_options=request_options
            ),
        )

    def preferences_put_tasks_preferences_33_bb4_f54(
        self,
        *,
        clearing_tasks: ClearingTasksOrStr | None = None,
        task_conflict_checking: bool | None = None,
        make_new_task_public: bool | None = None,
        scheduling_separate_tasks: bool | None = None,
        schedule_task_for_new_contact: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsPreferencesTaskPreferences:
        """Send a ``PUT`` request.

        Args:
            clearing_tasks: When clearing tasks.
            task_conflict_checking: Activity conflict checking.
            make_new_task_public: Make new activity public.
            scheduling_separate_tasks: Schedule separate activities.
            schedule_task_for_new_contact: Prompt to schedule an task for new contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.preferences_put_tasks_preferences_33_bb4_f54(
                clearing_tasks=clearing_tasks,
                task_conflict_checking=task_conflict_checking,
                make_new_task_public=make_new_task_public,
                scheduling_separate_tasks=scheduling_separate_tasks,
                schedule_task_for_new_contact=schedule_task_for_new_contact,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> PreferencesWithRawResponse:
        return self._with_raw_response


class AsyncPreferences:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncPreferencesWithRawResponse(client, server)

    async def preferences_delete_preferences_dac20_ccd(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given user preference.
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
            await self._with_raw_response.preferences_delete_preferences_dac20_ccd(id_, request_options=request_options)
        )

    async def preferences_get_color_palette_cd5_a7_dac(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsPreferencesCalendarColorPalette]:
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
            await self._with_raw_response.preferences_get_color_palette_cd5_a7_dac(request_options=request_options)
        )

    async def preferences_get_contact_salutation_preferences_2_c8_e9_c92(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsPreferencesSalutationNamePreferences:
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
            await self._with_raw_response.preferences_get_contact_salutation_preferences_2_c8_e9_c92(
                request_options=request_options
            ),
        )

    async def preferences_get_contacts_duplicates_settings_35_c0_db85(
        self,
        record_type: RecordTypeActWebApiPreferencesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsPreferencesDuplicatesPreferences:
        """Send a ``GET`` request.

        Args:
            record_type: Record type identifier (Contact|Company|Group).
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
            await self._with_raw_response.preferences_get_contacts_duplicates_settings_35_c0_db85(
                record_type, request_options=request_options
            ),
        )

    async def preferences_get_duplicate_fields_d08_c6_e56(
        self,
        record_type: RecordTypeActWebApiPreferencesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsPreferencesDuplicatesField]:
        """Send a ``GET`` request.

        Args:
            record_type: Record type identifier (Contact|Company|Group).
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
            await self._with_raw_response.preferences_get_duplicate_fields_d08_c6_e56(
                record_type, request_options=request_options
            ),
        )

    async def preferences_get_preferences_1_be4_a240(
        self, *, search: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUsersPreference:
        """Send a ``GET`` request.

        Args:
            search: A comma delimited base64 string of preference keys.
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
            await self._with_raw_response.preferences_get_preferences_1_be4_a240(
                search=search, request_options=request_options
            ),
        )

    async def preferences_get_tasks_preferences_0_d5_d4992(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsPreferencesTaskPreferences:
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
            await self._with_raw_response.preferences_get_tasks_preferences_0_d5_d4992(request_options=request_options)
        )

    async def preferences_post_preferences_ac8_ae5_e2(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        value: dict[str, Any] | None = None,
        is_admin: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsUsersPreference:
        """Send a ``POST`` request.

        Args:
            id_: A base64 representation of the unique identifier (name).
            name: A unique identifier (key) for this preference.
            value: The preference setting.
            is_admin: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.preferences_post_preferences_ac8_ae5_e2(
                id_=id_, name=name, value=value, is_admin=is_admin, request_options=request_options
            ),
        )

    async def preferences_put_contact_salutation_preferences_610_e1_a3_f(
        self,
        *,
        name_affix_settings: (
            list[ActWebApiModelsPreferencesNameAffixSetting | ActWebApiModelsPreferencesNameAffixSettingDict] | None
        ) = None,
        salutation_settings: (
            list[ActWebApiModelsPreferencesSalutationSetting | ActWebApiModelsPreferencesSalutationSettingDict] | None
        ) = None,
        auto_show_dialog: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsPreferencesSalutationNamePreferences:
        """Send a ``PUT`` request.

        Args:
            name_affix_settings: List of affix types and values.
            salutation_settings: List of salutation types.
            auto_show_dialog: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server or item not found.
                BadRequest is sent when no other error is applicable, or if the exact error is unknown or does not have
                its own error code. Unauthorized indicates that the requested resource requires authentication. The
                WWW-Authenticate header contains the details of how to perform the authentication. Unexpected error.
                ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.preferences_put_contact_salutation_preferences_610_e1_a3_f(
                name_affix_settings=name_affix_settings,
                salutation_settings=salutation_settings,
                auto_show_dialog=auto_show_dialog,
                request_options=request_options,
            ),
        )

    async def preferences_put_contacts_duplicates_settings_331_ae30_f(
        self,
        record_type: RecordTypeActWebApiPreferencesApiOrStr,
        *,
        fields: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsPreferencesDuplicatesPreferences:
        """Send a ``PUT`` request.

        Args:
            record_type: Record type identifier (Contact|Company|Group).
            fields: List of selected indexes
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
            await self._with_raw_response.preferences_put_contacts_duplicates_settings_331_ae30_f(
                record_type, fields=fields, request_options=request_options
            ),
        )

    async def preferences_put_preferences_6_dbb04_e0(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        value: dict[str, Any] | None = None,
        is_admin: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsUsersPreference:
        """Send a ``PUT`` request.

        Args:
            id_template: Value sent with the request.
            id_: A base64 representation of the unique identifier (name).
            name: A unique identifier (key) for this preference.
            value: The preference setting.
            is_admin: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.preferences_put_preferences_6_dbb04_e0(
                id_template, id_=id_, name=name, value=value, is_admin=is_admin, request_options=request_options
            ),
        )

    async def preferences_put_tasks_preferences_33_bb4_f54(
        self,
        *,
        clearing_tasks: ClearingTasksOrStr | None = None,
        task_conflict_checking: bool | None = None,
        make_new_task_public: bool | None = None,
        scheduling_separate_tasks: bool | None = None,
        schedule_task_for_new_contact: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsPreferencesTaskPreferences:
        """Send a ``PUT`` request.

        Args:
            clearing_tasks: When clearing tasks.
            task_conflict_checking: Activity conflict checking.
            make_new_task_public: Make new activity public.
            scheduling_separate_tasks: Schedule separate activities.
            schedule_task_for_new_contact: Prompt to schedule an task for new contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.preferences_put_tasks_preferences_33_bb4_f54(
                clearing_tasks=clearing_tasks,
                task_conflict_checking=task_conflict_checking,
                make_new_task_public=make_new_task_public,
                scheduling_separate_tasks=scheduling_separate_tasks,
                schedule_task_for_new_contact=schedule_task_for_new_contact,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncPreferencesWithRawResponse:
        return self._with_raw_response


class PreferencesWithRawResponse(BaseRawResponse[RawClient, Server]):
    def preferences_delete_preferences_dac20_ccd(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], PreferencesDeletePreferencesDac20CcdErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given user preference.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/preferences/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=preferences_delete_preferences_dac20_ccd_error_mapper,
            request_options=request_options,
        )

    def preferences_get_color_palette_cd5_a7_dac(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsPreferencesCalendarColorPalette], PreferencesGetColorPaletteCd5A7DacErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/preferences/tasks/color-palette"),
            decoder=json_decoder[list[ActWebApiModelsPreferencesCalendarColorPalette]],
            error_mapper=preferences_get_color_palette_cd5_a7_dac_error_mapper,
            request_options=request_options,
        )

    def preferences_get_contact_salutation_preferences_2_c8_e9_c92(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsPreferencesSalutationNamePreferences, PreferencesGetContactSalutationPreferences2C8E9C92ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/preferences/contact/salutation-and-names"),
            decoder=json_decoder[ActWebApiModelsPreferencesSalutationNamePreferences],
            error_mapper=preferences_get_contact_salutation_preferences2_c8_e9_c92_error_mapper,
            request_options=request_options,
        )

    def preferences_get_contacts_duplicates_settings_35_c0_db85(
        self,
        record_type: RecordTypeActWebApiPreferencesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsPreferencesDuplicatesPreferences, PreferencesGetContactsDuplicatesSettings35C0Db85ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            record_type: Record type identifier (Contact|Company|Group).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/preferences/duplicates-checking/{recordType}"),
            path_params=[param[RecordTypeActWebApiPreferencesApiOrStr]("recordType", record_type)],
            decoder=json_decoder[ActWebApiModelsPreferencesDuplicatesPreferences],
            error_mapper=preferences_get_contacts_duplicates_settings35_c0_db85_error_mapper,
            request_options=request_options,
        )

    def preferences_get_duplicate_fields_d08_c6_e56(
        self,
        record_type: RecordTypeActWebApiPreferencesApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsPreferencesDuplicatesField], PreferencesGetDuplicateFieldsD08C6E56ErrorBody]:
        """Send a ``GET`` request.

        Args:
            record_type: Record type identifier (Contact|Company|Group).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/preferences/duplicates-checking/{recordType}/fields"),
            path_params=[param[RecordTypeActWebApiPreferencesApiOrStr]("recordType", record_type)],
            decoder=json_decoder[list[ActWebApiModelsPreferencesDuplicatesField]],
            error_mapper=preferences_get_duplicate_fields_d08_c6_e56_error_mapper,
            request_options=request_options,
        )

    def preferences_get_preferences_1_be4_a240(
        self, *, search: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsUsersPreference, PreferencesGetPreferences1Be4A240ErrorBody]:
        """Send a ``GET`` request.

        Args:
            search: A comma delimited base64 string of preference keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/preferences"),
            query_params=[param[list[str] | None]("search", search)],
            decoder=json_decoder[ActWebApiModelsUsersPreference],
            error_mapper=preferences_get_preferences1_be4_a240_error_mapper,
            request_options=request_options,
        )

    def preferences_get_tasks_preferences_0_d5_d4992(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsPreferencesTaskPreferences, PreferencesGetTasksPreferences0D5D4992ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/preferences/tasks"),
            decoder=json_decoder[ActWebApiModelsPreferencesTaskPreferences],
            error_mapper=preferences_get_tasks_preferences0_d5_d4992_error_mapper,
            request_options=request_options,
        )

    def preferences_post_preferences_ac8_ae5_e2(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        value: dict[str, Any] | None = None,
        is_admin: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsUsersPreference, PreferencesPostPreferencesAc8Ae5E2ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: A base64 representation of the unique identifier (name).
            name: A unique identifier (key) for this preference.
            value: The preference setting.
            is_admin: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/preferences"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[dict[str, Any] | None]("value", value),
                param[bool | None]("isAdmin", is_admin),
            ),
            decoder=json_decoder[ActWebApiModelsUsersPreference],
            error_mapper=preferences_post_preferences_ac8_ae5_e2_error_mapper,
            request_options=request_options,
        )

    def preferences_put_contact_salutation_preferences_610_e1_a3_f(
        self,
        *,
        name_affix_settings: (
            list[ActWebApiModelsPreferencesNameAffixSetting | ActWebApiModelsPreferencesNameAffixSettingDict] | None
        ) = None,
        salutation_settings: (
            list[ActWebApiModelsPreferencesSalutationSetting | ActWebApiModelsPreferencesSalutationSettingDict] | None
        ) = None,
        auto_show_dialog: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsPreferencesSalutationNamePreferences, PreferencesPutContactSalutationPreferences610E1A3FErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            name_affix_settings: List of affix types and values.
            salutation_settings: List of salutation types.
            auto_show_dialog: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/preferences/contact/salutation-and-names"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        list[
                            ActWebApiModelsPreferencesNameAffixSetting | ActWebApiModelsPreferencesNameAffixSettingDict
                        ]
                        | None
                    )
                ]("nameAffixSettings", name_affix_settings),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsPreferencesSalutationSetting
                                | ActWebApiModelsPreferencesSalutationSettingDict
                            )
                        ]
                        | None
                    )
                ]("salutationSettings", salutation_settings),
                param[bool | None]("autoShowDialog", auto_show_dialog),
            ),
            decoder=json_decoder[ActWebApiModelsPreferencesSalutationNamePreferences],
            error_mapper=preferences_put_contact_salutation_preferences610_e1_a3_f_error_mapper,
            request_options=request_options,
        )

    def preferences_put_contacts_duplicates_settings_331_ae30_f(
        self,
        record_type: RecordTypeActWebApiPreferencesApiOrStr,
        *,
        fields: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsPreferencesDuplicatesPreferences, PreferencesPutContactsDuplicatesSettings331Ae30FErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            record_type: Record type identifier (Contact|Company|Group).
            fields: List of selected indexes
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/preferences/duplicates-checking/{recordType}"),
            path_params=[param[RecordTypeActWebApiPreferencesApiOrStr]("recordType", record_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("fields", fields)),
            decoder=json_decoder[ActWebApiModelsPreferencesDuplicatesPreferences],
            error_mapper=preferences_put_contacts_duplicates_settings331_ae30_f_error_mapper,
            request_options=request_options,
        )

    def preferences_put_preferences_6_dbb04_e0(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        value: dict[str, Any] | None = None,
        is_admin: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsUsersPreference, PreferencesPutPreferences6Dbb04E0ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: Value sent with the request.
            id_: A base64 representation of the unique identifier (name).
            name: A unique identifier (key) for this preference.
            value: The preference setting.
            is_admin: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/preferences/{id}"),
            path_params=[param[str]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[dict[str, Any] | None]("value", value),
                param[bool | None]("isAdmin", is_admin),
            ),
            decoder=json_decoder[ActWebApiModelsUsersPreference],
            error_mapper=preferences_put_preferences6_dbb04_e0_error_mapper,
            request_options=request_options,
        )

    def preferences_put_tasks_preferences_33_bb4_f54(
        self,
        *,
        clearing_tasks: ClearingTasksOrStr | None = None,
        task_conflict_checking: bool | None = None,
        make_new_task_public: bool | None = None,
        scheduling_separate_tasks: bool | None = None,
        schedule_task_for_new_contact: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsPreferencesTaskPreferences, PreferencesPutTasksPreferences33Bb4F54ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            clearing_tasks: When clearing tasks.
            task_conflict_checking: Activity conflict checking.
            make_new_task_public: Make new activity public.
            scheduling_separate_tasks: Schedule separate activities.
            schedule_task_for_new_contact: Prompt to schedule an task for new contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/preferences/tasks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ClearingTasksOrStr | None]("clearingTasks", clearing_tasks),
                param[bool | None]("taskConflictChecking", task_conflict_checking),
                param[bool | None]("makeNewTaskPublic", make_new_task_public),
                param[bool | None]("schedulingSeparateTasks", scheduling_separate_tasks),
                param[bool | None]("scheduleTaskForNewContact", schedule_task_for_new_contact),
            ),
            decoder=json_decoder[ActWebApiModelsPreferencesTaskPreferences],
            error_mapper=preferences_put_tasks_preferences33_bb4_f54_error_mapper,
            request_options=request_options,
        )


class AsyncPreferencesWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def preferences_delete_preferences_dac20_ccd(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], PreferencesDeletePreferencesDac20CcdErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given user preference.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/preferences/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=preferences_delete_preferences_dac20_ccd_error_mapper,
            request_options=request_options,
        )

    async def preferences_get_color_palette_cd5_a7_dac(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsPreferencesCalendarColorPalette], PreferencesGetColorPaletteCd5A7DacErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/preferences/tasks/color-palette"),
            decoder=async_json_decoder[list[ActWebApiModelsPreferencesCalendarColorPalette]],
            error_mapper=preferences_get_color_palette_cd5_a7_dac_error_mapper,
            request_options=request_options,
        )

    async def preferences_get_contact_salutation_preferences_2_c8_e9_c92(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsPreferencesSalutationNamePreferences, PreferencesGetContactSalutationPreferences2C8E9C92ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/preferences/contact/salutation-and-names"),
            decoder=async_json_decoder[ActWebApiModelsPreferencesSalutationNamePreferences],
            error_mapper=preferences_get_contact_salutation_preferences2_c8_e9_c92_error_mapper,
            request_options=request_options,
        )

    async def preferences_get_contacts_duplicates_settings_35_c0_db85(
        self,
        record_type: RecordTypeActWebApiPreferencesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsPreferencesDuplicatesPreferences, PreferencesGetContactsDuplicatesSettings35C0Db85ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            record_type: Record type identifier (Contact|Company|Group).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/preferences/duplicates-checking/{recordType}"),
            path_params=[param[RecordTypeActWebApiPreferencesApiOrStr]("recordType", record_type)],
            decoder=async_json_decoder[ActWebApiModelsPreferencesDuplicatesPreferences],
            error_mapper=preferences_get_contacts_duplicates_settings35_c0_db85_error_mapper,
            request_options=request_options,
        )

    async def preferences_get_duplicate_fields_d08_c6_e56(
        self,
        record_type: RecordTypeActWebApiPreferencesApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsPreferencesDuplicatesField], PreferencesGetDuplicateFieldsD08C6E56ErrorBody]:
        """Send a ``GET`` request.

        Args:
            record_type: Record type identifier (Contact|Company|Group).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/preferences/duplicates-checking/{recordType}/fields"),
            path_params=[param[RecordTypeActWebApiPreferencesApiOrStr]("recordType", record_type)],
            decoder=async_json_decoder[list[ActWebApiModelsPreferencesDuplicatesField]],
            error_mapper=preferences_get_duplicate_fields_d08_c6_e56_error_mapper,
            request_options=request_options,
        )

    async def preferences_get_preferences_1_be4_a240(
        self, *, search: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsUsersPreference, PreferencesGetPreferences1Be4A240ErrorBody]:
        """Send a ``GET`` request.

        Args:
            search: A comma delimited base64 string of preference keys.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/preferences"),
            query_params=[param[list[str] | None]("search", search)],
            decoder=async_json_decoder[ActWebApiModelsUsersPreference],
            error_mapper=preferences_get_preferences1_be4_a240_error_mapper,
            request_options=request_options,
        )

    async def preferences_get_tasks_preferences_0_d5_d4992(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsPreferencesTaskPreferences, PreferencesGetTasksPreferences0D5D4992ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/preferences/tasks"),
            decoder=async_json_decoder[ActWebApiModelsPreferencesTaskPreferences],
            error_mapper=preferences_get_tasks_preferences0_d5_d4992_error_mapper,
            request_options=request_options,
        )

    async def preferences_post_preferences_ac8_ae5_e2(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        value: dict[str, Any] | None = None,
        is_admin: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsUsersPreference, PreferencesPostPreferencesAc8Ae5E2ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: A base64 representation of the unique identifier (name).
            name: A unique identifier (key) for this preference.
            value: The preference setting.
            is_admin: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/preferences"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[dict[str, Any] | None]("value", value),
                param[bool | None]("isAdmin", is_admin),
            ),
            decoder=async_json_decoder[ActWebApiModelsUsersPreference],
            error_mapper=preferences_post_preferences_ac8_ae5_e2_error_mapper,
            request_options=request_options,
        )

    async def preferences_put_contact_salutation_preferences_610_e1_a3_f(
        self,
        *,
        name_affix_settings: (
            list[ActWebApiModelsPreferencesNameAffixSetting | ActWebApiModelsPreferencesNameAffixSettingDict] | None
        ) = None,
        salutation_settings: (
            list[ActWebApiModelsPreferencesSalutationSetting | ActWebApiModelsPreferencesSalutationSettingDict] | None
        ) = None,
        auto_show_dialog: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsPreferencesSalutationNamePreferences, PreferencesPutContactSalutationPreferences610E1A3FErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            name_affix_settings: List of affix types and values.
            salutation_settings: List of salutation types.
            auto_show_dialog: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/preferences/contact/salutation-and-names"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[
                    (
                        list[
                            ActWebApiModelsPreferencesNameAffixSetting | ActWebApiModelsPreferencesNameAffixSettingDict
                        ]
                        | None
                    )
                ]("nameAffixSettings", name_affix_settings),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsPreferencesSalutationSetting
                                | ActWebApiModelsPreferencesSalutationSettingDict
                            )
                        ]
                        | None
                    )
                ]("salutationSettings", salutation_settings),
                param[bool | None]("autoShowDialog", auto_show_dialog),
            ),
            decoder=async_json_decoder[ActWebApiModelsPreferencesSalutationNamePreferences],
            error_mapper=preferences_put_contact_salutation_preferences610_e1_a3_f_error_mapper,
            request_options=request_options,
        )

    async def preferences_put_contacts_duplicates_settings_331_ae30_f(
        self,
        record_type: RecordTypeActWebApiPreferencesApiOrStr,
        *,
        fields: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsPreferencesDuplicatesPreferences, PreferencesPutContactsDuplicatesSettings331Ae30FErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            record_type: Record type identifier (Contact|Company|Group).
            fields: List of selected indexes
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/preferences/duplicates-checking/{recordType}"),
            path_params=[param[RecordTypeActWebApiPreferencesApiOrStr]("recordType", record_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("fields", fields)),
            decoder=async_json_decoder[ActWebApiModelsPreferencesDuplicatesPreferences],
            error_mapper=preferences_put_contacts_duplicates_settings331_ae30_f_error_mapper,
            request_options=request_options,
        )

    async def preferences_put_preferences_6_dbb04_e0(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        value: dict[str, Any] | None = None,
        is_admin: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsUsersPreference, PreferencesPutPreferences6Dbb04E0ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: Value sent with the request.
            id_: A base64 representation of the unique identifier (name).
            name: A unique identifier (key) for this preference.
            value: The preference setting.
            is_admin: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/preferences/{id}"),
            path_params=[param[str]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[dict[str, Any] | None]("value", value),
                param[bool | None]("isAdmin", is_admin),
            ),
            decoder=async_json_decoder[ActWebApiModelsUsersPreference],
            error_mapper=preferences_put_preferences6_dbb04_e0_error_mapper,
            request_options=request_options,
        )

    async def preferences_put_tasks_preferences_33_bb4_f54(
        self,
        *,
        clearing_tasks: ClearingTasksOrStr | None = None,
        task_conflict_checking: bool | None = None,
        make_new_task_public: bool | None = None,
        scheduling_separate_tasks: bool | None = None,
        schedule_task_for_new_contact: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsPreferencesTaskPreferences, PreferencesPutTasksPreferences33Bb4F54ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            clearing_tasks: When clearing tasks.
            task_conflict_checking: Activity conflict checking.
            make_new_task_public: Make new activity public.
            scheduling_separate_tasks: Schedule separate activities.
            schedule_task_for_new_contact: Prompt to schedule an task for new contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/preferences/tasks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ClearingTasksOrStr | None]("clearingTasks", clearing_tasks),
                param[bool | None]("taskConflictChecking", task_conflict_checking),
                param[bool | None]("makeNewTaskPublic", make_new_task_public),
                param[bool | None]("schedulingSeparateTasks", scheduling_separate_tasks),
                param[bool | None]("scheduleTaskForNewContact", schedule_task_for_new_contact),
            ),
            decoder=async_json_decoder[ActWebApiModelsPreferencesTaskPreferences],
            error_mapper=preferences_put_tasks_preferences33_bb4_f54_error_mapper,
            request_options=request_options,
        )
