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
from ..errors.marketing_automations_get_campaign29_de6_bdc_error import (
    MarketingAutomationsGetCampaign29De6BdcErrorBody,
    marketing_automations_get_campaign29_de6_bdc_error_mapper,
)
from ..errors.marketing_automations_get_campaign_results2_dd93_c76_error import (
    MarketingAutomationsGetCampaignResults2Dd93C76ErrorBody,
    marketing_automations_get_campaign_results2_dd93_c76_error_mapper,
)
from ..errors.marketing_automations_post_email60_dbc5_d7_error import (
    MarketingAutomationsPostEmail60Dbc5D7ErrorBody,
    marketing_automations_post_email60_dbc5_d7_error_mapper,
)
from ..models.act_web_api_models_marketing_automation_campaign import ActWebApiModelsMarketingAutomationCampaign
from ..models.act_web_api_models_marketing_automation_campaign_result import (
    ActWebApiModelsMarketingAutomationCampaignResult,
)
from ..models.act_web_api_models_marketing_automation_marketing_automation_email import (
    ActWebApiModelsMarketingAutomationMarketingAutomationEmail,
)
from ..server.server import Server


class MarketingAutomations:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = MarketingAutomationsWithRawResponse(client, server)

    def marketing_automations_get_campaign_results_2_dd93_c76(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMarketingAutomationCampaignResult]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.marketing_automations_get_campaign_results_2_dd93_c76(
                id_, request_options=request_options
            ),
        )

    def marketing_automations_get_campaign_29_de6_bdc(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMarketingAutomationCampaign]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.marketing_automations_get_campaign_29_de6_bdc(id_, request_options=request_options)
        )

    def marketing_automations_post_email_60_dbc5_d7(
        self,
        email_id: str,
        campaign_id: str,
        campaign_name: str,
        *,
        id_: str | None = None,
        contacts: list[str] | None = None,
        receiver_email: str | None = None,
        sender_email: str | None = None,
        send_date: RFC3339DateTime | None = None,
        subject: str | None = None,
        url: str | None = None,
        jump_url: str | None = None,
        clicks: bool | None = None,
        click_date: RFC3339DateTime | None = None,
        opens: bool | None = None,
        open_date: RFC3339DateTime | None = None,
        bounced: bool | None = None,
        unsubscribed: bool | None = None,
        complained: bool | None = None,
        is_private: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsMarketingAutomationMarketingAutomationEmail:
        """Send a ``POST`` request.

        Args:
            email_id: The unique identifier (id) for this email.
            campaign_id: The unique identifier (id) for this campaign.
            campaign_name: The friendly name of the campaign.
            id_: Unique identifier.
            contacts: Value sent with the request.
            receiver_email: Value sent with the request.
            sender_email: Value sent with the request.
            send_date: Value sent with the request.
            subject: Value sent with the request.
            url: Value sent with the request.
            jump_url: Value sent with the request.
            clicks: Value sent with the request.
            click_date: Value sent with the request.
            opens: Value sent with the request.
            open_date: Value sent with the request.
            bounced: When an email message cannot be delivered to an email address
            unsubscribed: Cancel from an electronic mailing list.
            complained: A statement that a situation is unsatisfactory or unacceptable
            is_private: Value sent with the request.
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
            self._with_raw_response.marketing_automations_post_email_60_dbc5_d7(
                email_id,
                campaign_id,
                campaign_name,
                id_=id_,
                contacts=contacts,
                receiver_email=receiver_email,
                sender_email=sender_email,
                send_date=send_date,
                subject=subject,
                url=url,
                jump_url=jump_url,
                clicks=clicks,
                click_date=click_date,
                opens=opens,
                open_date=open_date,
                bounced=bounced,
                unsubscribed=unsubscribed,
                complained=complained,
                is_private=is_private,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> MarketingAutomationsWithRawResponse:
        return self._with_raw_response


class AsyncMarketingAutomations:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncMarketingAutomationsWithRawResponse(client, server)

    async def marketing_automations_get_campaign_results_2_dd93_c76(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMarketingAutomationCampaignResult]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.marketing_automations_get_campaign_results_2_dd93_c76(
                id_, request_options=request_options
            ),
        )

    async def marketing_automations_get_campaign_29_de6_bdc(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMarketingAutomationCampaign]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.marketing_automations_get_campaign_29_de6_bdc(
                id_, request_options=request_options
            ),
        )

    async def marketing_automations_post_email_60_dbc5_d7(
        self,
        email_id: str,
        campaign_id: str,
        campaign_name: str,
        *,
        id_: str | None = None,
        contacts: list[str] | None = None,
        receiver_email: str | None = None,
        sender_email: str | None = None,
        send_date: RFC3339DateTime | None = None,
        subject: str | None = None,
        url: str | None = None,
        jump_url: str | None = None,
        clicks: bool | None = None,
        click_date: RFC3339DateTime | None = None,
        opens: bool | None = None,
        open_date: RFC3339DateTime | None = None,
        bounced: bool | None = None,
        unsubscribed: bool | None = None,
        complained: bool | None = None,
        is_private: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsMarketingAutomationMarketingAutomationEmail:
        """Send a ``POST`` request.

        Args:
            email_id: The unique identifier (id) for this email.
            campaign_id: The unique identifier (id) for this campaign.
            campaign_name: The friendly name of the campaign.
            id_: Unique identifier.
            contacts: Value sent with the request.
            receiver_email: Value sent with the request.
            sender_email: Value sent with the request.
            send_date: Value sent with the request.
            subject: Value sent with the request.
            url: Value sent with the request.
            jump_url: Value sent with the request.
            clicks: Value sent with the request.
            click_date: Value sent with the request.
            opens: Value sent with the request.
            open_date: Value sent with the request.
            bounced: When an email message cannot be delivered to an email address
            unsubscribed: Cancel from an electronic mailing list.
            complained: A statement that a situation is unsatisfactory or unacceptable
            is_private: Value sent with the request.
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
            await self._with_raw_response.marketing_automations_post_email_60_dbc5_d7(
                email_id,
                campaign_id,
                campaign_name,
                id_=id_,
                contacts=contacts,
                receiver_email=receiver_email,
                sender_email=sender_email,
                send_date=send_date,
                subject=subject,
                url=url,
                jump_url=jump_url,
                clicks=clicks,
                click_date=click_date,
                opens=opens,
                open_date=open_date,
                bounced=bounced,
                unsubscribed=unsubscribed,
                complained=complained,
                is_private=is_private,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMarketingAutomationsWithRawResponse:
        return self._with_raw_response


class MarketingAutomationsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def marketing_automations_get_campaign_results_2_dd93_c76(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMarketingAutomationCampaignResult], MarketingAutomationsGetCampaignResults2Dd93C76ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{id}/campaign-results"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[list[ActWebApiModelsMarketingAutomationCampaignResult]],
            error_mapper=marketing_automations_get_campaign_results2_dd93_c76_error_mapper,
            request_options=request_options,
        )

    def marketing_automations_get_campaign_29_de6_bdc(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsMarketingAutomationCampaign], MarketingAutomationsGetCampaign29De6BdcErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{id}/campaigns"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[list[ActWebApiModelsMarketingAutomationCampaign]],
            error_mapper=marketing_automations_get_campaign29_de6_bdc_error_mapper,
            request_options=request_options,
        )

    def marketing_automations_post_email_60_dbc5_d7(
        self,
        email_id: str,
        campaign_id: str,
        campaign_name: str,
        *,
        id_: str | None = None,
        contacts: list[str] | None = None,
        receiver_email: str | None = None,
        sender_email: str | None = None,
        send_date: RFC3339DateTime | None = None,
        subject: str | None = None,
        url: str | None = None,
        jump_url: str | None = None,
        clicks: bool | None = None,
        click_date: RFC3339DateTime | None = None,
        opens: bool | None = None,
        open_date: RFC3339DateTime | None = None,
        bounced: bool | None = None,
        unsubscribed: bool | None = None,
        complained: bool | None = None,
        is_private: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsMarketingAutomationMarketingAutomationEmail, MarketingAutomationsPostEmail60Dbc5D7ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            email_id: The unique identifier (id) for this email.
            campaign_id: The unique identifier (id) for this campaign.
            campaign_name: The friendly name of the campaign.
            id_: Unique identifier.
            contacts: Value sent with the request.
            receiver_email: Value sent with the request.
            sender_email: Value sent with the request.
            send_date: Value sent with the request.
            subject: Value sent with the request.
            url: Value sent with the request.
            jump_url: Value sent with the request.
            clicks: Value sent with the request.
            click_date: Value sent with the request.
            opens: Value sent with the request.
            open_date: Value sent with the request.
            bounced: When an email message cannot be delivered to an email address
            unsubscribed: Cancel from an electronic mailing list.
            complained: A statement that a situation is unsatisfactory or unacceptable
            is_private: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/MarketingAutomations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str]("emailId", email_id),
                param[str]("campaignId", campaign_id),
                param[str]("campaignName", campaign_name),
                param[str | None]("id", id_),
                param[list[str] | None]("contacts", contacts),
                param[str | None]("receiverEmail", receiver_email),
                param[str | None]("senderEmail", sender_email),
                param[RFC3339DateTime | None]("sendDate", send_date),
                param[str | None]("subject", subject),
                param[str | None]("url", url),
                param[str | None]("jumpUrl", jump_url),
                param[bool | None]("clicks", clicks),
                param[RFC3339DateTime | None]("clickDate", click_date),
                param[bool | None]("opens", opens),
                param[RFC3339DateTime | None]("openDate", open_date),
                param[bool | None]("bounced", bounced),
                param[bool | None]("unsubscribed", unsubscribed),
                param[bool | None]("complained", complained),
                param[bool | None]("isPrivate", is_private),
            ),
            decoder=json_decoder[ActWebApiModelsMarketingAutomationMarketingAutomationEmail],
            error_mapper=marketing_automations_post_email60_dbc5_d7_error_mapper,
            request_options=request_options,
        )


class AsyncMarketingAutomationsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def marketing_automations_get_campaign_results_2_dd93_c76(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMarketingAutomationCampaignResult], MarketingAutomationsGetCampaignResults2Dd93C76ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{id}/campaign-results"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[list[ActWebApiModelsMarketingAutomationCampaignResult]],
            error_mapper=marketing_automations_get_campaign_results2_dd93_c76_error_mapper,
            request_options=request_options,
        )

    async def marketing_automations_get_campaign_29_de6_bdc(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsMarketingAutomationCampaign], MarketingAutomationsGetCampaign29De6BdcErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{id}/campaigns"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[list[ActWebApiModelsMarketingAutomationCampaign]],
            error_mapper=marketing_automations_get_campaign29_de6_bdc_error_mapper,
            request_options=request_options,
        )

    async def marketing_automations_post_email_60_dbc5_d7(
        self,
        email_id: str,
        campaign_id: str,
        campaign_name: str,
        *,
        id_: str | None = None,
        contacts: list[str] | None = None,
        receiver_email: str | None = None,
        sender_email: str | None = None,
        send_date: RFC3339DateTime | None = None,
        subject: str | None = None,
        url: str | None = None,
        jump_url: str | None = None,
        clicks: bool | None = None,
        click_date: RFC3339DateTime | None = None,
        opens: bool | None = None,
        open_date: RFC3339DateTime | None = None,
        bounced: bool | None = None,
        unsubscribed: bool | None = None,
        complained: bool | None = None,
        is_private: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsMarketingAutomationMarketingAutomationEmail, MarketingAutomationsPostEmail60Dbc5D7ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            email_id: The unique identifier (id) for this email.
            campaign_id: The unique identifier (id) for this campaign.
            campaign_name: The friendly name of the campaign.
            id_: Unique identifier.
            contacts: Value sent with the request.
            receiver_email: Value sent with the request.
            sender_email: Value sent with the request.
            send_date: Value sent with the request.
            subject: Value sent with the request.
            url: Value sent with the request.
            jump_url: Value sent with the request.
            clicks: Value sent with the request.
            click_date: Value sent with the request.
            opens: Value sent with the request.
            open_date: Value sent with the request.
            bounced: When an email message cannot be delivered to an email address
            unsubscribed: Cancel from an electronic mailing list.
            complained: A statement that a situation is unsatisfactory or unacceptable
            is_private: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/MarketingAutomations"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str]("emailId", email_id),
                param[str]("campaignId", campaign_id),
                param[str]("campaignName", campaign_name),
                param[str | None]("id", id_),
                param[list[str] | None]("contacts", contacts),
                param[str | None]("receiverEmail", receiver_email),
                param[str | None]("senderEmail", sender_email),
                param[RFC3339DateTime | None]("sendDate", send_date),
                param[str | None]("subject", subject),
                param[str | None]("url", url),
                param[str | None]("jumpUrl", jump_url),
                param[bool | None]("clicks", clicks),
                param[RFC3339DateTime | None]("clickDate", click_date),
                param[bool | None]("opens", opens),
                param[RFC3339DateTime | None]("openDate", open_date),
                param[bool | None]("bounced", bounced),
                param[bool | None]("unsubscribed", unsubscribed),
                param[bool | None]("complained", complained),
                param[bool | None]("isPrivate", is_private),
            ),
            decoder=async_json_decoder[ActWebApiModelsMarketingAutomationMarketingAutomationEmail],
            error_mapper=marketing_automations_post_email60_dbc5_d7_error_mapper,
            request_options=request_options,
        )
