from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DocumentsGetByOpportunityFcf404D8ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DocumentsGetByOpportunityFcf404D8Error:
    def map(self, status_code: int, content: bytes) -> DocumentsGetByOpportunityFcf404D8ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


documents_get_by_opportunity_fcf404_d8_error_mapper: Final[
    ErrorMapper[DocumentsGetByOpportunityFcf404D8ErrorBody]
] = _DocumentsGetByOpportunityFcf404D8Error()
