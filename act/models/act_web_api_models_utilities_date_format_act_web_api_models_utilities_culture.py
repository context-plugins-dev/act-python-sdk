from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsUtilitiesDateFormatActWebApiModelsUtilitiesCulture(SdkBaseModel):
    """The Culture"""

    full_date_time_pattern: Optional[str] = Field(default=UNSET, alias="fullDateTimePattern")
    """Gets the custom format string for a long date and long time value."""

    long_date_pattern: Optional[str] = Field(default=UNSET, alias="longDatePattern")
    """Gets the custom format string for a long date value."""

    long_time_pattern: Optional[str] = Field(default=UNSET, alias="longTimePattern")
    """Gets the custom format string for a long time value."""

    short_date_pattern: Optional[str] = Field(default=UNSET, alias="shortDatePattern")
    """Gets the custom format string for a short date value."""

    short_time_pattern: Optional[str] = Field(default=UNSET, alias="shortTimePattern")
    """Gets the custom format string for a short time value."""

    sortable_date_time_pattern: Optional[str] = Field(default=UNSET, alias="sortableDateTimePattern")
    """Gets the custom format string for a sortable date and time value."""


class ActWebApiModelsUtilitiesDateFormatActWebApiModelsUtilitiesCultureDict(TypedDict):
    full_date_time_pattern: NotRequired[str]
    long_date_pattern: NotRequired[str]
    long_time_pattern: NotRequired[str]
    short_date_pattern: NotRequired[str]
    short_time_pattern: NotRequired[str]
    sortable_date_time_pattern: NotRequired[str]
