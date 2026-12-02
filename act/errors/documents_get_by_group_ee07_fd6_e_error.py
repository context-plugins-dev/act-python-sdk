from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DocumentsGetByGroupEe07Fd6EErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DocumentsGetByGroupEe07Fd6EError:
    def map(self, status_code: int, content: bytes) -> DocumentsGetByGroupEe07Fd6EErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


documents_get_by_group_ee07_fd6_e_error_mapper: Final[
    ErrorMapper[DocumentsGetByGroupEe07Fd6EErrorBody]
] = _DocumentsGetByGroupEe07Fd6EError()
