from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsPreferencesDuplicatesPreferences(SdkBaseModel):
    """Dup-checking preferences"""

    fields: Optional[str] = UNSET
    """List of selected indexes"""


class ActWebApiModelsPreferencesDuplicatesPreferencesDict(TypedDict):
    fields: NotRequired[str]
