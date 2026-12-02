from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FieldType(str, Enum):
    """The datatype of the fields being used in the calculated field (Currency, Decimal, Number)."""

    NUMBER = "Number"
    CURRENCY = "Currency"
    DECIMAL = "Decimal"

    __str__ = str.__str__


FieldTypeOrStr: TypeAlias = Annotated[FieldType | str, open_enum_validator(FieldType)]
