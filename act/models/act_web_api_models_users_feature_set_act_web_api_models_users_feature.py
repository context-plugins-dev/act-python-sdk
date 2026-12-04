from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsUsersFeatureSetActWebApiModelsUsersFeature(SdkBaseModel):
    """The feature set of which this feature is a part."""

    id: Optional[str] = UNSET
    """A unique identifier for the featureSet."""

    name: Optional[str] = UNSET
    """The static name of a featureSet (for lookup purposes)."""

    alias: Optional[str] = UNSET
    """The display name of a featureSet."""

    description: Optional[str] = UNSET
    """The display description of a featureSet."""


class ActWebApiModelsUsersFeatureSetActWebApiModelsUsersFeatureDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    alias: NotRequired[str]
    description: NotRequired[str]
