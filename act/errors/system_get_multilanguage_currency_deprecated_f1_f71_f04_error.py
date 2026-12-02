from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

SystemGetMultilanguageCurrencyDeprecatedF1F71F04ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _SystemGetMultilanguageCurrencyDeprecatedF1F71F04Error:
    def map(self, status_code: int, content: bytes) -> SystemGetMultilanguageCurrencyDeprecatedF1F71F04ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


system_get_multilanguage_currency_deprecated_f1_f71_f04_error_mapper: Final[
    ErrorMapper[SystemGetMultilanguageCurrencyDeprecatedF1F71F04ErrorBody]
] = _SystemGetMultilanguageCurrencyDeprecatedF1F71F04Error()
