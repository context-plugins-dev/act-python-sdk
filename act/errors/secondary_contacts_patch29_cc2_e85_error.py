from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SecondaryContactsPatch29Cc2E85ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SecondaryContactsPatch29Cc2E85Error:
    def map(self, status_code: int, content: bytes) -> SecondaryContactsPatch29Cc2E85ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


secondary_contacts_patch29_cc2_e85_error_mapper: Final[
    ErrorMapper[SecondaryContactsPatch29Cc2E85ErrorBody]
] = _SecondaryContactsPatch29Cc2E85Error()
