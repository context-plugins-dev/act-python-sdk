from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsGetDynamicListCriteriaMetadata5F31C879ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsGetDynamicListCriteriaMetadata5F31C879Error:
    def map(self, status_code: int, content: bytes) -> GroupsGetDynamicListCriteriaMetadata5F31C879ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_get_dynamic_list_criteria_metadata5_f31_c879_error_mapper: Final[
    ErrorMapper[GroupsGetDynamicListCriteriaMetadata5F31C879ErrorBody]
] = _GroupsGetDynamicListCriteriaMetadata5F31C879Error()
