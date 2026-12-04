from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_users_feature_set_act_web_api_models_users_feature import (
    ActWebApiModelsUsersFeatureSetActWebApiModelsUsersFeature,
    ActWebApiModelsUsersFeatureSetActWebApiModelsUsersFeatureDict,
)
from .enums.type_act_web_api_users_api import TypeActWebApiUsersApiOrStr


class ActWebApiModelsUsersFeature(SdkBaseModel):
    id: Optional[str] = UNSET
    """A unique identifier for the user's permission."""

    name: Optional[str] = UNSET
    """The static name of a feature (for lookup purposes)."""

    alias: Optional[str] = UNSET
    """The display name of a feature."""

    description: Optional[str] = UNSET
    """The display description of a feature."""

    is_allowed: Optional[bool] = Field(default=UNSET, alias="isAllowed")
    """Indicates whether the feature is currently allowed."""

    type_: Optional[TypeActWebApiUsersApiOrStr] = Field(default=UNSET, alias="type")
    """Gets or sets the feature type of the feature."""

    category: Optional[ActWebApiModelsUsersFeatureSetActWebApiModelsUsersFeature] = UNSET
    """The feature set of which this feature is a part."""


class ActWebApiModelsUsersFeatureDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    alias: NotRequired[str]
    description: NotRequired[str]
    is_allowed: NotRequired[bool]
    type_: NotRequired[TypeActWebApiUsersApiOrStr]
    category: NotRequired[ActWebApiModelsUsersFeatureSetActWebApiModelsUsersFeatureDict]
