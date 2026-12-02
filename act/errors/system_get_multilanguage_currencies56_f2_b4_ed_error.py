from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SystemGetMultilanguageCurrencies56F2B4EdErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SystemGetMultilanguageCurrencies56F2B4EdError:
    def map(self, status_code: int, content: bytes) -> SystemGetMultilanguageCurrencies56F2B4EdErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


system_get_multilanguage_currencies56_f2_b4_ed_error_mapper: Final[
    ErrorMapper[SystemGetMultilanguageCurrencies56F2B4EdErrorBody]
] = _SystemGetMultilanguageCurrencies56F2B4EdError()
