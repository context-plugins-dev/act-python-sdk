from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SystemGetMultilanguageCurrency403C990DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SystemGetMultilanguageCurrency403C990DError:
    def map(self, status_code: int, content: bytes) -> SystemGetMultilanguageCurrency403C990DErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


system_get_multilanguage_currency403_c990_d_error_mapper: Final[
    ErrorMapper[SystemGetMultilanguageCurrency403C990DErrorBody]
] = _SystemGetMultilanguageCurrency403C990DError()
