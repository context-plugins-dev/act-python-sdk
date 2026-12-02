from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPutAssociatedOpportunitiesToGroup1Af6F015ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPutAssociatedOpportunitiesToGroup1Af6F015Error:
    def map(self, status_code: int, content: bytes) -> OpportunitiesPutAssociatedOpportunitiesToGroup1Af6F015ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_put_associated_opportunities_to_group1_af6_f015_error_mapper: Final[
    ErrorMapper[OpportunitiesPutAssociatedOpportunitiesToGroup1Af6F015ErrorBody]
] = _OpportunitiesPutAssociatedOpportunitiesToGroup1Af6F015Error()
