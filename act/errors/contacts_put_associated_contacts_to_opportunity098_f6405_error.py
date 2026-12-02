from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsPutAssociatedContactsToOpportunity098F6405ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsPutAssociatedContactsToOpportunity098F6405Error:
    def map(self, status_code: int, content: bytes) -> ContactsPutAssociatedContactsToOpportunity098F6405ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_put_associated_contacts_to_opportunity098_f6405_error_mapper: Final[
    ErrorMapper[ContactsPutAssociatedContactsToOpportunity098F6405ErrorBody]
] = _ContactsPutAssociatedContactsToOpportunity098F6405Error()
