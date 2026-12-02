from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

HistoryTypesGetHistoryTypesByTaskTypeIdC004BadfErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _HistoryTypesGetHistoryTypesByTaskTypeIdC004BadfError:
    def map(self, status_code: int, content: bytes) -> HistoryTypesGetHistoryTypesByTaskTypeIdC004BadfErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


history_types_get_history_types_by_task_type_id_c004_badf_error_mapper: Final[
    ErrorMapper[HistoryTypesGetHistoryTypesByTaskTypeIdC004BadfErrorBody]
] = _HistoryTypesGetHistoryTypesByTaskTypeIdC004BadfError()
