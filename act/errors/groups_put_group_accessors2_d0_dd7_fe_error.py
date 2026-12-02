from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsPutGroupAccessors2D0Dd7FeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsPutGroupAccessors2D0Dd7FeError:
    def map(self, status_code: int, content: bytes) -> GroupsPutGroupAccessors2D0Dd7FeErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_put_group_accessors2_d0_dd7_fe_error_mapper: Final[
    ErrorMapper[GroupsPutGroupAccessors2D0Dd7FeErrorBody]
] = _GroupsPutGroupAccessors2D0Dd7FeError()
