from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsPreferencesSalutationSetting(SdkBaseModel):
    """Salutation type input model."""

    code: Optional[str] = UNSET
    value: Optional[bool] = UNSET


class ActWebApiModelsPreferencesSalutationSettingDict(TypedDict):
    code: NotRequired[str]
    value: NotRequired[bool]
