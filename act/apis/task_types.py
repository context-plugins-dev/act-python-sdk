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
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.task_types_delete_aa10_e002_error import (
    TaskTypesDeleteAa10E002ErrorBody,
    task_types_delete_aa10_e002_error_mapper,
)
from ..errors.task_types_get_by_id82_b0_e217_error import (
    TaskTypesGetById82B0E217ErrorBody,
    task_types_get_by_id82_b0_e217_error_mapper,
)
from ..errors.task_types_get_ca70_dd31_error import TaskTypesGetCa70Dd31ErrorBody, task_types_get_ca70_dd31_error_mapper
from ..errors.task_types_get_regarding_dropdown_list9668_d3_e9_error import (
    TaskTypesGetRegardingDropdownList9668D3E9ErrorBody,
    task_types_get_regarding_dropdown_list9668_d3_e9_error_mapper,
)
from ..errors.task_types_patch_c3_e0417_b_error import (
    TaskTypesPatchC3E0417BErrorBody,
    task_types_patch_c3_e0417_b_error_mapper,
)
from ..errors.task_types_patch_update_batch_of_activity_tasks_de61_ffcd_error import (
    TaskTypesPatchUpdateBatchOfActivityTasksDe61FfcdErrorBody,
    task_types_patch_update_batch_of_activity_tasks_de61_ffcd_error_mapper,
)
from ..errors.task_types_post49_d8_fca6_error import (
    TaskTypesPost49D8Fca6ErrorBody,
    task_types_post49_d8_fca6_error_mapper,
)
from ..errors.task_types_put85_cd258_c_error import TaskTypesPut85Cd258CErrorBody, task_types_put85_cd258_c_error_mapper
from ..models.act_web_api_models_meta_data_picklists_drop_down_pick_list_item import (
    ActWebApiModelsMetaDataPicklistsDropDownPickListItem,
)
from ..models.act_web_api_models_preferences_task_default_preferences import (
    ActWebApiModelsPreferencesTaskDefaultPreferences,
    ActWebApiModelsPreferencesTaskDefaultPreferencesDict,
)
from ..models.act_web_api_models_task_types_task_type import (
    ActWebApiModelsTaskTypesTaskType,
    ActWebApiModelsTaskTypesTaskTypeDict,
)
from ..models.act_web_api_models_task_types_task_types_history_type import (
    ActWebApiModelsTaskTypesTaskTypesHistoryType,
    ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict,
)
from ..server.server import Server


