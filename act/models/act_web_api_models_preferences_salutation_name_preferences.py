from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_preferences_name_affix_setting import (
    ActWebApiModelsPreferencesNameAffixSetting,
    ActWebApiModelsPreferencesNameAffixSettingDict,
)
from .act_web_api_models_preferences_salutation_setting import (
    ActWebApiModelsPreferencesSalutationSetting,
    ActWebApiModelsPreferencesSalutationSettingDict,
)


class ActWebApiModelsPreferencesSalutationNamePreferences(SdkBaseModel):
    name_affix_settings: Optional[list[ActWebApiModelsPreferencesNameAffixSetting]] = Field(
        default=UNSET, alias="nameAffixSettings"
    )
    """List of affix types and values."""

    salutation_settings: Optional[list[ActWebApiModelsPreferencesSalutationSetting]] = Field(
        default=UNSET, alias="salutationSettings"
    )
    """List of salutation types."""

    auto_show_dialog: Optional[bool] = Field(default=UNSET, alias="autoShowDialog")


class ActWebApiModelsPreferencesSalutationNamePreferencesDict(TypedDict):
    name_affix_settings: NotRequired[list[ActWebApiModelsPreferencesNameAffixSettingDict]]
    salutation_settings: NotRequired[list[ActWebApiModelsPreferencesSalutationSettingDict]]
    auto_show_dialog: NotRequired[bool]
