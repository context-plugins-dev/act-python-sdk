from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsPostDynamicListCriteriaOpportunityPreview29303F6DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsPostDynamicListCriteriaOpportunityPreview29303F6DError:
    def map(self, status_code: int, content: bytes) -> GroupsPostDynamicListCriteriaOpportunityPreview29303F6DErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_post_dynamic_list_criteria_opportunity_preview29303_f6_d_error_mapper: Final[
    ErrorMapper[GroupsPostDynamicListCriteriaOpportunityPreview29303F6DErrorBody]
] = _GroupsPostDynamicListCriteriaOpportunityPreview29303F6DError()
