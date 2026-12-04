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
from ..errors.webhooks_continue511537_a0_error import (
    WebhooksContinue511537A0ErrorBody,
    webhooks_continue511537_a0_error_mapper,
)
from ..errors.webhooks_delete649_f8293_error import (
    WebhooksDelete649F8293ErrorBody,
    webhooks_delete649_f8293_error_mapper,
)
from ..errors.webhooks_get3_f017_bc6_error import WebhooksGet3F017Bc6ErrorBody, webhooks_get3_f017_bc6_error_mapper
from ..errors.webhooks_get8857_fc56_error import WebhooksGet8857Fc56ErrorBody, webhooks_get8857_fc56_error_mapper
from ..errors.webhooks_patch_b8_c243_e8_error import (
    WebhooksPatchB8C243E8ErrorBody,
    webhooks_patch_b8_c243_e8_error_mapper,
)
from ..errors.webhooks_post_ee3_ccfa8_error import WebhooksPostEe3Ccfa8ErrorBody, webhooks_post_ee3_ccfa8_error_mapper
from ..errors.webhooks_put20_b03_a3_c_error import WebhooksPut20B03A3CErrorBody, webhooks_put20_b03_a3_c_error_mapper
from ..errors.webhooks_put_token_reset_c1_a718_d3_error import (
    WebhooksPutTokenResetC1A718D3ErrorBody,
    webhooks_put_token_reset_c1_a718_d3_error_mapper,
)
from ..errors.webhooks_suspend_a12_b132_d_error import (
    WebhooksSuspendA12B132DErrorBody,
    webhooks_suspend_a12_b132_d_error_mapper,
)
from ..models.act_web_api_models_web_hooks_registration_view_model import ActWebApiModelsWebHooksRegistrationViewModel
from ..models.enums.monitor import MonitorOrStr
from ..models.enums.trigger_event import TriggerEventOrStr
from ..server.server import Server


