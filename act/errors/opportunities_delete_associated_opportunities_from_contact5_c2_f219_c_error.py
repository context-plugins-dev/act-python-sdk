from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesDeleteAssociatedOpportunitiesFromContact5C2F219CErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesDeleteAssociatedOpportunitiesFromContact5C2F219CError:
    def map(
        self, status_code: int, content: bytes
    ) -> OpportunitiesDeleteAssociatedOpportunitiesFromContact5C2F219CErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_delete_associated_opportunities_from_contact5_c2_f219_c_error_mapper: Final[
    ErrorMapper[OpportunitiesDeleteAssociatedOpportunitiesFromContact5C2F219CErrorBody]
] = _OpportunitiesDeleteAssociatedOpportunitiesFromContact5C2F219CError()
