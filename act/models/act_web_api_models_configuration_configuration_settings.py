from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsConfigurationConfigurationSettings(SdkBaseModel):
    """This class defines a generic view settings."""

    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """The unique identifier (id) the user."""

    settings_definition: Optional[str] = Field(default=UNSET, alias="settingsDefinition")
    """The configuration schema definitions file (XML|Json)"""


class ActWebApiModelsConfigurationConfigurationSettingsDict(TypedDict):
    user_id: NotRequired[str]
    settings_definition: NotRequired[str]
