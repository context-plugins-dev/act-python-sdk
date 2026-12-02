from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesGetOpportunitiesDc941A41ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesGetOpportunitiesDc941A41Error:
    def map(self, status_code: int, content: bytes) -> OpportunitiesGetOpportunitiesDc941A41ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_get_opportunities_dc941_a41_error_mapper: Final[
    ErrorMapper[OpportunitiesGetOpportunitiesDc941A41ErrorBody]
] = _OpportunitiesGetOpportunitiesDc941A41Error()
