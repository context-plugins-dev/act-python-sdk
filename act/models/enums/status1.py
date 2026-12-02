from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status1(str, Enum):
    """This gets/sets the opportunity status (0 = Open, 1 = Won, 2 = Lost, or 3 = inactive)."""

    OPEN = "Open"
    WON = "Won"
    LOST = "Lost"
    INACTIVE = "Inactive"

    __str__ = str.__str__


Status1OrStr: TypeAlias = Annotated[Status1 | str, open_enum_validator(Status1)]
