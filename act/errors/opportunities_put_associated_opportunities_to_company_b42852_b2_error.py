from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPutAssociatedOpportunitiesToCompanyB42852B2ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPutAssociatedOpportunitiesToCompanyB42852B2Error:
    def map(
        self, status_code: int, content: bytes
    ) -> OpportunitiesPutAssociatedOpportunitiesToCompanyB42852B2ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_put_associated_opportunities_to_company_b42852_b2_error_mapper: Final[
    ErrorMapper[OpportunitiesPutAssociatedOpportunitiesToCompanyB42852B2ErrorBody]
] = _OpportunitiesPutAssociatedOpportunitiesToCompanyB42852B2Error()
