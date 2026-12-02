from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsGetContactAccessLevel1Fd81CbeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsGetContactAccessLevel1Fd81CbeError:
    def map(self, status_code: int, content: bytes) -> ContactsGetContactAccessLevel1Fd81CbeErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_get_contact_access_level1_fd81_cbe_error_mapper: Final[
    ErrorMapper[ContactsGetContactAccessLevel1Fd81CbeErrorBody]
] = _ContactsGetContactAccessLevel1Fd81CbeError()
