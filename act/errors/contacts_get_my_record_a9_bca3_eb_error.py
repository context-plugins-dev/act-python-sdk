from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsGetMyRecordA9Bca3EbErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsGetMyRecordA9Bca3EbError:
    def map(self, status_code: int, content: bytes) -> ContactsGetMyRecordA9Bca3EbErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_get_my_record_a9_bca3_eb_error_mapper: Final[
    ErrorMapper[ContactsGetMyRecordA9Bca3EbErrorBody]
] = _ContactsGetMyRecordA9Bca3EbError()
