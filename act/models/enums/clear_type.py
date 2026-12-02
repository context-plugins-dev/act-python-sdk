from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ClearType(str, Enum):
    OTHER = "OTHER"
    COMPLETED = "COMPLETED"
    NOTCOMPLETED = "NOTCOMPLETED"
    ERASED = "ERASED"

    __str__ = str.__str__


ClearTypeOrStr: TypeAlias = Annotated[ClearType | str, open_enum_validator(ClearType)]
