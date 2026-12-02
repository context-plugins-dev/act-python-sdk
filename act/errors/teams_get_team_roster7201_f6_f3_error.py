from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TeamsGetTeamRoster7201F6F3ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TeamsGetTeamRoster7201F6F3Error:
    def map(self, status_code: int, content: bytes) -> TeamsGetTeamRoster7201F6F3ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


teams_get_team_roster7201_f6_f3_error_mapper: Final[
    ErrorMapper[TeamsGetTeamRoster7201F6F3ErrorBody]
] = _TeamsGetTeamRoster7201F6F3Error()
