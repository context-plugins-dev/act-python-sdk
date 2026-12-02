from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesGetAssociatedOpportunitiesFromCustomEntityCaf7B8D5ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesGetAssociatedOpportunitiesFromCustomEntityCaf7B8D5Error:
    def map(
        self, status_code: int, content: bytes
    ) -> OpportunitiesGetAssociatedOpportunitiesFromCustomEntityCaf7B8D5ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_get_associated_opportunities_from_custom_entity_caf7_b8_d5_error_mapper: Final[
    ErrorMapper[OpportunitiesGetAssociatedOpportunitiesFromCustomEntityCaf7B8D5ErrorBody]
] = _OpportunitiesGetAssociatedOpportunitiesFromCustomEntityCaf7B8D5Error()
