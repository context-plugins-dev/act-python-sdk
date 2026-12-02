from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsDeleteAssociatedContactsFromGroupAcb6D180ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsDeleteAssociatedContactsFromGroupAcb6D180Error:
    def map(self, status_code: int, content: bytes) -> ContactsDeleteAssociatedContactsFromGroupAcb6D180ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_delete_associated_contacts_from_group_acb6_d180_error_mapper: Final[
    ErrorMapper[ContactsDeleteAssociatedContactsFromGroupAcb6D180ErrorBody]
] = _ContactsDeleteAssociatedContactsFromGroupAcb6D180Error()