class WebhooksApi:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = WebhooksApiWithRawResponse(client, server)

    def webhooks_continue_511537_a0(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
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
        return unwrap(self._with_raw_response.webhooks_continue_511537_a0(id_, request_options=request_options))

    def webhooks_delete_649_f8293(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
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
        return unwrap(self._with_raw_response.webhooks_delete_649_f8293(id_, request_options=request_options))

    def webhooks_get_3_f017_bc6(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsWebHooksRegistrationViewModel]:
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
        return unwrap(self._with_raw_response.webhooks_get_3_f017_bc6(request_options=request_options))

    def webhooks_get_8857_fc56(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsWebHooksRegistrationViewModel:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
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
        return unwrap(self._with_raw_response.webhooks_get_8857_fc56(id_, request_options=request_options))

    def webhooks_patch_b8_c243_e8(
        self,
        id_: str,
        *,
        monitor: MonitorOrStr | None = None,
        trigger_event: TriggerEventOrStr | None = None,
        monitor_name: str | None = None,
        query_option: str | None = None,
        callback_url: str | None = None,
        callback_id: str | None = None,
        callback_token: str | None = None,
        cert_hash_string: str | None = None,
        description: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsWebHooksRegistrationViewModel:
        """Send a ``PATCH`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
            monitor: The entity the webhook will monitor.
            trigger_event: WebhookRequest action on the monitored table.
            monitor_name: The entity name the webhook will monitor (only need to set for custom tables.
            query_option: This defines a composite OData query options that can be used to perform query composition.
                Currently this only supports $filter, $orderby, $top, $skip, and $count
            callback_url: The callback url that the webhook will send the response.
            callback_id: Client defined unique identifier (id) for this webhook.
            callback_token: The callback client secret.
            cert_hash_string: The SHA1 hash value for the X.509v3 certificate as a hexadecimal string to verify https
                calls to callback URL.
            description: A brief description of why this webhook is being created.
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
            self._with_raw_response.webhooks_patch_b8_c243_e8(
                id_,
                monitor=monitor,
                trigger_event=trigger_event,
                monitor_name=monitor_name,
                query_option=query_option,
                callback_url=callback_url,
                callback_id=callback_id,
                callback_token=callback_token,
                cert_hash_string=cert_hash_string,
                description=description,
                request_options=request_options,
            ),
        )

    def webhooks_post_ee3_ccfa8(
        self,
        *,
        monitor: MonitorOrStr | None = None,
        trigger_event: TriggerEventOrStr | None = None,
        monitor_name: str | None = None,
        query_option: str | None = None,
        callback_url: str | None = None,
        callback_id: str | None = None,
        callback_token: str | None = None,
        cert_hash_string: str | None = None,
        description: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsWebHooksRegistrationViewModel:
        """Send a ``POST`` request.

        Args:
            monitor: The entity the webhook will monitor.
            trigger_event: WebhookRequest action on the monitored table.
            monitor_name: The entity name the webhook will monitor (only need to set for custom tables.
            query_option: This defines a composite OData query options that can be used to perform query composition.
                Currently this only supports $filter, $orderby, $top, $skip, and $count
            callback_url: The callback url that the webhook will send the response.
            callback_id: Client defined unique identifier (id) for this webhook.
            callback_token: The callback client secret.
            cert_hash_string: The SHA1 hash value for the X.509v3 certificate as a hexadecimal string to verify https
                calls to callback URL.
            description: A brief description of why this webhook is being created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created indicates that the request resulted in a new resource created before the response was sent.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.webhooks_post_ee3_ccfa8(
                monitor=monitor,
                trigger_event=trigger_event,
                monitor_name=monitor_name,
                query_option=query_option,
                callback_url=callback_url,
                callback_id=callback_id,
                callback_token=callback_token,
                cert_hash_string=cert_hash_string,
                description=description,
                request_options=request_options,
            ),
        )

    def webhooks_put_token_reset_c1_a718_d3(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsWebHooksRegistrationViewModel:
        """Send a ``PUT`` request.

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
        return unwrap(self._with_raw_response.webhooks_put_token_reset_c1_a718_d3(request_options=request_options))

    def webhooks_put_20_b03_a3_c(
        self,
        id_: str,
        *,
        monitor: MonitorOrStr | None = None,
        trigger_event: TriggerEventOrStr | None = None,
        monitor_name: str | None = None,
        query_option: str | None = None,
        callback_url: str | None = None,
        callback_id: str | None = None,
        callback_token: str | None = None,
        cert_hash_string: str | None = None,
        description: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsWebHooksRegistrationViewModel:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
            monitor: The entity the webhook will monitor.
            trigger_event: WebhookRequest action on the monitored table.
            monitor_name: The entity name the webhook will monitor (only need to set for custom tables.
            query_option: This defines a composite OData query options that can be used to perform query composition.
                Currently this only supports $filter, $orderby, $top, $skip, and $count
            callback_url: The callback url that the webhook will send the response.
            callback_id: Client defined unique identifier (id) for this webhook.
            callback_token: The callback client secret.
            cert_hash_string: The SHA1 hash value for the X.509v3 certificate as a hexadecimal string to verify https
                calls to callback URL.
            description: A brief description of why this webhook is being created.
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
            self._with_raw_response.webhooks_put_20_b03_a3_c(
                id_,
                monitor=monitor,
                trigger_event=trigger_event,
                monitor_name=monitor_name,
                query_option=query_option,
                callback_url=callback_url,
                callback_id=callback_id,
                callback_token=callback_token,
                cert_hash_string=cert_hash_string,
                description=description,
                request_options=request_options,
            ),
        )

    def webhooks_suspend_a12_b132_d(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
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
        return unwrap(self._with_raw_response.webhooks_suspend_a12_b132_d(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> WebhooksApiWithRawResponse:
        return self._with_raw_response


class AsyncWebhooksApi:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncWebhooksApiWithRawResponse(client, server)

    async def webhooks_continue_511537_a0(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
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
        return unwrap(await self._with_raw_response.webhooks_continue_511537_a0(id_, request_options=request_options))

    async def webhooks_delete_649_f8293(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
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
        return unwrap(await self._with_raw_response.webhooks_delete_649_f8293(id_, request_options=request_options))

    async def webhooks_get_3_f017_bc6(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsWebHooksRegistrationViewModel]:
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
        return unwrap(await self._with_raw_response.webhooks_get_3_f017_bc6(request_options=request_options))

    async def webhooks_get_8857_fc56(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsWebHooksRegistrationViewModel:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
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
        return unwrap(await self._with_raw_response.webhooks_get_8857_fc56(id_, request_options=request_options))

    async def webhooks_patch_b8_c243_e8(
        self,
        id_: str,
        *,
        monitor: MonitorOrStr | None = None,
        trigger_event: TriggerEventOrStr | None = None,
        monitor_name: str | None = None,
        query_option: str | None = None,
        callback_url: str | None = None,
        callback_id: str | None = None,
        callback_token: str | None = None,
        cert_hash_string: str | None = None,
        description: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsWebHooksRegistrationViewModel:
        """Send a ``PATCH`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
            monitor: The entity the webhook will monitor.
            trigger_event: WebhookRequest action on the monitored table.
            monitor_name: The entity name the webhook will monitor (only need to set for custom tables.
            query_option: This defines a composite OData query options that can be used to perform query composition.
                Currently this only supports $filter, $orderby, $top, $skip, and $count
            callback_url: The callback url that the webhook will send the response.
            callback_id: Client defined unique identifier (id) for this webhook.
            callback_token: The callback client secret.
            cert_hash_string: The SHA1 hash value for the X.509v3 certificate as a hexadecimal string to verify https
                calls to callback URL.
            description: A brief description of why this webhook is being created.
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
            await self._with_raw_response.webhooks_patch_b8_c243_e8(
                id_,
                monitor=monitor,
                trigger_event=trigger_event,
                monitor_name=monitor_name,
                query_option=query_option,
                callback_url=callback_url,
                callback_id=callback_id,
                callback_token=callback_token,
                cert_hash_string=cert_hash_string,
                description=description,
                request_options=request_options,
            ),
        )

    async def webhooks_post_ee3_ccfa8(
        self,
        *,
        monitor: MonitorOrStr | None = None,
        trigger_event: TriggerEventOrStr | None = None,
        monitor_name: str | None = None,
        query_option: str | None = None,
        callback_url: str | None = None,
        callback_id: str | None = None,
        callback_token: str | None = None,
        cert_hash_string: str | None = None,
        description: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsWebHooksRegistrationViewModel:
        """Send a ``POST`` request.

        Args:
            monitor: The entity the webhook will monitor.
            trigger_event: WebhookRequest action on the monitored table.
            monitor_name: The entity name the webhook will monitor (only need to set for custom tables.
            query_option: This defines a composite OData query options that can be used to perform query composition.
                Currently this only supports $filter, $orderby, $top, $skip, and $count
            callback_url: The callback url that the webhook will send the response.
            callback_id: Client defined unique identifier (id) for this webhook.
            callback_token: The callback client secret.
            cert_hash_string: The SHA1 hash value for the X.509v3 certificate as a hexadecimal string to verify https
                calls to callback URL.
            description: A brief description of why this webhook is being created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created indicates that the request resulted in a new resource created before the response was sent.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.webhooks_post_ee3_ccfa8(
                monitor=monitor,
                trigger_event=trigger_event,
                monitor_name=monitor_name,
                query_option=query_option,
                callback_url=callback_url,
                callback_id=callback_id,
                callback_token=callback_token,
                cert_hash_string=cert_hash_string,
                description=description,
                request_options=request_options,
            ),
        )

    async def webhooks_put_token_reset_c1_a718_d3(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsWebHooksRegistrationViewModel:
        """Send a ``PUT`` request.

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
            await self._with_raw_response.webhooks_put_token_reset_c1_a718_d3(request_options=request_options)
        )

    async def webhooks_put_20_b03_a3_c(
        self,
        id_: str,
        *,
        monitor: MonitorOrStr | None = None,
        trigger_event: TriggerEventOrStr | None = None,
        monitor_name: str | None = None,
        query_option: str | None = None,
        callback_url: str | None = None,
        callback_id: str | None = None,
        callback_token: str | None = None,
        cert_hash_string: str | None = None,
        description: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsWebHooksRegistrationViewModel:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
            monitor: The entity the webhook will monitor.
            trigger_event: WebhookRequest action on the monitored table.
            monitor_name: The entity name the webhook will monitor (only need to set for custom tables.
            query_option: This defines a composite OData query options that can be used to perform query composition.
                Currently this only supports $filter, $orderby, $top, $skip, and $count
            callback_url: The callback url that the webhook will send the response.
            callback_id: Client defined unique identifier (id) for this webhook.
            callback_token: The callback client secret.
            cert_hash_string: The SHA1 hash value for the X.509v3 certificate as a hexadecimal string to verify https
                calls to callback URL.
            description: A brief description of why this webhook is being created.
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
            await self._with_raw_response.webhooks_put_20_b03_a3_c(
                id_,
                monitor=monitor,
                trigger_event=trigger_event,
                monitor_name=monitor_name,
                query_option=query_option,
                callback_url=callback_url,
                callback_id=callback_id,
                callback_token=callback_token,
                cert_hash_string=cert_hash_string,
                description=description,
                request_options=request_options,
            ),
        )

    async def webhooks_suspend_a12_b132_d(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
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
        return unwrap(await self._with_raw_response.webhooks_suspend_a12_b132_d(id_, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncWebhooksApiWithRawResponse:
        return self._with_raw_response


class WebhooksApiWithRawResponse(BaseRawResponse[RawClient, Server]):
    def webhooks_continue_511537_a0(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], WebhooksContinue511537A0ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/webhooks/{id}/continue"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=webhooks_continue511537_a0_error_mapper,
            request_options=request_options,
        )

    def webhooks_delete_649_f8293(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], WebhooksDelete649F8293ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/webhooks/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=webhooks_delete649_f8293_error_mapper,
            request_options=request_options,
        )

    def webhooks_get_3_f017_bc6(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsWebHooksRegistrationViewModel], WebhooksGet3F017Bc6ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/webhooks"),
            decoder=json_decoder[list[ActWebApiModelsWebHooksRegistrationViewModel]],
            error_mapper=webhooks_get3_f017_bc6_error_mapper,
            request_options=request_options,
        )

    def webhooks_get_8857_fc56(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsWebHooksRegistrationViewModel, WebhooksGet8857Fc56ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/webhooks/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[ActWebApiModelsWebHooksRegistrationViewModel],
            error_mapper=webhooks_get8857_fc56_error_mapper,
            request_options=request_options,
        )

    def webhooks_patch_b8_c243_e8(
        self,
        id_: str,
        *,
        monitor: MonitorOrStr | None = None,
        trigger_event: TriggerEventOrStr | None = None,
        monitor_name: str | None = None,
        query_option: str | None = None,
        callback_url: str | None = None,
        callback_id: str | None = None,
        callback_token: str | None = None,
        cert_hash_string: str | None = None,
        description: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsWebHooksRegistrationViewModel, WebhooksPatchB8C243E8ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
            monitor: The entity the webhook will monitor.
            trigger_event: WebhookRequest action on the monitored table.
            monitor_name: The entity name the webhook will monitor (only need to set for custom tables.
            query_option: This defines a composite OData query options that can be used to perform query composition.
                Currently this only supports $filter, $orderby, $top, $skip, and $count
            callback_url: The callback url that the webhook will send the response.
            callback_id: Client defined unique identifier (id) for this webhook.
            callback_token: The callback client secret.
            cert_hash_string: The SHA1 hash value for the X.509v3 certificate as a hexadecimal string to verify https
                calls to callback URL.
            description: A brief description of why this webhook is being created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/webhooks/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[MonitorOrStr | None]("monitor", monitor),
                param[TriggerEventOrStr | None]("triggerEvent", trigger_event),
                param[str | None]("monitorName", monitor_name),
                param[str | None]("queryOption", query_option),
                param[str | None]("callbackUrl", callback_url),
                param[str | None]("callbackId", callback_id),
                param[str | None]("callbackToken", callback_token),
                param[str | None]("certHashString", cert_hash_string),
                param[str | None]("description", description),
            ),
            decoder=json_decoder[ActWebApiModelsWebHooksRegistrationViewModel],
            error_mapper=webhooks_patch_b8_c243_e8_error_mapper,
            request_options=request_options,
        )

    def webhooks_post_ee3_ccfa8(
        self,
        *,
        monitor: MonitorOrStr | None = None,
        trigger_event: TriggerEventOrStr | None = None,
        monitor_name: str | None = None,
        query_option: str | None = None,
        callback_url: str | None = None,
        callback_id: str | None = None,
        callback_token: str | None = None,
        cert_hash_string: str | None = None,
        description: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsWebHooksRegistrationViewModel, WebhooksPostEe3Ccfa8ErrorBody]:
        """Send a ``POST`` request.

        Args:
            monitor: The entity the webhook will monitor.
            trigger_event: WebhookRequest action on the monitored table.
            monitor_name: The entity name the webhook will monitor (only need to set for custom tables.
            query_option: This defines a composite OData query options that can be used to perform query composition.
                Currently this only supports $filter, $orderby, $top, $skip, and $count
            callback_url: The callback url that the webhook will send the response.
            callback_id: Client defined unique identifier (id) for this webhook.
            callback_token: The callback client secret.
            cert_hash_string: The SHA1 hash value for the X.509v3 certificate as a hexadecimal string to verify https
                calls to callback URL.
            description: A brief description of why this webhook is being created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/webhooks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[MonitorOrStr | None]("monitor", monitor),
                param[TriggerEventOrStr | None]("triggerEvent", trigger_event),
                param[str | None]("monitorName", monitor_name),
                param[str | None]("queryOption", query_option),
                param[str | None]("callbackUrl", callback_url),
                param[str | None]("callbackId", callback_id),
                param[str | None]("callbackToken", callback_token),
                param[str | None]("certHashString", cert_hash_string),
                param[str | None]("description", description),
            ),
            decoder=json_decoder[ActWebApiModelsWebHooksRegistrationViewModel],
            error_mapper=webhooks_post_ee3_ccfa8_error_mapper,
            request_options=request_options,
        )

    def webhooks_put_token_reset_c1_a718_d3(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsWebHooksRegistrationViewModel, WebhooksPutTokenResetC1A718D3ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/webhooks/reset-token"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[ActWebApiModelsWebHooksRegistrationViewModel],
            error_mapper=webhooks_put_token_reset_c1_a718_d3_error_mapper,
            request_options=request_options,
        )

    def webhooks_put_20_b03_a3_c(
        self,
        id_: str,
        *,
        monitor: MonitorOrStr | None = None,
        trigger_event: TriggerEventOrStr | None = None,
        monitor_name: str | None = None,
        query_option: str | None = None,
        callback_url: str | None = None,
        callback_id: str | None = None,
        callback_token: str | None = None,
        cert_hash_string: str | None = None,
        description: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsWebHooksRegistrationViewModel, WebhooksPut20B03A3CErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
            monitor: The entity the webhook will monitor.
            trigger_event: WebhookRequest action on the monitored table.
            monitor_name: The entity name the webhook will monitor (only need to set for custom tables.
            query_option: This defines a composite OData query options that can be used to perform query composition.
                Currently this only supports $filter, $orderby, $top, $skip, and $count
            callback_url: The callback url that the webhook will send the response.
            callback_id: Client defined unique identifier (id) for this webhook.
            callback_token: The callback client secret.
            cert_hash_string: The SHA1 hash value for the X.509v3 certificate as a hexadecimal string to verify https
                calls to callback URL.
            description: A brief description of why this webhook is being created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/webhooks/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[MonitorOrStr | None]("monitor", monitor),
                param[TriggerEventOrStr | None]("triggerEvent", trigger_event),
                param[str | None]("monitorName", monitor_name),
                param[str | None]("queryOption", query_option),
                param[str | None]("callbackUrl", callback_url),
                param[str | None]("callbackId", callback_id),
                param[str | None]("callbackToken", callback_token),
                param[str | None]("certHashString", cert_hash_string),
                param[str | None]("description", description),
            ),
            decoder=json_decoder[ActWebApiModelsWebHooksRegistrationViewModel],
            error_mapper=webhooks_put20_b03_a3_c_error_mapper,
            request_options=request_options,
        )

    def webhooks_suspend_a12_b132_d(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], WebhooksSuspendA12B132DErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/webhooks/{id}/suspend"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=webhooks_suspend_a12_b132_d_error_mapper,
            request_options=request_options,
        )


class AsyncWebhooksApiWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def webhooks_continue_511537_a0(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], WebhooksContinue511537A0ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/webhooks/{id}/continue"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=webhooks_continue511537_a0_error_mapper,
            request_options=request_options,
        )

    async def webhooks_delete_649_f8293(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], WebhooksDelete649F8293ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/webhooks/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=webhooks_delete649_f8293_error_mapper,
            request_options=request_options,
        )

    async def webhooks_get_3_f017_bc6(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsWebHooksRegistrationViewModel], WebhooksGet3F017Bc6ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/webhooks"),
            decoder=async_json_decoder[list[ActWebApiModelsWebHooksRegistrationViewModel]],
            error_mapper=webhooks_get3_f017_bc6_error_mapper,
            request_options=request_options,
        )

    async def webhooks_get_8857_fc56(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsWebHooksRegistrationViewModel, WebhooksGet8857Fc56ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/webhooks/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[ActWebApiModelsWebHooksRegistrationViewModel],
            error_mapper=webhooks_get8857_fc56_error_mapper,
            request_options=request_options,
        )

    async def webhooks_patch_b8_c243_e8(
        self,
        id_: str,
        *,
        monitor: MonitorOrStr | None = None,
        trigger_event: TriggerEventOrStr | None = None,
        monitor_name: str | None = None,
        query_option: str | None = None,
        callback_url: str | None = None,
        callback_id: str | None = None,
        callback_token: str | None = None,
        cert_hash_string: str | None = None,
        description: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsWebHooksRegistrationViewModel, WebhooksPatchB8C243E8ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
            monitor: The entity the webhook will monitor.
            trigger_event: WebhookRequest action on the monitored table.
            monitor_name: The entity name the webhook will monitor (only need to set for custom tables.
            query_option: This defines a composite OData query options that can be used to perform query composition.
                Currently this only supports $filter, $orderby, $top, $skip, and $count
            callback_url: The callback url that the webhook will send the response.
            callback_id: Client defined unique identifier (id) for this webhook.
            callback_token: The callback client secret.
            cert_hash_string: The SHA1 hash value for the X.509v3 certificate as a hexadecimal string to verify https
                calls to callback URL.
            description: A brief description of why this webhook is being created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/webhooks/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[MonitorOrStr | None]("monitor", monitor),
                param[TriggerEventOrStr | None]("triggerEvent", trigger_event),
                param[str | None]("monitorName", monitor_name),
                param[str | None]("queryOption", query_option),
                param[str | None]("callbackUrl", callback_url),
                param[str | None]("callbackId", callback_id),
                param[str | None]("callbackToken", callback_token),
                param[str | None]("certHashString", cert_hash_string),
                param[str | None]("description", description),
            ),
            decoder=async_json_decoder[ActWebApiModelsWebHooksRegistrationViewModel],
            error_mapper=webhooks_patch_b8_c243_e8_error_mapper,
            request_options=request_options,
        )

    async def webhooks_post_ee3_ccfa8(
        self,
        *,
        monitor: MonitorOrStr | None = None,
        trigger_event: TriggerEventOrStr | None = None,
        monitor_name: str | None = None,
        query_option: str | None = None,
        callback_url: str | None = None,
        callback_id: str | None = None,
        callback_token: str | None = None,
        cert_hash_string: str | None = None,
        description: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsWebHooksRegistrationViewModel, WebhooksPostEe3Ccfa8ErrorBody]:
        """Send a ``POST`` request.

        Args:
            monitor: The entity the webhook will monitor.
            trigger_event: WebhookRequest action on the monitored table.
            monitor_name: The entity name the webhook will monitor (only need to set for custom tables.
            query_option: This defines a composite OData query options that can be used to perform query composition.
                Currently this only supports $filter, $orderby, $top, $skip, and $count
            callback_url: The callback url that the webhook will send the response.
            callback_id: Client defined unique identifier (id) for this webhook.
            callback_token: The callback client secret.
            cert_hash_string: The SHA1 hash value for the X.509v3 certificate as a hexadecimal string to verify https
                calls to callback URL.
            description: A brief description of why this webhook is being created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/webhooks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[MonitorOrStr | None]("monitor", monitor),
                param[TriggerEventOrStr | None]("triggerEvent", trigger_event),
                param[str | None]("monitorName", monitor_name),
                param[str | None]("queryOption", query_option),
                param[str | None]("callbackUrl", callback_url),
                param[str | None]("callbackId", callback_id),
                param[str | None]("callbackToken", callback_token),
                param[str | None]("certHashString", cert_hash_string),
                param[str | None]("description", description),
            ),
            decoder=async_json_decoder[ActWebApiModelsWebHooksRegistrationViewModel],
            error_mapper=webhooks_post_ee3_ccfa8_error_mapper,
            request_options=request_options,
        )

    async def webhooks_put_token_reset_c1_a718_d3(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsWebHooksRegistrationViewModel, WebhooksPutTokenResetC1A718D3ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/webhooks/reset-token"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[ActWebApiModelsWebHooksRegistrationViewModel],
            error_mapper=webhooks_put_token_reset_c1_a718_d3_error_mapper,
            request_options=request_options,
        )

    async def webhooks_put_20_b03_a3_c(
        self,
        id_: str,
        *,
        monitor: MonitorOrStr | None = None,
        trigger_event: TriggerEventOrStr | None = None,
        monitor_name: str | None = None,
        query_option: str | None = None,
        callback_url: str | None = None,
        callback_id: str | None = None,
        callback_token: str | None = None,
        cert_hash_string: str | None = None,
        description: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsWebHooksRegistrationViewModel, WebhooksPut20B03A3CErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
            monitor: The entity the webhook will monitor.
            trigger_event: WebhookRequest action on the monitored table.
            monitor_name: The entity name the webhook will monitor (only need to set for custom tables.
            query_option: This defines a composite OData query options that can be used to perform query composition.
                Currently this only supports $filter, $orderby, $top, $skip, and $count
            callback_url: The callback url that the webhook will send the response.
            callback_id: Client defined unique identifier (id) for this webhook.
            callback_token: The callback client secret.
            cert_hash_string: The SHA1 hash value for the X.509v3 certificate as a hexadecimal string to verify https
                calls to callback URL.
            description: A brief description of why this webhook is being created.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/webhooks/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[MonitorOrStr | None]("monitor", monitor),
                param[TriggerEventOrStr | None]("triggerEvent", trigger_event),
                param[str | None]("monitorName", monitor_name),
                param[str | None]("queryOption", query_option),
                param[str | None]("callbackUrl", callback_url),
                param[str | None]("callbackId", callback_id),
                param[str | None]("callbackToken", callback_token),
                param[str | None]("certHashString", cert_hash_string),
                param[str | None]("description", description),
            ),
            decoder=async_json_decoder[ActWebApiModelsWebHooksRegistrationViewModel],
            error_mapper=webhooks_put20_b03_a3_c_error_mapper,
            request_options=request_options,
        )

    async def webhooks_suspend_a12_b132_d(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], WebhooksSuspendA12B132DErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given webhook.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/webhooks/{id}/suspend"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=webhooks_suspend_a12_b132_d_error_mapper,
            request_options=request_options,
        )
