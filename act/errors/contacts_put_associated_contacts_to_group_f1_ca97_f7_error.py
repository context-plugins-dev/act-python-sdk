from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsPutAssociatedContactsToGroupF1Ca97F7ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsPutAssociatedContactsToGroupF1Ca97F7Error:
    def map(self, status_code: int, content: bytes) -> ContactsPutAssociatedContactsToGroupF1Ca97F7ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_put_associated_contacts_to_group_f1_ca97_f7_error_mapper: Final[
    ErrorMapper[ContactsPutAssociatedContactsToGroupF1Ca97F7ErrorBody]
] = _ContactsPutAssociatedContactsToGroupF1Ca97F7Error()
