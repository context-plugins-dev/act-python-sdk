from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsPostGroup22C1Ba27ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsPostGroup22C1Ba27Error:
    def map(self, status_code: int, content: bytes) -> GroupsPostGroup22C1Ba27ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_post_group22_c1_ba27_error_mapper: Final[
    ErrorMapper[GroupsPostGroup22C1Ba27ErrorBody]
] = _GroupsPostGroup22C1Ba27Error()
