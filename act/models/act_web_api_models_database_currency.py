from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsDatabaseCurrency(SdkBaseModel):
    symbol: Optional[str] = UNSET
    description: Optional[str] = UNSET
    country: Optional[str] = UNSET
    code: Optional[str] = UNSET
    display_text: Optional[str] = Field(default=UNSET, alias="displayText")
    decimal_digits: Optional[int] = Field(default=UNSET, alias="decimalDigits")
    decimal_separator: Optional[str] = Field(default=UNSET, alias="decimalSeparator")
    group_separator: Optional[str] = Field(default=UNSET, alias="groupSeparator")
    negative_sign: Optional[str] = Field(default=UNSET, alias="negativeSign")
    percent_symbol: Optional[str] = Field(default=UNSET, alias="percentSymbol")


class ActWebApiModelsDatabaseCurrencyDict(TypedDict):
    symbol: NotRequired[str]
    description: NotRequired[str]
    country: NotRequired[str]
    code: NotRequired[str]
    display_text: NotRequired[str]
    decimal_digits: NotRequired[int]
    decimal_separator: NotRequired[str]
    group_separator: NotRequired[str]
    negative_sign: NotRequired[str]
    percent_symbol: NotRequired[str]
