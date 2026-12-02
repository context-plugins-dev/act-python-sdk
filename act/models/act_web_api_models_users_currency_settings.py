from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsUsersCurrencySettings(SdkBaseModel):
    symbol: Optional[str] = UNSET
    decimal_separator: Optional[str] = Field(default=UNSET, alias="decimalSeparator")
    group_separator: Optional[str] = Field(default=UNSET, alias="groupSeparator")
    symbol_position: Optional[str] = Field(default=UNSET, alias="symbolPosition")


class ActWebApiModelsUsersCurrencySettingsDict(TypedDict):
    symbol: NotRequired[str]
    decimal_separator: NotRequired[str]
    group_separator: NotRequired[str]
    symbol_position: NotRequired[str]
