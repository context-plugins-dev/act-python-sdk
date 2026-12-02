from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

DatabaseGetDemoDataStatusD1Cd9D1FErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _DatabaseGetDemoDataStatusD1Cd9D1FError:
    def map(self, status_code: int, content: bytes) -> DatabaseGetDemoDataStatusD1Cd9D1FErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


database_get_demo_data_status_d1_cd9_d1_f_error_mapper: Final[
    ErrorMapper[DatabaseGetDemoDataStatusD1Cd9D1FErrorBody]
] = _DatabaseGetDemoDataStatusD1Cd9D1FError()
