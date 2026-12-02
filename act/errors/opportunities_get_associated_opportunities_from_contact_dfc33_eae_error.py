from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesGetAssociatedOpportunitiesFromContactDfc33EaeErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesGetAssociatedOpportunitiesFromContactDfc33EaeError:
    def map(
        self, status_code: int, content: bytes
    ) -> OpportunitiesGetAssociatedOpportunitiesFromContactDfc33EaeErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_get_associated_opportunities_from_contact_dfc33_eae_error_mapper: Final[
    ErrorMapper[OpportunitiesGetAssociatedOpportunitiesFromContactDfc33EaeErrorBody]
] = _OpportunitiesGetAssociatedOpportunitiesFromContactDfc33EaeError()
