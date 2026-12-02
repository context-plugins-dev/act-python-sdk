from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeActWebApiMetadataInfoApi(str, Enum):
    """The picklist data type."""

    CHARACTER = "Character"
    CURRENCY = "Currency"
    NUMBER = "Number"
    DECIMAL = "Decimal"

    __str__ = str.__str__


TypeActWebApiMetadataInfoApiOrStr: TypeAlias = Annotated[
    TypeActWebApiMetadataInfoApi | str, open_enum_validator(TypeActWebApiMetadataInfoApi)
]
