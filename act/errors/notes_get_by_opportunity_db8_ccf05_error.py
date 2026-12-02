from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

NotesGetByOpportunityDb8Ccf05ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _NotesGetByOpportunityDb8Ccf05Error:
    def map(self, status_code: int, content: bytes) -> NotesGetByOpportunityDb8Ccf05ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


notes_get_by_opportunity_db8_ccf05_error_mapper: Final[
    ErrorMapper[NotesGetByOpportunityDb8Ccf05ErrorBody]
] = _NotesGetByOpportunityDb8Ccf05Error()
