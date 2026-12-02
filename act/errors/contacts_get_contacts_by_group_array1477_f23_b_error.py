from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsGetContactsByGroupArray1477F23BErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsGetContactsByGroupArray1477F23BError:
    def map(self, status_code: int, content: bytes) -> ContactsGetContactsByGroupArray1477F23BErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_get_contacts_by_group_array1477_f23_b_error_mapper: Final[
    ErrorMapper[ContactsGetContactsByGroupArray1477F23BErrorBody]
] = _ContactsGetContactsByGroupArray1477F23BError()
