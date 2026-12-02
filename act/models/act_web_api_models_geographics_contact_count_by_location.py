from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsGeographicsContactCountByLocation(SdkBaseModel):
    """A nation with its own government, occupying a particular territory."""

    country_name: Optional[str] = Field(default=UNSET, alias="countryName")
    """A nation with its own government, occupying a particular territory."""

    postal_code: Optional[str] = Field(default=UNSET, alias="postalCode")
    """A code of letters and digits added to a postal address to aid in the sorting of mail."""

    latitude: Optional[float] = UNSET
    """The angular distance of a place north or south of the earth's equator, or of a celestial object north or south of
    the celestial equator, usually expressed in degrees and minutes."""

    longitude: Optional[float] = UNSET
    """The angular distance of a place east or west of the meridian at Greenwich, England, or west of the standard
    meridian of a celestial object, usually expressed in degrees and minutes."""

    contact_count: Optional[int] = Field(default=UNSET, alias="contactCount")
    """Total number of contacts for a given location."""


class ActWebApiModelsGeographicsContactCountByLocationDict(TypedDict):
    country_name: NotRequired[str]
    postal_code: NotRequired[str]
    latitude: NotRequired[float]
    longitude: NotRequired[float]
    contact_count: NotRequired[int]
