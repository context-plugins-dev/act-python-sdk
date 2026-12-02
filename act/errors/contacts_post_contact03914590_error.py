from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsPostContact03914590ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsPostContact03914590Error:
    def map(self, status_code: int, content: bytes) -> ContactsPostContact03914590ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_post_contact03914590_error_mapper: Final[
    ErrorMapper[ContactsPostContact03914590ErrorBody]
] = _ContactsPostContact03914590Error()
