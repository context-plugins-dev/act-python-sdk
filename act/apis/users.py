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
from ..errors.users_delete3_c7_f08_ed_error import UsersDelete3C7F08EdErrorBody, users_delete3_c7_f08_ed_error_mapper
from ..errors.users_delete_analytic_configuration_view_definitions_bde9_ad07_error import (
    UsersDeleteAnalyticConfigurationViewDefinitionsBde9Ad07ErrorBody,
    users_delete_analytic_configuration_view_definitions_bde9_ad07_error_mapper,
)
from ..errors.users_delete_and_contact6643_f4_aa_error import (
    UsersDeleteAndContact6643F4AaErrorBody,
    users_delete_and_contact6643_f4_aa_error_mapper,
)
from ..errors.users_get8564_c547_error import UsersGet8564C547ErrorBody, users_get8564_c547_error_mapper
from ..errors.users_get_accessors17298_fe5_error import (
    UsersGetAccessors17298Fe5ErrorBody,
    users_get_accessors17298_fe5_error_mapper,
)
from ..errors.users_get_analytic_configuration_view_definitions3800_da22_error import (
    UsersGetAnalyticConfigurationViewDefinitions3800Da22ErrorBody,
    users_get_analytic_configuration_view_definitions3800_da22_error_mapper,
)
from ..errors.users_get_available_permissions784083_af_error import (
    UsersGetAvailablePermissions784083AfErrorBody,
    users_get_available_permissions784083_af_error_mapper,
)
from ..errors.users_get_bf8_bffda_error import UsersGetBf8BffdaErrorBody, users_get_bf8_bffda_error_mapper
from ..errors.users_get_opportunity_pipeline_view_settings_c69_f11_a7_error import (
    UsersGetOpportunityPipelineViewSettingsC69F11A7ErrorBody,
    users_get_opportunity_pipeline_view_settings_c69_f11_a7_error_mapper,
)
from ..errors.users_get_permissions_b71_a17_b9_error import (
    UsersGetPermissionsB71A17B9ErrorBody,
    users_get_permissions_b71_a17_b9_error_mapper,
)
from ..errors.users_get_permissions_bb6_d4_d6_b_error import (
    UsersGetPermissionsBb6D4D6BErrorBody,
    users_get_permissions_bb6_d4_d6_b_error_mapper,
)
from ..errors.users_get_permissions_dd385_b36_error import (
    UsersGetPermissionsDd385B36ErrorBody,
    users_get_permissions_dd385_b36_error_mapper,
)
from ..errors.users_get_permissions_fae9_ef9_c_error import (
    UsersGetPermissionsFae9Ef9CErrorBody,
    users_get_permissions_fae9_ef9_c_error_mapper,
)
from ..errors.users_post0_f04839_d_error import UsersPost0F04839DErrorBody, users_post0_f04839_d_error_mapper
from ..errors.users_post3_cf6457_e_error import UsersPost3Cf6457EErrorBody, users_post3_cf6457_e_error_mapper
from ..errors.users_put_analytic_configuration_view_definitions676_a59_fa_error import (
    UsersPutAnalyticConfigurationViewDefinitions676A59FaErrorBody,
    users_put_analytic_configuration_view_definitions676_a59_fa_error_mapper,
)
from ..errors.users_put_opportunity_pipeline_view_settings_cb26_e079_error import (
    UsersPutOpportunityPipelineViewSettingsCb26E079ErrorBody,
    users_put_opportunity_pipeline_view_settings_cb26_e079_error_mapper,
)
from ..models.act_web_api_models_configuration_configuration_definition import (
    ActWebApiModelsConfigurationConfigurationDefinition,
)
from ..models.act_web_api_models_users_accessor import ActWebApiModelsUsersAccessor
from ..models.act_web_api_models_users_feature import ActWebApiModelsUsersFeature
from ..models.act_web_api_models_users_opportunity_pipeline_view_settings import (
    ActWebApiModelsUsersOpportunityPipelineViewSettings,
)
from ..models.act_web_api_models_users_permission import (
    ActWebApiModelsUsersPermission,
    ActWebApiModelsUsersPermissionDict,
)
from ..models.act_web_api_models_users_user_info import ActWebApiModelsUsersUserInfo
from ..models.enums.status_act_web_api_users_api import StatusActWebApiUsersApiOrStr
from ..server.server import Server


