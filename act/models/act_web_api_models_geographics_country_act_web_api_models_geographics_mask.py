from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsGeographicsCountryActWebApiModelsGeographicsMask(SdkBaseModel):
    """A territory where this phone format mask is uses."""

    id: Optional[str] = UNSET
    """The unique identifier (id) for this country."""

    name: Optional[str] = UNSET
    """The country's given name."""


class ActWebApiModelsGeographicsCountryActWebApiModelsGeographicsMaskDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
