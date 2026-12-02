from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsGetContactWebInfo52862Aa8ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsGetContactWebInfo52862Aa8Error:
    def map(self, status_code: int, content: bytes) -> ContactsGetContactWebInfo52862Aa8ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_get_contact_web_info52862_aa8_error_mapper: Final[
    ErrorMapper[ContactsGetContactWebInfo52862Aa8ErrorBody]
] = _ContactsGetContactWebInfo52862Aa8Error()
