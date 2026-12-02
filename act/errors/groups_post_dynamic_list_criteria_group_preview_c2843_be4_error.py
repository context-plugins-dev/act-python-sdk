from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsPostDynamicListCriteriaGroupPreviewC2843Be4ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsPostDynamicListCriteriaGroupPreviewC2843Be4Error:
    def map(self, status_code: int, content: bytes) -> GroupsPostDynamicListCriteriaGroupPreviewC2843Be4ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_post_dynamic_list_criteria_group_preview_c2843_be4_error_mapper: Final[
    ErrorMapper[GroupsPostDynamicListCriteriaGroupPreviewC2843Be4ErrorBody]
] = _GroupsPostDynamicListCriteriaGroupPreviewC2843Be4Error()
