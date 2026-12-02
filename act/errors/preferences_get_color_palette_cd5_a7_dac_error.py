from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PreferencesGetColorPaletteCd5A7DacErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PreferencesGetColorPaletteCd5A7DacError:
    def map(self, status_code: int, content: bytes) -> PreferencesGetColorPaletteCd5A7DacErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


preferences_get_color_palette_cd5_a7_dac_error_mapper: Final[
    ErrorMapper[PreferencesGetColorPaletteCd5A7DacErrorBody]
] = _PreferencesGetColorPaletteCd5A7DacError()
