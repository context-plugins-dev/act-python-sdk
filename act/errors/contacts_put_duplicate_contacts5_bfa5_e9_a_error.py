from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsPutDuplicateContacts5Bfa5E9AErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsPutDuplicateContacts5Bfa5E9AError:
    def map(self, status_code: int, content: bytes) -> ContactsPutDuplicateContacts5Bfa5E9AErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_put_duplicate_contacts5_bfa5_e9_a_error_mapper: Final[
    ErrorMapper[ContactsPutDuplicateContacts5Bfa5E9AErrorBody]
] = _ContactsPutDuplicateContacts5Bfa5E9AError()
