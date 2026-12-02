from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SecondaryContactsPut5975Aaf3ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SecondaryContactsPut5975Aaf3Error:
    def map(self, status_code: int, content: bytes) -> SecondaryContactsPut5975Aaf3ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


secondary_contacts_put5975_aaf3_error_mapper: Final[
    ErrorMapper[SecondaryContactsPut5975Aaf3ErrorBody]
] = _SecondaryContactsPut5975Aaf3Error()
