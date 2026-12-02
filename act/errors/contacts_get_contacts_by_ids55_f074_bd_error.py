from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsGetContactsByIds55F074BdErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsGetContactsByIds55F074BdError:
    def map(self, status_code: int, content: bytes) -> ContactsGetContactsByIds55F074BdErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_get_contacts_by_ids55_f074_bd_error_mapper: Final[
    ErrorMapper[ContactsGetContactsByIds55F074BdErrorBody]
] = _ContactsGetContactsByIds55F074BdError()