class TaskTypes:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = TaskTypesWithRawResponse(client, server)

    def task_types_delete_aa10_e002(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given custom task type.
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
        return unwrap(self._with_raw_response.task_types_delete_aa10_e002(id_, request_options=request_options))

    def task_types_get_by_id_82_b0_e217(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsTaskTypesTaskType:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given task type.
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
        return unwrap(self._with_raw_response.task_types_get_by_id_82_b0_e217(id_, request_options=request_options))

    def task_types_get_regarding_dropdown_list_9668_d3_e9(
        self, task_type_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem]:
        """Send a ``GET`` request.

        Args:
            task_type_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.task_types_get_regarding_dropdown_list_9668_d3_e9(
                task_type_id, request_options=request_options
            ),
        )

    def task_types_get_ca70_dd31(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsTaskTypesTaskType]:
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
        return unwrap(self._with_raw_response.task_types_get_ca70_dd31(request_options=request_options))

    def task_types_patch_update_batch_of_activity_tasks_de61_ffcd(
        self,
        body: list[ActWebApiModelsTaskTypesTaskType | ActWebApiModelsTaskTypesTaskTypeDict],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsTaskTypesTaskType]:
        """Send a ``PATCH`` request.

        Args:
            body: The list of custom task type.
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
            self._with_raw_response.task_types_patch_update_batch_of_activity_tasks_de61_ffcd(
                body, request_options=request_options
            ),
        )

    def task_types_patch_c3_e0417_b(
        self,
        id_template: int,
        *,
        id_: int | None = None,
        name: str | None = None,
        description: str | None = None,
        is_active: bool | None = None,
        is_custom: bool | None = None,
        is_deletable: bool | None = None,
        task_type_guid: str | None = None,
        history_types: (
            list[ActWebApiModelsTaskTypesTaskTypesHistoryType | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict] | None
        ) = None,
        default_preferences: (
            ActWebApiModelsPreferencesTaskDefaultPreferences
            | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsTaskTypesTaskType:
        """Send a ``PATCH`` request.

        Args:
            id_template: The unique identifier (id) for a given custom task type.
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            is_active: Value sent with the request.
            is_custom: Value sent with the request.
            is_deletable: Indicate that the task type can be deleted.
            task_type_guid: Value sent with the request.
            history_types: Value sent with the request.
            default_preferences: Value sent with the request.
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
            self._with_raw_response.task_types_patch_c3_e0417_b(
                id_template,
                id_=id_,
                name=name,
                description=description,
                is_active=is_active,
                is_custom=is_custom,
                is_deletable=is_deletable,
                task_type_guid=task_type_guid,
                history_types=history_types,
                default_preferences=default_preferences,
                request_options=request_options,
            ),
        )

    def task_types_post_49_d8_fca6(
        self,
        *,
        id_: int | None = None,
        name: str | None = None,
        description: str | None = None,
        is_active: bool | None = None,
        is_custom: bool | None = None,
        is_deletable: bool | None = None,
        task_type_guid: str | None = None,
        history_types: (
            list[ActWebApiModelsTaskTypesTaskTypesHistoryType | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict] | None
        ) = None,
        default_preferences: (
            ActWebApiModelsPreferencesTaskDefaultPreferences
            | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsTaskTypesTaskType:
        """Send a ``POST`` request.

        Args:
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            is_active: Value sent with the request.
            is_custom: Value sent with the request.
            is_deletable: Indicate that the task type can be deleted.
            task_type_guid: Value sent with the request.
            history_types: Value sent with the request.
            default_preferences: Value sent with the request.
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
            self._with_raw_response.task_types_post_49_d8_fca6(
                id_=id_,
                name=name,
                description=description,
                is_active=is_active,
                is_custom=is_custom,
                is_deletable=is_deletable,
                task_type_guid=task_type_guid,
                history_types=history_types,
                default_preferences=default_preferences,
                request_options=request_options,
            ),
        )

    def task_types_put_85_cd258_c(
        self,
        id_template: int,
        *,
        id_: int | None = None,
        name: str | None = None,
        description: str | None = None,
        is_active: bool | None = None,
        is_custom: bool | None = None,
        is_deletable: bool | None = None,
        task_type_guid: str | None = None,
        history_types: (
            list[ActWebApiModelsTaskTypesTaskTypesHistoryType | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict] | None
        ) = None,
        default_preferences: (
            ActWebApiModelsPreferencesTaskDefaultPreferences
            | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsTaskTypesTaskType:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given custom task type.
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            is_active: Value sent with the request.
            is_custom: Value sent with the request.
            is_deletable: Indicate that the task type can be deleted.
            task_type_guid: Value sent with the request.
            history_types: Value sent with the request.
            default_preferences: Value sent with the request.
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
            self._with_raw_response.task_types_put_85_cd258_c(
                id_template,
                id_=id_,
                name=name,
                description=description,
                is_active=is_active,
                is_custom=is_custom,
                is_deletable=is_deletable,
                task_type_guid=task_type_guid,
                history_types=history_types,
                default_preferences=default_preferences,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> TaskTypesWithRawResponse:
        return self._with_raw_response


class AsyncTaskTypes:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncTaskTypesWithRawResponse(client, server)

    async def task_types_delete_aa10_e002(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given custom task type.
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
        return unwrap(await self._with_raw_response.task_types_delete_aa10_e002(id_, request_options=request_options))

    async def task_types_get_by_id_82_b0_e217(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsTaskTypesTaskType:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given task type.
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
            await self._with_raw_response.task_types_get_by_id_82_b0_e217(id_, request_options=request_options)
        )

    async def task_types_get_regarding_dropdown_list_9668_d3_e9(
        self, task_type_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem]:
        """Send a ``GET`` request.

        Args:
            task_type_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.task_types_get_regarding_dropdown_list_9668_d3_e9(
                task_type_id, request_options=request_options
            ),
        )

    async def task_types_get_ca70_dd31(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsTaskTypesTaskType]:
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
        return unwrap(await self._with_raw_response.task_types_get_ca70_dd31(request_options=request_options))

    async def task_types_patch_update_batch_of_activity_tasks_de61_ffcd(
        self,
        body: list[ActWebApiModelsTaskTypesTaskType | ActWebApiModelsTaskTypesTaskTypeDict],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsTaskTypesTaskType]:
        """Send a ``PATCH`` request.

        Args:
            body: The list of custom task type.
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
            await self._with_raw_response.task_types_patch_update_batch_of_activity_tasks_de61_ffcd(
                body, request_options=request_options
            ),
        )

    async def task_types_patch_c3_e0417_b(
        self,
        id_template: int,
        *,
        id_: int | None = None,
        name: str | None = None,
        description: str | None = None,
        is_active: bool | None = None,
        is_custom: bool | None = None,
        is_deletable: bool | None = None,
        task_type_guid: str | None = None,
        history_types: (
            list[ActWebApiModelsTaskTypesTaskTypesHistoryType | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict] | None
        ) = None,
        default_preferences: (
            ActWebApiModelsPreferencesTaskDefaultPreferences
            | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsTaskTypesTaskType:
        """Send a ``PATCH`` request.

        Args:
            id_template: The unique identifier (id) for a given custom task type.
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            is_active: Value sent with the request.
            is_custom: Value sent with the request.
            is_deletable: Indicate that the task type can be deleted.
            task_type_guid: Value sent with the request.
            history_types: Value sent with the request.
            default_preferences: Value sent with the request.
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
            await self._with_raw_response.task_types_patch_c3_e0417_b(
                id_template,
                id_=id_,
                name=name,
                description=description,
                is_active=is_active,
                is_custom=is_custom,
                is_deletable=is_deletable,
                task_type_guid=task_type_guid,
                history_types=history_types,
                default_preferences=default_preferences,
                request_options=request_options,
            ),
        )

    async def task_types_post_49_d8_fca6(
        self,
        *,
        id_: int | None = None,
        name: str | None = None,
        description: str | None = None,
        is_active: bool | None = None,
        is_custom: bool | None = None,
        is_deletable: bool | None = None,
        task_type_guid: str | None = None,
        history_types: (
            list[ActWebApiModelsTaskTypesTaskTypesHistoryType | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict] | None
        ) = None,
        default_preferences: (
            ActWebApiModelsPreferencesTaskDefaultPreferences
            | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsTaskTypesTaskType:
        """Send a ``POST`` request.

        Args:
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            is_active: Value sent with the request.
            is_custom: Value sent with the request.
            is_deletable: Indicate that the task type can be deleted.
            task_type_guid: Value sent with the request.
            history_types: Value sent with the request.
            default_preferences: Value sent with the request.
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
            await self._with_raw_response.task_types_post_49_d8_fca6(
                id_=id_,
                name=name,
                description=description,
                is_active=is_active,
                is_custom=is_custom,
                is_deletable=is_deletable,
                task_type_guid=task_type_guid,
                history_types=history_types,
                default_preferences=default_preferences,
                request_options=request_options,
            ),
        )

    async def task_types_put_85_cd258_c(
        self,
        id_template: int,
        *,
        id_: int | None = None,
        name: str | None = None,
        description: str | None = None,
        is_active: bool | None = None,
        is_custom: bool | None = None,
        is_deletable: bool | None = None,
        task_type_guid: str | None = None,
        history_types: (
            list[ActWebApiModelsTaskTypesTaskTypesHistoryType | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict] | None
        ) = None,
        default_preferences: (
            ActWebApiModelsPreferencesTaskDefaultPreferences
            | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsTaskTypesTaskType:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given custom task type.
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            is_active: Value sent with the request.
            is_custom: Value sent with the request.
            is_deletable: Indicate that the task type can be deleted.
            task_type_guid: Value sent with the request.
            history_types: Value sent with the request.
            default_preferences: Value sent with the request.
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
            await self._with_raw_response.task_types_put_85_cd258_c(
                id_template,
                id_=id_,
                name=name,
                description=description,
                is_active=is_active,
                is_custom=is_custom,
                is_deletable=is_deletable,
                task_type_guid=task_type_guid,
                history_types=history_types,
                default_preferences=default_preferences,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTaskTypesWithRawResponse:
        return self._with_raw_response


class TaskTypesWithRawResponse(BaseRawResponse[RawClient, Server]):
    def task_types_delete_aa10_e002(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TaskTypesDeleteAa10E002ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given custom task type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/task-types/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=task_types_delete_aa10_e002_error_mapper,
            request_options=request_options,
        )

    def task_types_get_by_id_82_b0_e217(
        self, id_: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsTaskTypesTaskType, TaskTypesGetById82B0E217ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given task type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/task-types/{id}"),
            path_params=[param[int]("id", id_)],
            decoder=json_decoder[ActWebApiModelsTaskTypesTaskType],
            error_mapper=task_types_get_by_id82_b0_e217_error_mapper,
            request_options=request_options,
        )

    def task_types_get_regarding_dropdown_list_9668_d3_e9(
        self, task_type_id: int, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem], TaskTypesGetRegardingDropdownList9668D3E9ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            task_type_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/task-types/{taskTypeId}/regarding-dropdown"),
            path_params=[param[int]("taskTypeId", task_type_id)],
            decoder=json_decoder[list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem]],
            error_mapper=task_types_get_regarding_dropdown_list9668_d3_e9_error_mapper,
            request_options=request_options,
        )

    def task_types_get_ca70_dd31(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsTaskTypesTaskType], TaskTypesGetCa70Dd31ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/task-types"),
            decoder=json_decoder[list[ActWebApiModelsTaskTypesTaskType]],
            error_mapper=task_types_get_ca70_dd31_error_mapper,
            request_options=request_options,
        )

    def task_types_patch_update_batch_of_activity_tasks_de61_ffcd(
        self,
        body: list[ActWebApiModelsTaskTypesTaskType | ActWebApiModelsTaskTypesTaskTypeDict],
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsTaskTypesTaskType], TaskTypesPatchUpdateBatchOfActivityTasksDe61FfcdErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            body: The list of custom task type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/task-types/batch"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[ActWebApiModelsTaskTypesTaskType | ActWebApiModelsTaskTypesTaskTypeDict]](body),
            decoder=json_decoder[list[ActWebApiModelsTaskTypesTaskType]],
            error_mapper=task_types_patch_update_batch_of_activity_tasks_de61_ffcd_error_mapper,
            request_options=request_options,
        )

    def task_types_patch_c3_e0417_b(
        self,
        id_template: int,
        *,
        id_: int | None = None,
        name: str | None = None,
        description: str | None = None,
        is_active: bool | None = None,
        is_custom: bool | None = None,
        is_deletable: bool | None = None,
        task_type_guid: str | None = None,
        history_types: (
            list[ActWebApiModelsTaskTypesTaskTypesHistoryType | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict] | None
        ) = None,
        default_preferences: (
            ActWebApiModelsPreferencesTaskDefaultPreferences
            | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsTaskTypesTaskType, TaskTypesPatchC3E0417BErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_template: The unique identifier (id) for a given custom task type.
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            is_active: Value sent with the request.
            is_custom: Value sent with the request.
            is_deletable: Indicate that the task type can be deleted.
            task_type_guid: Value sent with the request.
            history_types: Value sent with the request.
            default_preferences: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/task-types/{id}"),
            path_params=[param[int]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[int | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[bool | None]("isActive", is_active),
                param[bool | None]("isCustom", is_custom),
                param[bool | None]("isDeletable", is_deletable),
                param[str | None]("taskTypeGuid", task_type_guid),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsTaskTypesTaskTypesHistoryType
                                | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict
                            )
                        ]
                        | None
                    )
                ]("historyTypes", history_types),
                param[
                    (
                        ActWebApiModelsPreferencesTaskDefaultPreferences
                        | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
                        | None
                    )
                ]("defaultPreferences", default_preferences),
            ),
            decoder=json_decoder[ActWebApiModelsTaskTypesTaskType],
            error_mapper=task_types_patch_c3_e0417_b_error_mapper,
            request_options=request_options,
        )

    def task_types_post_49_d8_fca6(
        self,
        *,
        id_: int | None = None,
        name: str | None = None,
        description: str | None = None,
        is_active: bool | None = None,
        is_custom: bool | None = None,
        is_deletable: bool | None = None,
        task_type_guid: str | None = None,
        history_types: (
            list[ActWebApiModelsTaskTypesTaskTypesHistoryType | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict] | None
        ) = None,
        default_preferences: (
            ActWebApiModelsPreferencesTaskDefaultPreferences
            | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsTaskTypesTaskType, TaskTypesPost49D8Fca6ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            is_active: Value sent with the request.
            is_custom: Value sent with the request.
            is_deletable: Indicate that the task type can be deleted.
            task_type_guid: Value sent with the request.
            history_types: Value sent with the request.
            default_preferences: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/task-types"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[int | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[bool | None]("isActive", is_active),
                param[bool | None]("isCustom", is_custom),
                param[bool | None]("isDeletable", is_deletable),
                param[str | None]("taskTypeGuid", task_type_guid),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsTaskTypesTaskTypesHistoryType
                                | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict
                            )
                        ]
                        | None
                    )
                ]("historyTypes", history_types),
                param[
                    (
                        ActWebApiModelsPreferencesTaskDefaultPreferences
                        | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
                        | None
                    )
                ]("defaultPreferences", default_preferences),
            ),
            decoder=json_decoder[ActWebApiModelsTaskTypesTaskType],
            error_mapper=task_types_post49_d8_fca6_error_mapper,
            request_options=request_options,
        )

    def task_types_put_85_cd258_c(
        self,
        id_template: int,
        *,
        id_: int | None = None,
        name: str | None = None,
        description: str | None = None,
        is_active: bool | None = None,
        is_custom: bool | None = None,
        is_deletable: bool | None = None,
        task_type_guid: str | None = None,
        history_types: (
            list[ActWebApiModelsTaskTypesTaskTypesHistoryType | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict] | None
        ) = None,
        default_preferences: (
            ActWebApiModelsPreferencesTaskDefaultPreferences
            | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsTaskTypesTaskType, TaskTypesPut85Cd258CErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given custom task type.
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            is_active: Value sent with the request.
            is_custom: Value sent with the request.
            is_deletable: Indicate that the task type can be deleted.
            task_type_guid: Value sent with the request.
            history_types: Value sent with the request.
            default_preferences: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/task-types/{id}"),
            path_params=[param[int]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[int | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[bool | None]("isActive", is_active),
                param[bool | None]("isCustom", is_custom),
                param[bool | None]("isDeletable", is_deletable),
                param[str | None]("taskTypeGuid", task_type_guid),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsTaskTypesTaskTypesHistoryType
                                | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict
                            )
                        ]
                        | None
                    )
                ]("historyTypes", history_types),
                param[
                    (
                        ActWebApiModelsPreferencesTaskDefaultPreferences
                        | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
                        | None
                    )
                ]("defaultPreferences", default_preferences),
            ),
            decoder=json_decoder[ActWebApiModelsTaskTypesTaskType],
            error_mapper=task_types_put85_cd258_c_error_mapper,
            request_options=request_options,
        )


class AsyncTaskTypesWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def task_types_delete_aa10_e002(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TaskTypesDeleteAa10E002ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given custom task type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/task-types/{id}"),
            path_params=[param[int]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=task_types_delete_aa10_e002_error_mapper,
            request_options=request_options,
        )

    async def task_types_get_by_id_82_b0_e217(
        self, id_: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsTaskTypesTaskType, TaskTypesGetById82B0E217ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given task type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/task-types/{id}"),
            path_params=[param[int]("id", id_)],
            decoder=async_json_decoder[ActWebApiModelsTaskTypesTaskType],
            error_mapper=task_types_get_by_id82_b0_e217_error_mapper,
            request_options=request_options,
        )

    async def task_types_get_regarding_dropdown_list_9668_d3_e9(
        self, task_type_id: int, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem], TaskTypesGetRegardingDropdownList9668D3E9ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            task_type_id: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/task-types/{taskTypeId}/regarding-dropdown"),
            path_params=[param[int]("taskTypeId", task_type_id)],
            decoder=async_json_decoder[list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem]],
            error_mapper=task_types_get_regarding_dropdown_list9668_d3_e9_error_mapper,
            request_options=request_options,
        )

    async def task_types_get_ca70_dd31(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsTaskTypesTaskType], TaskTypesGetCa70Dd31ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/task-types"),
            decoder=async_json_decoder[list[ActWebApiModelsTaskTypesTaskType]],
            error_mapper=task_types_get_ca70_dd31_error_mapper,
            request_options=request_options,
        )

    async def task_types_patch_update_batch_of_activity_tasks_de61_ffcd(
        self,
        body: list[ActWebApiModelsTaskTypesTaskType | ActWebApiModelsTaskTypesTaskTypeDict],
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsTaskTypesTaskType], TaskTypesPatchUpdateBatchOfActivityTasksDe61FfcdErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            body: The list of custom task type.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/task-types/batch"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[ActWebApiModelsTaskTypesTaskType | ActWebApiModelsTaskTypesTaskTypeDict]](body),
            decoder=async_json_decoder[list[ActWebApiModelsTaskTypesTaskType]],
            error_mapper=task_types_patch_update_batch_of_activity_tasks_de61_ffcd_error_mapper,
            request_options=request_options,
        )

    async def task_types_patch_c3_e0417_b(
        self,
        id_template: int,
        *,
        id_: int | None = None,
        name: str | None = None,
        description: str | None = None,
        is_active: bool | None = None,
        is_custom: bool | None = None,
        is_deletable: bool | None = None,
        task_type_guid: str | None = None,
        history_types: (
            list[ActWebApiModelsTaskTypesTaskTypesHistoryType | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict] | None
        ) = None,
        default_preferences: (
            ActWebApiModelsPreferencesTaskDefaultPreferences
            | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsTaskTypesTaskType, TaskTypesPatchC3E0417BErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_template: The unique identifier (id) for a given custom task type.
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            is_active: Value sent with the request.
            is_custom: Value sent with the request.
            is_deletable: Indicate that the task type can be deleted.
            task_type_guid: Value sent with the request.
            history_types: Value sent with the request.
            default_preferences: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/task-types/{id}"),
            path_params=[param[int]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[int | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[bool | None]("isActive", is_active),
                param[bool | None]("isCustom", is_custom),
                param[bool | None]("isDeletable", is_deletable),
                param[str | None]("taskTypeGuid", task_type_guid),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsTaskTypesTaskTypesHistoryType
                                | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict
                            )
                        ]
                        | None
                    )
                ]("historyTypes", history_types),
                param[
                    (
                        ActWebApiModelsPreferencesTaskDefaultPreferences
                        | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
                        | None
                    )
                ]("defaultPreferences", default_preferences),
            ),
            decoder=async_json_decoder[ActWebApiModelsTaskTypesTaskType],
            error_mapper=task_types_patch_c3_e0417_b_error_mapper,
            request_options=request_options,
        )

    async def task_types_post_49_d8_fca6(
        self,
        *,
        id_: int | None = None,
        name: str | None = None,
        description: str | None = None,
        is_active: bool | None = None,
        is_custom: bool | None = None,
        is_deletable: bool | None = None,
        task_type_guid: str | None = None,
        history_types: (
            list[ActWebApiModelsTaskTypesTaskTypesHistoryType | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict] | None
        ) = None,
        default_preferences: (
            ActWebApiModelsPreferencesTaskDefaultPreferences
            | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsTaskTypesTaskType, TaskTypesPost49D8Fca6ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            is_active: Value sent with the request.
            is_custom: Value sent with the request.
            is_deletable: Indicate that the task type can be deleted.
            task_type_guid: Value sent with the request.
            history_types: Value sent with the request.
            default_preferences: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/task-types"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[int | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[bool | None]("isActive", is_active),
                param[bool | None]("isCustom", is_custom),
                param[bool | None]("isDeletable", is_deletable),
                param[str | None]("taskTypeGuid", task_type_guid),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsTaskTypesTaskTypesHistoryType
                                | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict
                            )
                        ]
                        | None
                    )
                ]("historyTypes", history_types),
                param[
                    (
                        ActWebApiModelsPreferencesTaskDefaultPreferences
                        | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
                        | None
                    )
                ]("defaultPreferences", default_preferences),
            ),
            decoder=async_json_decoder[ActWebApiModelsTaskTypesTaskType],
            error_mapper=task_types_post49_d8_fca6_error_mapper,
            request_options=request_options,
        )

    async def task_types_put_85_cd258_c(
        self,
        id_template: int,
        *,
        id_: int | None = None,
        name: str | None = None,
        description: str | None = None,
        is_active: bool | None = None,
        is_custom: bool | None = None,
        is_deletable: bool | None = None,
        task_type_guid: str | None = None,
        history_types: (
            list[ActWebApiModelsTaskTypesTaskTypesHistoryType | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict] | None
        ) = None,
        default_preferences: (
            ActWebApiModelsPreferencesTaskDefaultPreferences
            | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsTaskTypesTaskType, TaskTypesPut85Cd258CErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given custom task type.
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            is_active: Value sent with the request.
            is_custom: Value sent with the request.
            is_deletable: Indicate that the task type can be deleted.
            task_type_guid: Value sent with the request.
            history_types: Value sent with the request.
            default_preferences: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/task-types/{id}"),
            path_params=[param[int]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[int | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[bool | None]("isActive", is_active),
                param[bool | None]("isCustom", is_custom),
                param[bool | None]("isDeletable", is_deletable),
                param[str | None]("taskTypeGuid", task_type_guid),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsTaskTypesTaskTypesHistoryType
                                | ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict
                            )
                        ]
                        | None
                    )
                ]("historyTypes", history_types),
                param[
                    (
                        ActWebApiModelsPreferencesTaskDefaultPreferences
                        | ActWebApiModelsPreferencesTaskDefaultPreferencesDict
                        | None
                    )
                ]("defaultPreferences", default_preferences),
            ),
            decoder=async_json_decoder[ActWebApiModelsTaskTypesTaskType],
            error_mapper=task_types_put85_cd258_c_error_mapper,
            request_options=request_options,
        )
