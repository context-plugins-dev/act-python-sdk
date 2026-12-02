from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ShowFor1(str, Enum):
    ALL = "All"
    GROUP = "Group"
    GROUP_CONTACT = "GroupContact"

    __str__ = str.__str__


ShowFor1OrStr: TypeAlias = Annotated[ShowFor1 | str, open_enum_validator(ShowFor1)]
