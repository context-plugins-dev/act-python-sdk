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
from ..errors.teams_delete271736_ca_error import TeamsDelete271736CaErrorBody, teams_delete271736_ca_error_mapper
from ..errors.teams_get0_d2_f7_cc7_error import TeamsGet0D2F7Cc7ErrorBody, teams_get0_d2_f7_cc7_error_mapper
from ..errors.teams_get97_f70_e6_a_error import TeamsGet97F70E6AErrorBody, teams_get97_f70_e6_a_error_mapper
from ..errors.teams_get_team_roster7201_f6_f3_error import (
    TeamsGetTeamRoster7201F6F3ErrorBody,
    teams_get_team_roster7201_f6_f3_error_mapper,
)
from ..errors.teams_patch90233207_error import TeamsPatch90233207ErrorBody, teams_patch90233207_error_mapper
from ..errors.teams_post80_b0_d373_error import TeamsPost80B0D373ErrorBody, teams_post80_b0_d373_error_mapper
from ..errors.teams_put_de1_e6972_error import TeamsPutDe1E6972ErrorBody, teams_put_de1_e6972_error_mapper
from ..models.act_web_api_models_teams_team import ActWebApiModelsTeamsTeam
from ..models.act_web_api_models_users_user_info import ActWebApiModelsUsersUserInfo, ActWebApiModelsUsersUserInfoDict
from ..server.server import Server


