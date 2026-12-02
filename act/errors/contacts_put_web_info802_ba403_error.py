from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsPutWebInfo802Ba403ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsPutWebInfo802Ba403Error:
    def map(self, status_code: int, content: bytes) -> ContactsPutWebInfo802Ba403ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_put_web_info802_ba403_error_mapper: Final[
    ErrorMapper[ContactsPutWebInfo802Ba403ErrorBody]
] = _ContactsPutWebInfo802Ba403Error()
