from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsPutGroupFeb23D37ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsPutGroupFeb23D37Error:
    def map(self, status_code: int, content: bytes) -> GroupsPutGroupFeb23D37ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_put_group_feb23_d37_error_mapper: Final[
    ErrorMapper[GroupsPutGroupFeb23D37ErrorBody]
] = _GroupsPutGroupFeb23D37Error()
