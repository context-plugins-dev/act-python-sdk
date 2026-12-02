from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DataType(str, Enum):
    """The criteria value will be represented by this datatype."""

    ID_KEY = "IDKey"
    BOOLEAN = "Boolean"
    DATE_TIME = "DateTime"
    STRING = "String"
    NUMERIC = "Numeric"
    IMAGE = "Image"
    CALCULATED = "Calculated"
    MEMO = "Memo"
    ANNUAL_EVENT = "AnnualEvent"

    __str__ = str.__str__


DataTypeOrStr: TypeAlias = Annotated[DataType | str, open_enum_validator(DataType)]
