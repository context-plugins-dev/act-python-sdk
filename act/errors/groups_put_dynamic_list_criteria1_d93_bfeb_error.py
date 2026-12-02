from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsPutDynamicListCriteria1D93BfebErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsPutDynamicListCriteria1D93BfebError:
    def map(self, status_code: int, content: bytes) -> GroupsPutDynamicListCriteria1D93BfebErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_put_dynamic_list_criteria1_d93_bfeb_error_mapper: Final[
    ErrorMapper[GroupsPutDynamicListCriteria1D93BfebErrorBody]
] = _GroupsPutDynamicListCriteria1D93BfebError()
