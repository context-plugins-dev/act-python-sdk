from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsPatchGroupF19E7730ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsPatchGroupF19E7730Error:
    def map(self, status_code: int, content: bytes) -> GroupsPatchGroupF19E7730ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_patch_group_f19_e7730_error_mapper: Final[
    ErrorMapper[GroupsPatchGroupF19E7730ErrorBody]
] = _GroupsPatchGroupF19E7730Error()
