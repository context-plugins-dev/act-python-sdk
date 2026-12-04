from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAddressActWebApiModelsCompaniesCompanyVariantUbgfaa(SdkBaseModel):
    """The company's shipping address."""

    line1: Optional[str] = UNSET
    """Primary street address"""

    line2: Optional[str] = UNSET
    """Secondary street address"""

    line3: Optional[str] = UNSET
    """Miscellaneous street address"""

    city: Optional[str] = UNSET
    """An inhabited place of greater size, population, or importance than a town or village."""

    state: Optional[str] = UNSET
    """A nation or territory considered as an organized political community under one government."""

    postal_code: Optional[str] = Field(default=UNSET, alias="postalCode")
    """A code of letters and digits added to a postal address to aid in the sorting of mail."""

    country: Optional[str] = UNSET
    """A nation with its own government, occupying a particular territory."""

    latitude: Optional[float] = UNSET
    """The angular distance of a place north or south of the earth's equator, or of a celestial object north or south of
    the celestial equator, usually expressed in degrees and minutes."""

    longitude: Optional[float] = UNSET
    """The angular distance of a place east or west of the meridian at Greenwich, England, or west of the standard
    meridian of a celestial object, usually expressed in degrees and minutes."""


class ActWebApiModelsAddressActWebApiModelsCompaniesCompanyVariantUbgfaaDict(TypedDict):
    line1: NotRequired[str]
    line2: NotRequired[str]
    line3: NotRequired[str]
    city: NotRequired[str]
    state: NotRequired[str]
    postal_code: NotRequired[str]
    country: NotRequired[str]
    latitude: NotRequired[float]
    longitude: NotRequired[float]
