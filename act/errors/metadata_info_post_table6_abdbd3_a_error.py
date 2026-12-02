from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MetadataInfoPostTable6Abdbd3AErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MetadataInfoPostTable6Abdbd3AError:
    def map(self, status_code: int, content: bytes) -> MetadataInfoPostTable6Abdbd3AErrorBody:
        match status_code:
            case 400 | 401 | 409 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


metadata_info_post_table6_abdbd3_a_error_mapper: Final[
    ErrorMapper[MetadataInfoPostTable6Abdbd3AErrorBody]
] = _MetadataInfoPostTable6Abdbd3AError()
