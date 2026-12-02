from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsPutContact9B5285C5ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsPutContact9B5285C5Error:
    def map(self, status_code: int, content: bytes) -> ContactsPutContact9B5285C5ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_put_contact9_b5285_c5_error_mapper: Final[
    ErrorMapper[ContactsPutContact9B5285C5ErrorBody]
] = _ContactsPutContact9B5285C5Error()