class Teams:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = TeamsWithRawResponse(client, server)

    def teams_delete_271736_ca(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given team.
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
        return unwrap(self._with_raw_response.teams_delete_271736_ca(id_, request_options=request_options))

    def teams_get_team_roster_7201_f6_f3(
        self, team_name_or_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsUsersUserInfo]:
        """Send a ``GET`` request.

        Args:
            team_name_or_id: The team name or id.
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
            self._with_raw_response.teams_get_team_roster_7201_f6_f3(team_name_or_id, request_options=request_options)
        )

    def teams_get_0_d2_f7_cc7(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsTeamsTeam:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given team.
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
        return unwrap(self._with_raw_response.teams_get_0_d2_f7_cc7(id_, request_options=request_options))

    def teams_get_97_f70_e6_a(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsTeamsTeam]:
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
        return unwrap(self._with_raw_response.teams_get_97_f70_e6_a(request_options=request_options))

    def teams_patch_90233207(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        roster: list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsTeamsTeam:
        """Send a ``PATCH`` request.

        Args:
            id_template: The unique identifier (id) for a given team.
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            roster: Value sent with the request.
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
            self._with_raw_response.teams_patch_90233207(
                id_template, id_=id_, name=name, description=description, roster=roster, request_options=request_options
            ),
        )

    def teams_post_80_b0_d373(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        roster: list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsTeamsTeam:
        """Send a ``POST`` request.

        Args:
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            roster: Value sent with the request.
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
            self._with_raw_response.teams_post_80_b0_d373(
                id_=id_, name=name, description=description, roster=roster, request_options=request_options
            ),
        )

    def teams_put_de1_e6972(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        roster: list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsTeamsTeam:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given team.
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            roster: Value sent with the request.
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
            self._with_raw_response.teams_put_de1_e6972(
                id_template, id_=id_, name=name, description=description, roster=roster, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> TeamsWithRawResponse:
        return self._with_raw_response


class AsyncTeams:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncTeamsWithRawResponse(client, server)

    async def teams_delete_271736_ca(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given team.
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
        return unwrap(await self._with_raw_response.teams_delete_271736_ca(id_, request_options=request_options))

    async def teams_get_team_roster_7201_f6_f3(
        self, team_name_or_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsUsersUserInfo]:
        """Send a ``GET`` request.

        Args:
            team_name_or_id: The team name or id.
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
            await self._with_raw_response.teams_get_team_roster_7201_f6_f3(
                team_name_or_id, request_options=request_options
            ),
        )

    async def teams_get_0_d2_f7_cc7(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsTeamsTeam:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given team.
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
        return unwrap(await self._with_raw_response.teams_get_0_d2_f7_cc7(id_, request_options=request_options))

    async def teams_get_97_f70_e6_a(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsTeamsTeam]:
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
        return unwrap(await self._with_raw_response.teams_get_97_f70_e6_a(request_options=request_options))

    async def teams_patch_90233207(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        roster: list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsTeamsTeam:
        """Send a ``PATCH`` request.

        Args:
            id_template: The unique identifier (id) for a given team.
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            roster: Value sent with the request.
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
            await self._with_raw_response.teams_patch_90233207(
                id_template, id_=id_, name=name, description=description, roster=roster, request_options=request_options
            ),
        )

    async def teams_post_80_b0_d373(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        roster: list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsTeamsTeam:
        """Send a ``POST`` request.

        Args:
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            roster: Value sent with the request.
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
            await self._with_raw_response.teams_post_80_b0_d373(
                id_=id_, name=name, description=description, roster=roster, request_options=request_options
            ),
        )

    async def teams_put_de1_e6972(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        roster: list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsTeamsTeam:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given team.
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            roster: Value sent with the request.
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
            await self._with_raw_response.teams_put_de1_e6972(
                id_template, id_=id_, name=name, description=description, roster=roster, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncTeamsWithRawResponse:
        return self._with_raw_response


class TeamsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def teams_delete_271736_ca(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TeamsDelete271736CaErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given team.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/teams/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=teams_delete271736_ca_error_mapper,
            request_options=request_options,
        )

    def teams_get_team_roster_7201_f6_f3(
        self, team_name_or_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsUsersUserInfo], TeamsGetTeamRoster7201F6F3ErrorBody]:
        """Send a ``GET`` request.

        Args:
            team_name_or_id: The team name or id.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/teams/{teamNameOrId}/roster"),
            path_params=[param[str]("teamNameOrId", team_name_or_id)],
            decoder=json_decoder[list[ActWebApiModelsUsersUserInfo]],
            error_mapper=teams_get_team_roster7201_f6_f3_error_mapper,
            request_options=request_options,
        )

    def teams_get_0_d2_f7_cc7(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsTeamsTeam, TeamsGet0D2F7Cc7ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given team.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/teams/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[ActWebApiModelsTeamsTeam],
            error_mapper=teams_get0_d2_f7_cc7_error_mapper,
            request_options=request_options,
        )

    def teams_get_97_f70_e6_a(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsTeamsTeam], TeamsGet97F70E6AErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/teams"),
            decoder=json_decoder[list[ActWebApiModelsTeamsTeam]],
            error_mapper=teams_get97_f70_e6_a_error_mapper,
            request_options=request_options,
        )

    def teams_patch_90233207(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        roster: list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsTeamsTeam, TeamsPatch90233207ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_template: The unique identifier (id) for a given team.
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            roster: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/teams/{id}"),
            path_params=[param[str]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None]("roster", roster),
            ),
            decoder=json_decoder[ActWebApiModelsTeamsTeam],
            error_mapper=teams_patch90233207_error_mapper,
            request_options=request_options,
        )

    def teams_post_80_b0_d373(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        roster: list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsTeamsTeam, TeamsPost80B0D373ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            roster: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/teams"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None]("roster", roster),
            ),
            decoder=json_decoder[ActWebApiModelsTeamsTeam],
            error_mapper=teams_post80_b0_d373_error_mapper,
            request_options=request_options,
        )

    def teams_put_de1_e6972(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        roster: list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsTeamsTeam, TeamsPutDe1E6972ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given team.
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            roster: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/teams/{id}"),
            path_params=[param[str]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None]("roster", roster),
            ),
            decoder=json_decoder[ActWebApiModelsTeamsTeam],
            error_mapper=teams_put_de1_e6972_error_mapper,
            request_options=request_options,
        )


class AsyncTeamsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def teams_delete_271736_ca(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TeamsDelete271736CaErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given team.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/teams/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=teams_delete271736_ca_error_mapper,
            request_options=request_options,
        )

    async def teams_get_team_roster_7201_f6_f3(
        self, team_name_or_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsUsersUserInfo], TeamsGetTeamRoster7201F6F3ErrorBody]:
        """Send a ``GET`` request.

        Args:
            team_name_or_id: The team name or id.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/teams/{teamNameOrId}/roster"),
            path_params=[param[str]("teamNameOrId", team_name_or_id)],
            decoder=async_json_decoder[list[ActWebApiModelsUsersUserInfo]],
            error_mapper=teams_get_team_roster7201_f6_f3_error_mapper,
            request_options=request_options,
        )

    async def teams_get_0_d2_f7_cc7(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsTeamsTeam, TeamsGet0D2F7Cc7ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given team.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/teams/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[ActWebApiModelsTeamsTeam],
            error_mapper=teams_get0_d2_f7_cc7_error_mapper,
            request_options=request_options,
        )

    async def teams_get_97_f70_e6_a(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsTeamsTeam], TeamsGet97F70E6AErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/teams"),
            decoder=async_json_decoder[list[ActWebApiModelsTeamsTeam]],
            error_mapper=teams_get97_f70_e6_a_error_mapper,
            request_options=request_options,
        )

    async def teams_patch_90233207(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        roster: list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsTeamsTeam, TeamsPatch90233207ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_template: The unique identifier (id) for a given team.
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            roster: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/teams/{id}"),
            path_params=[param[str]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None]("roster", roster),
            ),
            decoder=async_json_decoder[ActWebApiModelsTeamsTeam],
            error_mapper=teams_patch90233207_error_mapper,
            request_options=request_options,
        )

    async def teams_post_80_b0_d373(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        roster: list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsTeamsTeam, TeamsPost80B0D373ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            roster: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/teams"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None]("roster", roster),
            ),
            decoder=async_json_decoder[ActWebApiModelsTeamsTeam],
            error_mapper=teams_post80_b0_d373_error_mapper,
            request_options=request_options,
        )

    async def teams_put_de1_e6972(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        roster: list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsTeamsTeam, TeamsPutDe1E6972ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given team.
            id_: Value sent with the request.
            name: Value sent with the request.
            description: Value sent with the request.
            roster: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/teams/{id}"),
            path_params=[param[str]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None]("roster", roster),
            ),
            decoder=async_json_decoder[ActWebApiModelsTeamsTeam],
            error_mapper=teams_put_de1_e6972_error_mapper,
            request_options=request_options,
        )
