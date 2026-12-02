from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ClearingTasks(str, Enum):
    """When clearing tasks."""

    GREY = "Grey"
    STRIKEOUT = "Strikeout"

    __str__ = str.__str__


ClearingTasksOrStr: TypeAlias = Annotated[ClearingTasks | str, open_enum_validator(ClearingTasks)]
