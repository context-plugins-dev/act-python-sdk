from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesGetAssociatedOpportunitiesFromGroupFdd26Ab8ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesGetAssociatedOpportunitiesFromGroupFdd26Ab8Error:
    def map(
        self, status_code: int, content: bytes
    ) -> OpportunitiesGetAssociatedOpportunitiesFromGroupFdd26Ab8ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_get_associated_opportunities_from_group_fdd26_ab8_error_mapper: Final[
    ErrorMapper[OpportunitiesGetAssociatedOpportunitiesFromGroupFdd26Ab8ErrorBody]
] = _OpportunitiesGetAssociatedOpportunitiesFromGroupFdd26Ab8Error()
