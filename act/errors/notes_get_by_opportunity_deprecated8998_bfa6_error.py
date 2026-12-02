from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

NotesGetByOpportunityDeprecated8998Bfa6ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _NotesGetByOpportunityDeprecated8998Bfa6Error:
    def map(self, status_code: int, content: bytes) -> NotesGetByOpportunityDeprecated8998Bfa6ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


notes_get_by_opportunity_deprecated8998_bfa6_error_mapper: Final[
    ErrorMapper[NotesGetByOpportunityDeprecated8998Bfa6ErrorBody]
] = _NotesGetByOpportunityDeprecated8998Bfa6Error()
