from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsPutAssociatedContactsToGroup4264268CErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsPutAssociatedContactsToGroup4264268CError:
    def map(self, status_code: int, content: bytes) -> ContactsPutAssociatedContactsToGroup4264268CErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_put_associated_contacts_to_group4264268_c_error_mapper: Final[
    ErrorMapper[ContactsPutAssociatedContactsToGroup4264268CErrorBody]
] = _ContactsPutAssociatedContactsToGroup4264268CError()
