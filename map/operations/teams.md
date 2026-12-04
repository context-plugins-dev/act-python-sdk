<!-- Generated file — do not edit; regenerated with the SDK. -->

# Teams — operations

Accessor: `client.teams` · Source: `act/apis/teams.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.teams.teams_delete_271736_ca

- **Route**: `DELETE /api/teams/{id}`
- **Signature**: `def teams_delete_271736_ca(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TeamsDelete271736CaErrorBody]`
- **Error**: `TeamsDelete271736CaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TeamsDelete271736CaErrorBody` | `act/errors/teams_delete271736_ca_error.py` |

### client.teams.teams_get_team_roster_7201_f6_f3

- **Route**: `GET /api/teams/{teamNameOrId}/roster`
- **Signature**: `def teams_get_team_roster_7201_f6_f3(team_name_or_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `team_name_or_id`
- **Params**: `team_name_or_id` — path `teamNameOrId`
- **Returns (parsed)**: `list[ActWebApiModelsUsersUserInfo]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsUsersUserInfo], TeamsGetTeamRoster7201F6F3ErrorBody]`
- **Error**: `TeamsGetTeamRoster7201F6F3ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersUserInfo` | `act/models/act_web_api_models_users_user_info.py` |
| `TeamsGetTeamRoster7201F6F3ErrorBody` | `act/errors/teams_get_team_roster7201_f6_f3_error.py` |

### client.teams.teams_get_0_d2_f7_cc7

- **Route**: `GET /api/teams/{id}`
- **Signature**: `def teams_get_0_d2_f7_cc7(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsTeamsTeam`
- **Returns (raw)**: `ApiResult[ActWebApiModelsTeamsTeam, TeamsGet0D2F7Cc7ErrorBody]`
- **Error**: `TeamsGet0D2F7Cc7ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsTeamsTeam` | `act/models/act_web_api_models_teams_team.py` |
| `TeamsGet0D2F7Cc7ErrorBody` | `act/errors/teams_get0_d2_f7_cc7_error.py` |

### client.teams.teams_get_97_f70_e6_a

- **Route**: `GET /api/teams`
- **Signature**: `def teams_get_97_f70_e6_a(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsTeamsTeam]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsTeamsTeam], TeamsGet97F70E6AErrorBody]`
- **Error**: `TeamsGet97F70E6AErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsTeamsTeam` | `act/models/act_web_api_models_teams_team.py` |
| `TeamsGet97F70E6AErrorBody` | `act/errors/teams_get97_f70_e6_a_error.py` |

### client.teams.teams_patch_90233207

- **Route**: `PATCH /api/teams/{id}`
- **Signature**: `def teams_patch_90233207(id_template: str, *, id_: str | None = None, name: str | None = None, description: str | None = None, roster: list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`
- **Params**: `id_template` — path `id` · `id_` — form field `id` · `name` — form field · `description` — form field · `roster` — form field
- **Returns (parsed)**: `ActWebApiModelsTeamsTeam`
- **Returns (raw)**: `ApiResult[ActWebApiModelsTeamsTeam, TeamsPatch90233207ErrorBody]`
- **Error**: `TeamsPatch90233207ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersUserInfo` | `act/models/act_web_api_models_users_user_info.py` |
| `ActWebApiModelsUsersUserInfoDict` | `act/models/act_web_api_models_users_user_info.py` |
| `ActWebApiModelsTeamsTeam` | `act/models/act_web_api_models_teams_team.py` |
| `TeamsPatch90233207ErrorBody` | `act/errors/teams_patch90233207_error.py` |

### client.teams.teams_post_80_b0_d373

- **Route**: `POST /api/teams`
- **Signature**: `def teams_post_80_b0_d373(*, id_: str | None = None, name: str | None = None, description: str | None = None, roster: list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `id_` — form field `id` · `name` — form field · `description` — form field · `roster` — form field
- **Returns (parsed)**: `ActWebApiModelsTeamsTeam`
- **Returns (raw)**: `ApiResult[ActWebApiModelsTeamsTeam, TeamsPost80B0D373ErrorBody]`
- **Error**: `TeamsPost80B0D373ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersUserInfo` | `act/models/act_web_api_models_users_user_info.py` |
| `ActWebApiModelsUsersUserInfoDict` | `act/models/act_web_api_models_users_user_info.py` |
| `ActWebApiModelsTeamsTeam` | `act/models/act_web_api_models_teams_team.py` |
| `TeamsPost80B0D373ErrorBody` | `act/errors/teams_post80_b0_d373_error.py` |

### client.teams.teams_put_de1_e6972

- **Route**: `PUT /api/teams/{id}`
- **Signature**: `def teams_put_de1_e6972(id_template: str, *, id_: str | None = None, name: str | None = None, description: str | None = None, roster: list[ActWebApiModelsUsersUserInfo | ActWebApiModelsUsersUserInfoDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`
- **Params**: `id_template` — path `id` · `id_` — form field `id` · `name` — form field · `description` — form field · `roster` — form field
- **Returns (parsed)**: `ActWebApiModelsTeamsTeam`
- **Returns (raw)**: `ApiResult[ActWebApiModelsTeamsTeam, TeamsPutDe1E6972ErrorBody]`
- **Error**: `TeamsPutDe1E6972ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsUsersUserInfo` | `act/models/act_web_api_models_users_user_info.py` |
| `ActWebApiModelsUsersUserInfoDict` | `act/models/act_web_api_models_users_user_info.py` |
| `ActWebApiModelsTeamsTeam` | `act/models/act_web_api_models_teams_team.py` |
| `TeamsPutDe1E6972ErrorBody` | `act/errors/teams_put_de1_e6972_error.py` |

