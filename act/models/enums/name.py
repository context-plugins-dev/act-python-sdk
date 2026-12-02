from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Name(str, Enum):
    GREEN = "Green"
    ORANGE = "Orange"
    PURPLE = "Purple"
    PLUM = "Plum"
    BLUE = "Blue"
    YELLOW = "Yellow"
    RASPBERRY = "Raspberry"
    EMERALD = "Emerald"
    DARK_BLUE = "DarkBlue"
    GRAPE = "Grape"

    __str__ = str.__str__


NameOrStr: TypeAlias = Annotated[Name | str, open_enum_validator(Name)]
