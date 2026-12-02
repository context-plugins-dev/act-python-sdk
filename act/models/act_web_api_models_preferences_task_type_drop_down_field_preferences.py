from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsPreferencesTaskTypeDropDownFieldPreferences(SdkBaseModel):
    """Describe activity type fields preferences."""

    code: Optional[str] = UNSET
    """Field type."""

    value: Optional[bool] = UNSET
    """Display drop-down to this field."""


class ActWebApiModelsPreferencesTaskTypeDropDownFieldPreferencesDict(TypedDict):
    code: NotRequired[str]
    value: NotRequired[bool]
