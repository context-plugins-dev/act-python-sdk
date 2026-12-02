from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsPutDuplicateContactsA9B3D92AErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsPutDuplicateContactsA9B3D92AError:
    def map(self, status_code: int, content: bytes) -> ContactsPutDuplicateContactsA9B3D92AErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_put_duplicate_contacts_a9_b3_d92_a_error_mapper: Final[
    ErrorMapper[ContactsPutDuplicateContactsA9B3D92AErrorBody]
] = _ContactsPutDuplicateContactsA9B3D92AError()
