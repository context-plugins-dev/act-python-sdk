from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsPostDynamicListCriteriaContactPreview04388Db5ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsPostDynamicListCriteriaContactPreview04388Db5Error:
    def map(self, status_code: int, content: bytes) -> GroupsPostDynamicListCriteriaContactPreview04388Db5ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_post_dynamic_list_criteria_contact_preview04388_db5_error_mapper: Final[
    ErrorMapper[GroupsPostDynamicListCriteriaContactPreview04388Db5ErrorBody]
] = _GroupsPostDynamicListCriteriaContactPreview04388Db5Error()
