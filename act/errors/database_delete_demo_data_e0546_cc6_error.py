from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DatabaseDeleteDemoDataE0546Cc6ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DatabaseDeleteDemoDataE0546Cc6Error:
    def map(self, status_code: int, content: bytes) -> DatabaseDeleteDemoDataE0546Cc6ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


database_delete_demo_data_e0546_cc6_error_mapper: Final[
    ErrorMapper[DatabaseDeleteDemoDataE0546Cc6ErrorBody]
] = _DatabaseDeleteDemoDataE0546Cc6Error()
