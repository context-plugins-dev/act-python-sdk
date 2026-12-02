from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsPostDynamicListCriteriaCompanyPreview192Bfb76ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsPostDynamicListCriteriaCompanyPreview192Bfb76Error:
    def map(self, status_code: int, content: bytes) -> GroupsPostDynamicListCriteriaCompanyPreview192Bfb76ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_post_dynamic_list_criteria_company_preview192_bfb76_error_mapper: Final[
    ErrorMapper[GroupsPostDynamicListCriteriaCompanyPreview192Bfb76ErrorBody]
] = _GroupsPostDynamicListCriteriaCompanyPreview192Bfb76Error()
