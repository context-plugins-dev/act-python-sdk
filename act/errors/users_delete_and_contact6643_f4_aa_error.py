from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

UsersDeleteAndContact6643F4AaErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _UsersDeleteAndContact6643F4AaError:
    def map(self, status_code: int, content: bytes) -> UsersDeleteAndContact6643F4AaErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


users_delete_and_contact6643_f4_aa_error_mapper: Final[
    ErrorMapper[UsersDeleteAndContact6643F4AaErrorBody]
] = _UsersDeleteAndContact6643F4AaError()
