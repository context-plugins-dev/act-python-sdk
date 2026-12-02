from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPutAssociatedOpportunitiesToCompany9E6C3979ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPutAssociatedOpportunitiesToCompany9E6C3979Error:
    def map(
        self, status_code: int, content: bytes
    ) -> OpportunitiesPutAssociatedOpportunitiesToCompany9E6C3979ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_put_associated_opportunities_to_company9_e6_c3979_error_mapper: Final[
    ErrorMapper[OpportunitiesPutAssociatedOpportunitiesToCompany9E6C3979ErrorBody]
] = _OpportunitiesPutAssociatedOpportunitiesToCompany9E6C3979Error()
