from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsPostDynamicListCriteriaPreviewC5992D65ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsPostDynamicListCriteriaPreviewC5992D65Error:
    def map(self, status_code: int, content: bytes) -> GroupsPostDynamicListCriteriaPreviewC5992D65ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_post_dynamic_list_criteria_preview_c5992_d65_error_mapper: Final[
    ErrorMapper[GroupsPostDynamicListCriteriaPreviewC5992D65ErrorBody]
] = _GroupsPostDynamicListCriteriaPreviewC5992D65Error()
