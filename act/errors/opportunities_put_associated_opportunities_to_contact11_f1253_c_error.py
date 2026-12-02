from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

OpportunitiesPutAssociatedOpportunitiesToContact11F1253CErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _OpportunitiesPutAssociatedOpportunitiesToContact11F1253CError:
    def map(
        self, status_code: int, content: bytes
    ) -> OpportunitiesPutAssociatedOpportunitiesToContact11F1253CErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


opportunities_put_associated_opportunities_to_contact11_f1253_c_error_mapper: Final[
    ErrorMapper[OpportunitiesPutAssociatedOpportunitiesToContact11F1253CErrorBody]
] = _OpportunitiesPutAssociatedOpportunitiesToContact11F1253CError()
