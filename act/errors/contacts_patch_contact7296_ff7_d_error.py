from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsPatchContact7296Ff7DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsPatchContact7296Ff7DError:
    def map(self, status_code: int, content: bytes) -> ContactsPatchContact7296Ff7DErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_patch_contact7296_ff7_d_error_mapper: Final[
    ErrorMapper[ContactsPatchContact7296Ff7DErrorBody]
] = _ContactsPatchContact7296Ff7DError()
