from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

TaskTypesGetRegardingDropdownList9668D3E9ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _TaskTypesGetRegardingDropdownList9668D3E9Error:
    def map(self, status_code: int, content: bytes) -> TaskTypesGetRegardingDropdownList9668D3E9ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


task_types_get_regarding_dropdown_list9668_d3_e9_error_mapper: Final[
    ErrorMapper[TaskTypesGetRegardingDropdownList9668D3E9ErrorBody]
] = _TaskTypesGetRegardingDropdownList9668D3E9Error()
