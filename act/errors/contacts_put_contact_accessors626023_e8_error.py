from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsPutContactAccessors626023E8ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsPutContactAccessors626023E8Error:
    def map(self, status_code: int, content: bytes) -> ContactsPutContactAccessors626023E8ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_put_contact_accessors626023_e8_error_mapper: Final[
    ErrorMapper[ContactsPutContactAccessors626023E8ErrorBody]
] = _ContactsPutContactAccessors626023E8Error()
