from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsPreferencesNameAffixSetting(SdkBaseModel):
    id: Optional[str] = UNSET
    """Affix type identifier."""

    name: Optional[str] = UNSET
    """Affix typ name."""

    items: Optional[list[str]] = UNSET
    """List of affix values."""


class ActWebApiModelsPreferencesNameAffixSettingDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    items: NotRequired[list[str]]
