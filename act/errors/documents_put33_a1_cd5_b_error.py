from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DocumentsPut33A1Cd5BErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DocumentsPut33A1Cd5BError:
    def map(self, status_code: int, content: bytes) -> DocumentsPut33A1Cd5BErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


documents_put33_a1_cd5_b_error_mapper: Final[ErrorMapper[DocumentsPut33A1Cd5BErrorBody]] = _DocumentsPut33A1Cd5BError()
