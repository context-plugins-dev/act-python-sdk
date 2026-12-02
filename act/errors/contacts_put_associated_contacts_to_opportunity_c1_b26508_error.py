from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsPutAssociatedContactsToOpportunityC1B26508ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsPutAssociatedContactsToOpportunityC1B26508Error:
    def map(self, status_code: int, content: bytes) -> ContactsPutAssociatedContactsToOpportunityC1B26508ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_put_associated_contacts_to_opportunity_c1_b26508_error_mapper: Final[
    ErrorMapper[ContactsPutAssociatedContactsToOpportunityC1B26508ErrorBody]
] = _ContactsPutAssociatedContactsToOpportunityC1B26508Error()
