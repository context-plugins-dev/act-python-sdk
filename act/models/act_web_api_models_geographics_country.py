from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsGeographicsCountry(SdkBaseModel):
    """A nation with its own government, occupying a particular territory."""

    id: Optional[str] = UNSET
    """The unique identifier (id) for this country."""

    name: Optional[str] = UNSET
    """The country's given name."""


class ActWebApiModelsGeographicsCountryDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
