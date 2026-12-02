from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPutAssociatedOpportunitiesToGroup5Bc8251DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPutAssociatedOpportunitiesToGroup5Bc8251DError:
    def map(self, status_code: int, content: bytes) -> OpportunitiesPutAssociatedOpportunitiesToGroup5Bc8251DErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_put_associated_opportunities_to_group5_bc8251_d_error_mapper: Final[
    ErrorMapper[OpportunitiesPutAssociatedOpportunitiesToGroup5Bc8251DErrorBody]
] = _OpportunitiesPutAssociatedOpportunitiesToGroup5Bc8251DError()
