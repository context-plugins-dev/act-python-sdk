from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeYesNo(str, Enum):
    """The Act! field data type."""

    YES_NO = "YesNo"
    CHARACTER = "Character"
    INITIAL_CAPS = "InitialCaps"
    LOWERCASE = "Lowercase"
    UPPERCASE = "Uppercase"
    MEMO = "Memo"
    URL = "Url"
    NUMBER = "Number"
    CURRENCY = "Currency"
    DECIMAL = "Decimal"
    DATE = "Date"
    TIME = "Time"
    DATE_TIME = "DateTime"
    ANNUAL_EVENT = "AnnualEvent"
    PICTURE = "Picture"
    CALCULATED = "Calculated"
    EMAIL = "Email"
    PHONE = "Phone"
    ADDRESS = "Address"

    __str__ = str.__str__


TypeYesNoOrStr: TypeAlias = Annotated[TypeYesNo | str, open_enum_validator(TypeYesNo)]
