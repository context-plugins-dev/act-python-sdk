from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_utilities_culture import ActWebApiModelsUtilitiesCulture, ActWebApiModelsUtilitiesCultureDict


class ActWebApiModelsUtilitiesSystemInfo(SdkBaseModel):
    """Provides system information about the API"""

    api_version: Optional[str] = Field(default=UNSET, alias="apiVersion")
    """The API version."""

    sdk_version: Optional[str] = Field(default=UNSET, alias="sdkVersion")
    """The Act! SDK version."""

    update: Optional[int] = UNSET
    """The Act! Update version."""

    culture: Optional[ActWebApiModelsUtilitiesCulture] = UNSET
    """Provides information about the current culture."""


class ActWebApiModelsUtilitiesSystemInfoDict(TypedDict):
    api_version: NotRequired[str]
    sdk_version: NotRequired[str]
    update: NotRequired[int]
    culture: NotRequired[ActWebApiModelsUtilitiesCultureDict]
