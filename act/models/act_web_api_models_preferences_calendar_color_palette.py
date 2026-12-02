from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.name import NameOrStr


class ActWebApiModelsPreferencesCalendarColorPalette(SdkBaseModel):
    name: Optional[NameOrStr] = UNSET
    hex: Optional[str] = UNSET
    rgb: Optional[str] = UNSET
    """Stands for "Red Green Blue." RGB refers to three hues of light that can be mixed together to create different
    colors."""

    cmyk: Optional[str] = UNSET
    """Stands for "Cyan Magenta Yellow Black." These are the four basic colors used for printing color images."""

    hsv: Optional[str] = UNSET
    """HSV (hue, saturation, value)."""

    hsl: Optional[str] = UNSET
    """HSL (hue, saturation, lighting)."""


class ActWebApiModelsPreferencesCalendarColorPaletteDict(TypedDict):
    name: NotRequired[NameOrStr]
    hex: NotRequired[str]
    rgb: NotRequired[str]
    cmyk: NotRequired[str]
    hsv: NotRequired[str]
    hsl: NotRequired[str]
