from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPutAssociatedOpportunitiesToContactA692E128ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPutAssociatedOpportunitiesToContactA692E128Error:
    def map(
        self, status_code: int, content: bytes
    ) -> OpportunitiesPutAssociatedOpportunitiesToContactA692E128ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_put_associated_opportunities_to_contact_a692_e128_error_mapper: Final[
    ErrorMapper[OpportunitiesPutAssociatedOpportunitiesToContactA692E128ErrorBody]
] = _OpportunitiesPutAssociatedOpportunitiesToContactA692E128Error()