class Users:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = UsersWithRawResponse(client, server)

    def users_delete_analytic_configuration_view_definitions_bde9_ad07(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for the current logged in user.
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
            self._with_raw_response.users_delete_analytic_configuration_view_definitions_bde9_ad07(
                id_, request_options=request_options
            ),
        )

    def users_delete_and_contact_6643_f4_aa(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given user.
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
        return unwrap(self._with_raw_response.users_delete_and_contact_6643_f4_aa(id_, request_options=request_options))

    def users_delete_3_c7_f08_ed(
        self,
        id_: str,
        *,
        reassign_to: str | None = None,
        remove_contact: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given user.
            reassign_to: The unique identifier (id) for the user to reassign records to. If null, all records for this
                user will be deleted.
            remove_contact: If true, the contact for this user will also be removed.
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
            self._with_raw_response.users_delete_3_c7_f08_ed(
                id_, reassign_to=reassign_to, remove_contact=remove_contact, request_options=request_options
            ),
        )

    def users_get_accessors_17298_fe5(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsUsersAccessor]:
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
        return unwrap(self._with_raw_response.users_get_accessors_17298_fe5(request_options=request_options))

    def users_get_analytic_configuration_view_definitions_3800_da22(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsConfigurationConfigurationDefinition:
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
            self._with_raw_response.users_get_analytic_configuration_view_definitions_3800_da22(
                request_options=request_options
            ),
        )

    def users_get_available_permissions_784083_af(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUsersPermission:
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
            self._with_raw_response.users_get_available_permissions_784083_af(request_options=request_options)
        )

    def users_get_opportunity_pipeline_view_settings_c69_f11_a7(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUsersOpportunityPipelineViewSettings:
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
            self._with_raw_response.users_get_opportunity_pipeline_view_settings_c69_f11_a7(
                request_options=request_options
            ),
        )

    def users_get_permissions_b71_a17_b9(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUsersFeature:
        """Send a ``GET`` request.

        Args:
            id_: Unique identifier for the user's permission.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.users_get_permissions_b71_a17_b9(id_, request_options=request_options))

    def users_get_permissions_bb6_d4_d6_b(
        self, user_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsUsersFeature]:
        """Send a ``GET`` request.

        Args:
            user_id: Value sent with the request.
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
            self._with_raw_response.users_get_permissions_bb6_d4_d6_b(user_id, request_options=request_options)
        )

    def users_get_permissions_dd385_b36(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsUsersFeature]:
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
        return unwrap(self._with_raw_response.users_get_permissions_dd385_b36(request_options=request_options))

    def users_get_permissions_fae9_ef9_c(
        self, user_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUsersFeature:
        """Send a ``GET`` request.

        Args:
            user_id: Value sent with the request.
            id_: Value sent with the request.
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
            self._with_raw_response.users_get_permissions_fae9_ef9_c(user_id, id_, request_options=request_options)
        )

    def users_get_8564_c547(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUsersUserInfo:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given user.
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
        return unwrap(self._with_raw_response.users_get_8564_c547(id_, request_options=request_options))

    def users_get_bf8_bffda(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsUsersUserInfo]:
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
        return unwrap(self._with_raw_response.users_get_bf8_bffda(request_options=request_options))

    def users_post_0_f04839_d(
        self,
        *,
        username: str | None = None,
        password: str | None = None,
        first_name: str | None = None,
        middle_name: str | None = None,
        last_name: str | None = None,
        name_prefix: str | None = None,
        name_suffix: str | None = None,
        full_name: str | None = None,
        salutation: str | None = None,
        role_name: str | None = None,
        status: StatusActWebApiUsersApiOrStr | None = None,
        must_change_password: bool | None = None,
        can_change_password: bool | None = None,
        password_expires: bool | None = None,
        permissions: list[ActWebApiModelsUsersPermission | ActWebApiModelsUsersPermissionDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsUsersUserInfo:
        """Send a ``POST`` request.

        Args:
            username: A unique login id
            password: The password used to login
            first_name: Represents the first name of a contact name.
            middle_name: Represents the middle name of a contact name.
            last_name: Represents the last name of a contact name.
            name_prefix: Represents the first name prefix of a contact name.
            name_suffix: Represents the suffix of a contact name.
            full_name: The first name, any middle names, and surname of a contact. This may also include name prefixes
                and sufixes that are defined within Act!
            salutation: Represents the salutation of the contact name
            role_name: Value sent with the request.
            status: Value sent with the request.
            must_change_password: Value sent with the request.
            can_change_password: Value sent with the request.
            password_expires: Value sent with the request.
            permissions: Value sent with the request.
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
            self._with_raw_response.users_post_0_f04839_d(
                username=username,
                password=password,
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
                name_prefix=name_prefix,
                name_suffix=name_suffix,
                full_name=full_name,
                salutation=salutation,
                role_name=role_name,
                status=status,
                must_change_password=must_change_password,
                can_change_password=can_change_password,
                password_expires=password_expires,
                permissions=permissions,
                request_options=request_options,
            ),
        )

    def users_post_3_cf6457_e(
        self,
        id_: str,
        *,
        username: str | None = None,
        password: str | None = None,
        role_name: str | None = None,
        status: StatusActWebApiUsersApiOrStr | None = None,
        must_change_password: bool | None = None,
        can_change_password: bool | None = None,
        password_expires: bool | None = None,
        permissions: list[ActWebApiModelsUsersPermission | ActWebApiModelsUsersPermissionDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsUsersUserInfo:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for the contact.
            username: A unique login id
            password: The password used to login
            role_name: Value sent with the request.
            status: Value sent with the request.
            must_change_password: Value sent with the request.
            can_change_password: Value sent with the request.
            password_expires: Value sent with the request.
            permissions: Value sent with the request.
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
            self._with_raw_response.users_post_3_cf6457_e(
                id_,
                username=username,
                password=password,
                role_name=role_name,
                status=status,
                must_change_password=must_change_password,
                can_change_password=can_change_password,
                password_expires=password_expires,
                permissions=permissions,
                request_options=request_options,
            ),
        )

    def users_put_analytic_configuration_view_definitions_676_a59_fa(
        self,
        id_: str,
        *,
        user_id: str | None = None,
        definition: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for the current logged in user.
            user_id: The unique identifier (id) for the user.
            definition: The configuration schema definitions file (XML|Json)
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
            self._with_raw_response.users_put_analytic_configuration_view_definitions_676_a59_fa(
                id_, user_id=user_id, definition=definition, request_options=request_options
            ),
        )

    def users_put_opportunity_pipeline_view_settings_cb26_e079(
        self,
        user_id_template: str,
        *,
        user_id: str | None = None,
        settings_definition: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            user_id_template: The unique identifier (id) for the current logged in user.
            user_id: The unique identifier (id) the user.
            settings_definition: The configuration schema definitions file (XML|Json)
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
            self._with_raw_response.users_put_opportunity_pipeline_view_settings_cb26_e079(
                user_id_template,
                user_id=user_id,
                settings_definition=settings_definition,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> UsersWithRawResponse:
        return self._with_raw_response


class AsyncUsers:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncUsersWithRawResponse(client, server)

    async def users_delete_analytic_configuration_view_definitions_bde9_ad07(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for the current logged in user.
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
            await self._with_raw_response.users_delete_analytic_configuration_view_definitions_bde9_ad07(
                id_, request_options=request_options
            ),
        )

    async def users_delete_and_contact_6643_f4_aa(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given user.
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
            await self._with_raw_response.users_delete_and_contact_6643_f4_aa(id_, request_options=request_options)
        )

    async def users_delete_3_c7_f08_ed(
        self,
        id_: str,
        *,
        reassign_to: str | None = None,
        remove_contact: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given user.
            reassign_to: The unique identifier (id) for the user to reassign records to. If null, all records for this
                user will be deleted.
            remove_contact: If true, the contact for this user will also be removed.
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
            await self._with_raw_response.users_delete_3_c7_f08_ed(
                id_, reassign_to=reassign_to, remove_contact=remove_contact, request_options=request_options
            ),
        )

    async def users_get_accessors_17298_fe5(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsUsersAccessor]:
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
        return unwrap(await self._with_raw_response.users_get_accessors_17298_fe5(request_options=request_options))

    async def users_get_analytic_configuration_view_definitions_3800_da22(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsConfigurationConfigurationDefinition:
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
            await self._with_raw_response.users_get_analytic_configuration_view_definitions_3800_da22(
                request_options=request_options
            ),
        )

    async def users_get_available_permissions_784083_af(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUsersPermission:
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
            await self._with_raw_response.users_get_available_permissions_784083_af(request_options=request_options)
        )

    async def users_get_opportunity_pipeline_view_settings_c69_f11_a7(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUsersOpportunityPipelineViewSettings:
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
            await self._with_raw_response.users_get_opportunity_pipeline_view_settings_c69_f11_a7(
                request_options=request_options
            ),
        )

    async def users_get_permissions_b71_a17_b9(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUsersFeature:
        """Send a ``GET`` request.

        Args:
            id_: Unique identifier for the user's permission.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.users_get_permissions_b71_a17_b9(id_, request_options=request_options)
        )

    async def users_get_permissions_bb6_d4_d6_b(
        self, user_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsUsersFeature]:
        """Send a ``GET`` request.

        Args:
            user_id: Value sent with the request.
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
            await self._with_raw_response.users_get_permissions_bb6_d4_d6_b(user_id, request_options=request_options)
        )

    async def users_get_permissions_dd385_b36(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsUsersFeature]:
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
        return unwrap(await self._with_raw_response.users_get_permissions_dd385_b36(request_options=request_options))

    async def users_get_permissions_fae9_ef9_c(
        self, user_id: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUsersFeature:
        """Send a ``GET`` request.

        Args:
            user_id: Value sent with the request.
            id_: Value sent with the request.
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
            await self._with_raw_response.users_get_permissions_fae9_ef9_c(
                user_id, id_, request_options=request_options
            ),
        )

    async def users_get_8564_c547(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsUsersUserInfo:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given user.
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
        return unwrap(await self._with_raw_response.users_get_8564_c547(id_, request_options=request_options))

    async def users_get_bf8_bffda(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsUsersUserInfo]:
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
        return unwrap(await self._with_raw_response.users_get_bf8_bffda(request_options=request_options))

    async def users_post_0_f04839_d(
        self,
        *,
        username: str | None = None,
        password: str | None = None,
        first_name: str | None = None,
        middle_name: str | None = None,
        last_name: str | None = None,
        name_prefix: str | None = None,
        name_suffix: str | None = None,
        full_name: str | None = None,
        salutation: str | None = None,
        role_name: str | None = None,
        status: StatusActWebApiUsersApiOrStr | None = None,
        must_change_password: bool | None = None,
        can_change_password: bool | None = None,
        password_expires: bool | None = None,
        permissions: list[ActWebApiModelsUsersPermission | ActWebApiModelsUsersPermissionDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsUsersUserInfo:
        """Send a ``POST`` request.

        Args:
            username: A unique login id
            password: The password used to login
            first_name: Represents the first name of a contact name.
            middle_name: Represents the middle name of a contact name.
            last_name: Represents the last name of a contact name.
            name_prefix: Represents the first name prefix of a contact name.
            name_suffix: Represents the suffix of a contact name.
            full_name: The first name, any middle names, and surname of a contact. This may also include name prefixes
                and sufixes that are defined within Act!
            salutation: Represents the salutation of the contact name
            role_name: Value sent with the request.
            status: Value sent with the request.
            must_change_password: Value sent with the request.
            can_change_password: Value sent with the request.
            password_expires: Value sent with the request.
            permissions: Value sent with the request.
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
            await self._with_raw_response.users_post_0_f04839_d(
                username=username,
                password=password,
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
                name_prefix=name_prefix,
                name_suffix=name_suffix,
                full_name=full_name,
                salutation=salutation,
                role_name=role_name,
                status=status,
                must_change_password=must_change_password,
                can_change_password=can_change_password,
                password_expires=password_expires,
                permissions=permissions,
                request_options=request_options,
            ),
        )

    async def users_post_3_cf6457_e(
        self,
        id_: str,
        *,
        username: str | None = None,
        password: str | None = None,
        role_name: str | None = None,
        status: StatusActWebApiUsersApiOrStr | None = None,
        must_change_password: bool | None = None,
        can_change_password: bool | None = None,
        password_expires: bool | None = None,
        permissions: list[ActWebApiModelsUsersPermission | ActWebApiModelsUsersPermissionDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsUsersUserInfo:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for the contact.
            username: A unique login id
            password: The password used to login
            role_name: Value sent with the request.
            status: Value sent with the request.
            must_change_password: Value sent with the request.
            can_change_password: Value sent with the request.
            password_expires: Value sent with the request.
            permissions: Value sent with the request.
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
            await self._with_raw_response.users_post_3_cf6457_e(
                id_,
                username=username,
                password=password,
                role_name=role_name,
                status=status,
                must_change_password=must_change_password,
                can_change_password=can_change_password,
                password_expires=password_expires,
                permissions=permissions,
                request_options=request_options,
            ),
        )

    async def users_put_analytic_configuration_view_definitions_676_a59_fa(
        self,
        id_: str,
        *,
        user_id: str | None = None,
        definition: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for the current logged in user.
            user_id: The unique identifier (id) for the user.
            definition: The configuration schema definitions file (XML|Json)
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
            await self._with_raw_response.users_put_analytic_configuration_view_definitions_676_a59_fa(
                id_, user_id=user_id, definition=definition, request_options=request_options
            ),
        )

    async def users_put_opportunity_pipeline_view_settings_cb26_e079(
        self,
        user_id_template: str,
        *,
        user_id: str | None = None,
        settings_definition: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            user_id_template: The unique identifier (id) for the current logged in user.
            user_id: The unique identifier (id) the user.
            settings_definition: The configuration schema definitions file (XML|Json)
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
            await self._with_raw_response.users_put_opportunity_pipeline_view_settings_cb26_e079(
                user_id_template,
                user_id=user_id,
                settings_definition=settings_definition,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncUsersWithRawResponse:
        return self._with_raw_response


class UsersWithRawResponse(BaseRawResponse[RawClient, Server]):
    def users_delete_analytic_configuration_view_definitions_bde9_ad07(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UsersDeleteAnalyticConfigurationViewDefinitionsBde9Ad07ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for the current logged in user.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/users/analytics/configurations/view-definitions/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=users_delete_analytic_configuration_view_definitions_bde9_ad07_error_mapper,
            request_options=request_options,
        )

    def users_delete_and_contact_6643_f4_aa(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UsersDeleteAndContact6643F4AaErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given user.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/users/{id}/contact-info"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=users_delete_and_contact6643_f4_aa_error_mapper,
            request_options=request_options,
        )

    def users_delete_3_c7_f08_ed(
        self,
        id_: str,
        *,
        reassign_to: str | None = None,
        remove_contact: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UsersDelete3C7F08EdErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given user.
            reassign_to: The unique identifier (id) for the user to reassign records to. If null, all records for this
                user will be deleted.
            remove_contact: If true, the contact for this user will also be removed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/users/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str | None]("reassignTo", reassign_to),
                param[bool | None]("removeContact", remove_contact),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=users_delete3_c7_f08_ed_error_mapper,
            request_options=request_options,
        )

    def users_get_accessors_17298_fe5(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsUsersAccessor], UsersGetAccessors17298Fe5ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/accessors"),
            decoder=json_decoder[list[ActWebApiModelsUsersAccessor]],
            error_mapper=users_get_accessors17298_fe5_error_mapper,
            request_options=request_options,
        )

    def users_get_analytic_configuration_view_definitions_3800_da22(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsConfigurationConfigurationDefinition,
        UsersGetAnalyticConfigurationViewDefinitions3800Da22ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/users/analytics/configurations/view-definitions"),
            decoder=json_decoder[ActWebApiModelsConfigurationConfigurationDefinition],
            error_mapper=users_get_analytic_configuration_view_definitions3800_da22_error_mapper,
            request_options=request_options,
        )

    def users_get_available_permissions_784083_af(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsUsersPermission, UsersGetAvailablePermissions784083AfErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/users/permissions"),
            decoder=json_decoder[ActWebApiModelsUsersPermission],
            error_mapper=users_get_available_permissions784083_af_error_mapper,
            request_options=request_options,
        )

    def users_get_opportunity_pipeline_view_settings_c69_f11_a7(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsUsersOpportunityPipelineViewSettings, UsersGetOpportunityPipelineViewSettingsC69F11A7ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/users/analytics/configurations/opportunity-pipeline"),
            decoder=json_decoder[ActWebApiModelsUsersOpportunityPipelineViewSettings],
            error_mapper=users_get_opportunity_pipeline_view_settings_c69_f11_a7_error_mapper,
            request_options=request_options,
        )

    def users_get_permissions_b71_a17_b9(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsUsersFeature, UsersGetPermissionsB71A17B9ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: Unique identifier for the user's permission.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/permissions/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[ActWebApiModelsUsersFeature],
            error_mapper=users_get_permissions_b71_a17_b9_error_mapper,
            request_options=request_options,
        )

    def users_get_permissions_bb6_d4_d6_b(
        self, user_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsUsersFeature], UsersGetPermissionsBb6D4D6BErrorBody]:
        """Send a ``GET`` request.

        Args:
            user_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/users/{userId}/permissions"),
            path_params=[param[str]("userId", user_id)],
            decoder=json_decoder[list[ActWebApiModelsUsersFeature]],
            error_mapper=users_get_permissions_bb6_d4_d6_b_error_mapper,
            request_options=request_options,
        )

    def users_get_permissions_dd385_b36(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsUsersFeature], UsersGetPermissionsDd385B36ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/permissions"),
            decoder=json_decoder[list[ActWebApiModelsUsersFeature]],
            error_mapper=users_get_permissions_dd385_b36_error_mapper,
            request_options=request_options,
        )

    def users_get_permissions_fae9_ef9_c(
        self, user_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsUsersFeature, UsersGetPermissionsFae9Ef9CErrorBody]:
        """Send a ``GET`` request.

        Args:
            user_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/users/{userId}/permissions/{id}"),
            path_params=[param[str]("userId", user_id), param[str]("id", id_)],
            decoder=json_decoder[ActWebApiModelsUsersFeature],
            error_mapper=users_get_permissions_fae9_ef9_c_error_mapper,
            request_options=request_options,
        )

    def users_get_8564_c547(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsUsersUserInfo, UsersGet8564C547ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given user.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/users/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[ActWebApiModelsUsersUserInfo],
            error_mapper=users_get8564_c547_error_mapper,
            request_options=request_options,
        )

    def users_get_bf8_bffda(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsUsersUserInfo], UsersGetBf8BffdaErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/users"),
            decoder=json_decoder[list[ActWebApiModelsUsersUserInfo]],
            error_mapper=users_get_bf8_bffda_error_mapper,
            request_options=request_options,
        )

    def users_post_0_f04839_d(
        self,
        *,
        username: str | None = None,
        password: str | None = None,
        first_name: str | None = None,
        middle_name: str | None = None,
        last_name: str | None = None,
        name_prefix: str | None = None,
        name_suffix: str | None = None,
        full_name: str | None = None,
        salutation: str | None = None,
        role_name: str | None = None,
        status: StatusActWebApiUsersApiOrStr | None = None,
        must_change_password: bool | None = None,
        can_change_password: bool | None = None,
        password_expires: bool | None = None,
        permissions: list[ActWebApiModelsUsersPermission | ActWebApiModelsUsersPermissionDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsUsersUserInfo, UsersPost0F04839DErrorBody]:
        """Send a ``POST`` request.

        Args:
            username: A unique login id
            password: The password used to login
            first_name: Represents the first name of a contact name.
            middle_name: Represents the middle name of a contact name.
            last_name: Represents the last name of a contact name.
            name_prefix: Represents the first name prefix of a contact name.
            name_suffix: Represents the suffix of a contact name.
            full_name: The first name, any middle names, and surname of a contact. This may also include name prefixes
                and sufixes that are defined within Act!
            salutation: Represents the salutation of the contact name
            role_name: Value sent with the request.
            status: Value sent with the request.
            must_change_password: Value sent with the request.
            can_change_password: Value sent with the request.
            password_expires: Value sent with the request.
            permissions: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/users"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("username", username),
                param[str | None]("password", password),
                param[str | None]("firstName", first_name),
                param[str | None]("middleName", middle_name),
                param[str | None]("lastName", last_name),
                param[str | None]("namePrefix", name_prefix),
                param[str | None]("nameSuffix", name_suffix),
                param[str | None]("fullName", full_name),
                param[str | None]("salutation", salutation),
                param[str | None]("roleName", role_name),
                param[StatusActWebApiUsersApiOrStr | None]("status", status),
                param[bool | None]("mustChangePassword", must_change_password),
                param[bool | None]("canChangePassword", can_change_password),
                param[bool | None]("passwordExpires", password_expires),
                param[list[ActWebApiModelsUsersPermission | ActWebApiModelsUsersPermissionDict] | None](
                    "permissions", permissions
                ),
            ),
            decoder=json_decoder[ActWebApiModelsUsersUserInfo],
            error_mapper=users_post0_f04839_d_error_mapper,
            request_options=request_options,
        )

    def users_post_3_cf6457_e(
        self,
        id_: str,
        *,
        username: str | None = None,
        password: str | None = None,
        role_name: str | None = None,
        status: StatusActWebApiUsersApiOrStr | None = None,
        must_change_password: bool | None = None,
        can_change_password: bool | None = None,
        password_expires: bool | None = None,
        permissions: list[ActWebApiModelsUsersPermission | ActWebApiModelsUsersPermissionDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsUsersUserInfo, UsersPost3Cf6457EErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for the contact.
            username: A unique login id
            password: The password used to login
            role_name: Value sent with the request.
            status: Value sent with the request.
            must_change_password: Value sent with the request.
            can_change_password: Value sent with the request.
            password_expires: Value sent with the request.
            permissions: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/contacts/{id}/users"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("username", username),
                param[str | None]("password", password),
                param[str | None]("roleName", role_name),
                param[StatusActWebApiUsersApiOrStr | None]("status", status),
                param[bool | None]("mustChangePassword", must_change_password),
                param[bool | None]("canChangePassword", can_change_password),
                param[bool | None]("passwordExpires", password_expires),
                param[list[ActWebApiModelsUsersPermission | ActWebApiModelsUsersPermissionDict] | None](
                    "permissions", permissions
                ),
            ),
            decoder=json_decoder[ActWebApiModelsUsersUserInfo],
            error_mapper=users_post3_cf6457_e_error_mapper,
            request_options=request_options,
        )

    def users_put_analytic_configuration_view_definitions_676_a59_fa(
        self,
        id_: str,
        *,
        user_id: str | None = None,
        definition: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UsersPutAnalyticConfigurationViewDefinitions676A59FaErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for the current logged in user.
            user_id: The unique identifier (id) for the user.
            definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/users/analytics/configurations/view-definitions/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("userId", user_id), param[str | None]("definition", definition)),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=users_put_analytic_configuration_view_definitions676_a59_fa_error_mapper,
            request_options=request_options,
        )

    def users_put_opportunity_pipeline_view_settings_cb26_e079(
        self,
        user_id_template: str,
        *,
        user_id: str | None = None,
        settings_definition: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UsersPutOpportunityPipelineViewSettingsCb26E079ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            user_id_template: The unique identifier (id) for the current logged in user.
            user_id: The unique identifier (id) the user.
            settings_definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/users/analytics/configurations/opportunity-pipeline/{userId}"),
            path_params=[param[str]("userId", user_id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("userId", user_id), param[str | None]("settingsDefinition", settings_definition)
            ),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=users_put_opportunity_pipeline_view_settings_cb26_e079_error_mapper,
            request_options=request_options,
        )


class AsyncUsersWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def users_delete_analytic_configuration_view_definitions_bde9_ad07(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UsersDeleteAnalyticConfigurationViewDefinitionsBde9Ad07ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for the current logged in user.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/users/analytics/configurations/view-definitions/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=users_delete_analytic_configuration_view_definitions_bde9_ad07_error_mapper,
            request_options=request_options,
        )

    async def users_delete_and_contact_6643_f4_aa(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], UsersDeleteAndContact6643F4AaErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given user.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/users/{id}/contact-info"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=users_delete_and_contact6643_f4_aa_error_mapper,
            request_options=request_options,
        )

    async def users_delete_3_c7_f08_ed(
        self,
        id_: str,
        *,
        reassign_to: str | None = None,
        remove_contact: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UsersDelete3C7F08EdErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given user.
            reassign_to: The unique identifier (id) for the user to reassign records to. If null, all records for this
                user will be deleted.
            remove_contact: If true, the contact for this user will also be removed.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/users/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[str | None]("reassignTo", reassign_to),
                param[bool | None]("removeContact", remove_contact),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=users_delete3_c7_f08_ed_error_mapper,
            request_options=request_options,
        )

    async def users_get_accessors_17298_fe5(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsUsersAccessor], UsersGetAccessors17298Fe5ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/accessors"),
            decoder=async_json_decoder[list[ActWebApiModelsUsersAccessor]],
            error_mapper=users_get_accessors17298_fe5_error_mapper,
            request_options=request_options,
        )

    async def users_get_analytic_configuration_view_definitions_3800_da22(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsConfigurationConfigurationDefinition,
        UsersGetAnalyticConfigurationViewDefinitions3800Da22ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/users/analytics/configurations/view-definitions"),
            decoder=async_json_decoder[ActWebApiModelsConfigurationConfigurationDefinition],
            error_mapper=users_get_analytic_configuration_view_definitions3800_da22_error_mapper,
            request_options=request_options,
        )

    async def users_get_available_permissions_784083_af(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsUsersPermission, UsersGetAvailablePermissions784083AfErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/users/permissions"),
            decoder=async_json_decoder[ActWebApiModelsUsersPermission],
            error_mapper=users_get_available_permissions784083_af_error_mapper,
            request_options=request_options,
        )

    async def users_get_opportunity_pipeline_view_settings_c69_f11_a7(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsUsersOpportunityPipelineViewSettings, UsersGetOpportunityPipelineViewSettingsC69F11A7ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/users/analytics/configurations/opportunity-pipeline"),
            decoder=async_json_decoder[ActWebApiModelsUsersOpportunityPipelineViewSettings],
            error_mapper=users_get_opportunity_pipeline_view_settings_c69_f11_a7_error_mapper,
            request_options=request_options,
        )

    async def users_get_permissions_b71_a17_b9(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsUsersFeature, UsersGetPermissionsB71A17B9ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: Unique identifier for the user's permission.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/permissions/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[ActWebApiModelsUsersFeature],
            error_mapper=users_get_permissions_b71_a17_b9_error_mapper,
            request_options=request_options,
        )

    async def users_get_permissions_bb6_d4_d6_b(
        self, user_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsUsersFeature], UsersGetPermissionsBb6D4D6BErrorBody]:
        """Send a ``GET`` request.

        Args:
            user_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/users/{userId}/permissions"),
            path_params=[param[str]("userId", user_id)],
            decoder=async_json_decoder[list[ActWebApiModelsUsersFeature]],
            error_mapper=users_get_permissions_bb6_d4_d6_b_error_mapper,
            request_options=request_options,
        )

    async def users_get_permissions_dd385_b36(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsUsersFeature], UsersGetPermissionsDd385B36ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/permissions"),
            decoder=async_json_decoder[list[ActWebApiModelsUsersFeature]],
            error_mapper=users_get_permissions_dd385_b36_error_mapper,
            request_options=request_options,
        )

    async def users_get_permissions_fae9_ef9_c(
        self, user_id: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsUsersFeature, UsersGetPermissionsFae9Ef9CErrorBody]:
        """Send a ``GET`` request.

        Args:
            user_id: Value sent with the request.
            id_: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/users/{userId}/permissions/{id}"),
            path_params=[param[str]("userId", user_id), param[str]("id", id_)],
            decoder=async_json_decoder[ActWebApiModelsUsersFeature],
            error_mapper=users_get_permissions_fae9_ef9_c_error_mapper,
            request_options=request_options,
        )

    async def users_get_8564_c547(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsUsersUserInfo, UsersGet8564C547ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given user.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/users/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[ActWebApiModelsUsersUserInfo],
            error_mapper=users_get8564_c547_error_mapper,
            request_options=request_options,
        )

    async def users_get_bf8_bffda(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsUsersUserInfo], UsersGetBf8BffdaErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/users"),
            decoder=async_json_decoder[list[ActWebApiModelsUsersUserInfo]],
            error_mapper=users_get_bf8_bffda_error_mapper,
            request_options=request_options,
        )

    async def users_post_0_f04839_d(
        self,
        *,
        username: str | None = None,
        password: str | None = None,
        first_name: str | None = None,
        middle_name: str | None = None,
        last_name: str | None = None,
        name_prefix: str | None = None,
        name_suffix: str | None = None,
        full_name: str | None = None,
        salutation: str | None = None,
        role_name: str | None = None,
        status: StatusActWebApiUsersApiOrStr | None = None,
        must_change_password: bool | None = None,
        can_change_password: bool | None = None,
        password_expires: bool | None = None,
        permissions: list[ActWebApiModelsUsersPermission | ActWebApiModelsUsersPermissionDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsUsersUserInfo, UsersPost0F04839DErrorBody]:
        """Send a ``POST`` request.

        Args:
            username: A unique login id
            password: The password used to login
            first_name: Represents the first name of a contact name.
            middle_name: Represents the middle name of a contact name.
            last_name: Represents the last name of a contact name.
            name_prefix: Represents the first name prefix of a contact name.
            name_suffix: Represents the suffix of a contact name.
            full_name: The first name, any middle names, and surname of a contact. This may also include name prefixes
                and sufixes that are defined within Act!
            salutation: Represents the salutation of the contact name
            role_name: Value sent with the request.
            status: Value sent with the request.
            must_change_password: Value sent with the request.
            can_change_password: Value sent with the request.
            password_expires: Value sent with the request.
            permissions: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/users"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("username", username),
                param[str | None]("password", password),
                param[str | None]("firstName", first_name),
                param[str | None]("middleName", middle_name),
                param[str | None]("lastName", last_name),
                param[str | None]("namePrefix", name_prefix),
                param[str | None]("nameSuffix", name_suffix),
                param[str | None]("fullName", full_name),
                param[str | None]("salutation", salutation),
                param[str | None]("roleName", role_name),
                param[StatusActWebApiUsersApiOrStr | None]("status", status),
                param[bool | None]("mustChangePassword", must_change_password),
                param[bool | None]("canChangePassword", can_change_password),
                param[bool | None]("passwordExpires", password_expires),
                param[list[ActWebApiModelsUsersPermission | ActWebApiModelsUsersPermissionDict] | None](
                    "permissions", permissions
                ),
            ),
            decoder=async_json_decoder[ActWebApiModelsUsersUserInfo],
            error_mapper=users_post0_f04839_d_error_mapper,
            request_options=request_options,
        )

    async def users_post_3_cf6457_e(
        self,
        id_: str,
        *,
        username: str | None = None,
        password: str | None = None,
        role_name: str | None = None,
        status: StatusActWebApiUsersApiOrStr | None = None,
        must_change_password: bool | None = None,
        can_change_password: bool | None = None,
        password_expires: bool | None = None,
        permissions: list[ActWebApiModelsUsersPermission | ActWebApiModelsUsersPermissionDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsUsersUserInfo, UsersPost3Cf6457EErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for the contact.
            username: A unique login id
            password: The password used to login
            role_name: Value sent with the request.
            status: Value sent with the request.
            must_change_password: Value sent with the request.
            can_change_password: Value sent with the request.
            password_expires: Value sent with the request.
            permissions: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/contacts/{id}/users"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("username", username),
                param[str | None]("password", password),
                param[str | None]("roleName", role_name),
                param[StatusActWebApiUsersApiOrStr | None]("status", status),
                param[bool | None]("mustChangePassword", must_change_password),
                param[bool | None]("canChangePassword", can_change_password),
                param[bool | None]("passwordExpires", password_expires),
                param[list[ActWebApiModelsUsersPermission | ActWebApiModelsUsersPermissionDict] | None](
                    "permissions", permissions
                ),
            ),
            decoder=async_json_decoder[ActWebApiModelsUsersUserInfo],
            error_mapper=users_post3_cf6457_e_error_mapper,
            request_options=request_options,
        )

    async def users_put_analytic_configuration_view_definitions_676_a59_fa(
        self,
        id_: str,
        *,
        user_id: str | None = None,
        definition: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UsersPutAnalyticConfigurationViewDefinitions676A59FaErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for the current logged in user.
            user_id: The unique identifier (id) for the user.
            definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/users/analytics/configurations/view-definitions/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[str | None]("userId", user_id), param[str | None]("definition", definition)),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=users_put_analytic_configuration_view_definitions676_a59_fa_error_mapper,
            request_options=request_options,
        )

    async def users_put_opportunity_pipeline_view_settings_cb26_e079(
        self,
        user_id_template: str,
        *,
        user_id: str | None = None,
        settings_definition: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], UsersPutOpportunityPipelineViewSettingsCb26E079ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            user_id_template: The unique identifier (id) for the current logged in user.
            user_id: The unique identifier (id) the user.
            settings_definition: The configuration schema definitions file (XML|Json)
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/users/analytics/configurations/opportunity-pipeline/{userId}"),
            path_params=[param[str]("userId", user_id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("userId", user_id), param[str | None]("settingsDefinition", settings_definition)
            ),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=users_put_opportunity_pipeline_view_settings_cb26_e079_error_mapper,
            request_options=request_options,
        )
