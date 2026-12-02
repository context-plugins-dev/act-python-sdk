from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SecondaryContactsPutPromoteBaf24408ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SecondaryContactsPutPromoteBaf24408Error:
    def map(self, status_code: int, content: bytes) -> SecondaryContactsPutPromoteBaf24408ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


secondary_contacts_put_promote_baf24408_error_mapper: Final[
    ErrorMapper[SecondaryContactsPutPromoteBaf24408ErrorBody]
] = _SecondaryContactsPutPromoteBaf24408Error()
