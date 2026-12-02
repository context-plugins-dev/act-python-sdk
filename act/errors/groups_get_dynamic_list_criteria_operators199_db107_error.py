from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsGetDynamicListCriteriaOperators199Db107ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsGetDynamicListCriteriaOperators199Db107Error:
    def map(self, status_code: int, content: bytes) -> GroupsGetDynamicListCriteriaOperators199Db107ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_get_dynamic_list_criteria_operators199_db107_error_mapper: Final[
    ErrorMapper[GroupsGetDynamicListCriteriaOperators199Db107ErrorBody]
] = _GroupsGetDynamicListCriteriaOperators199Db107Error()
