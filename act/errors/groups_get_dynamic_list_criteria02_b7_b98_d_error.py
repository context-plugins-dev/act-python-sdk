from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

GroupsGetDynamicListCriteria02B7B98DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _GroupsGetDynamicListCriteria02B7B98DError:
    def map(self, status_code: int, content: bytes) -> GroupsGetDynamicListCriteria02B7B98DErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


groups_get_dynamic_list_criteria02_b7_b98_d_error_mapper: Final[
    ErrorMapper[GroupsGetDynamicListCriteria02B7B98DErrorBody]
] = _GroupsGetDynamicListCriteria02B7B98DError()
