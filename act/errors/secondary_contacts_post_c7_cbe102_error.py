from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SecondaryContactsPostC7Cbe102ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SecondaryContactsPostC7Cbe102Error:
    def map(self, status_code: int, content: bytes) -> SecondaryContactsPostC7Cbe102ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


secondary_contacts_post_c7_cbe102_error_mapper: Final[
    ErrorMapper[SecondaryContactsPostC7Cbe102ErrorBody]
] = _SecondaryContactsPostC7Cbe102Error()
