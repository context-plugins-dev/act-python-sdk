from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_geographics_country1 import (
    ActWebApiModelsGeographicsCountry1,
    ActWebApiModelsGeographicsCountry1Dict,
)


class ActWebApiModelsGeographicsMask(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identifier (id) for this phone format mask."""

    country: Optional[ActWebApiModelsGeographicsCountry1] = UNSET
    """A territory where this phone format mask is uses."""

    default: Optional[bool] = UNSET
    """Indicates that this mask is the default phone format mask."""

    format: Optional[str] = UNSET
    """The mask that is used to format the phone number."""

    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    """Indicates that this mask is in an active state or not."""


class ActWebApiModelsGeographicsMaskDict(TypedDict):
    id: NotRequired[str]
    country: NotRequired[ActWebApiModelsGeographicsCountry1Dict]
    default: NotRequired[bool]
    format: NotRequired[str]
    is_active: NotRequired[bool]
