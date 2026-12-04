from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_utilities_date_format_act_web_api_models_utilities_culture import (
    ActWebApiModelsUtilitiesDateFormatActWebApiModelsUtilitiesCulture,
    ActWebApiModelsUtilitiesDateFormatActWebApiModelsUtilitiesCultureDict,
)


class ActWebApiModelsUtilitiesCulture(SdkBaseModel):
    """Provides information about the current culture."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """Gets the full localized culture name."""

    name: Optional[str] = UNSET
    """Gets the culture name in the format languagecode2-country/regioncode2."""

    native_name: Optional[str] = Field(default=UNSET, alias="nativeName")
    """Gets the culture name, consisting of the language, the country/region, and the optional script, that the culture
    is set to display."""

    three_letter_iso_language_name: Optional[str] = Field(default=UNSET, alias="threeLetterISOLanguageName")
    """Gets the ISO 639-2 three-letter code for the language of the current System.Globalization.CultureInfo."""

    two_letter_iso_language_name: Optional[str] = Field(default=UNSET, alias="twoLetterISOLanguageName")
    """Gets the ISO 639-1 two-letter code for the language of the current System.Globalization.CultureInfo."""

    date_time_format: Optional[ActWebApiModelsUtilitiesDateFormatActWebApiModelsUtilitiesCulture] = Field(
        default=UNSET, alias="dateTimeFormat"
    )
    """The Culture"""


class ActWebApiModelsUtilitiesCultureDict(TypedDict):
    display_name: NotRequired[str]
    name: NotRequired[str]
    native_name: NotRequired[str]
    three_letter_iso_language_name: NotRequired[str]
    two_letter_iso_language_name: NotRequired[str]
    date_time_format: NotRequired[ActWebApiModelsUtilitiesDateFormatActWebApiModelsUtilitiesCultureDict]
