from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsDeleteContact59870332ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsDeleteContact59870332Error:
    def map(self, status_code: int, content: bytes) -> ContactsDeleteContact59870332ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_delete_contact59870332_error_mapper: Final[
    ErrorMapper[ContactsDeleteContact59870332ErrorBody]
] = _ContactsDeleteContact59870332Error()
