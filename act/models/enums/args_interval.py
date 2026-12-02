from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ArgsInterval(str, Enum):
    DAILY = "Daily"
    WEEKLY = "Weekly"
    MONTHLY = "Monthly"
    QUARTERLY = "Quarterly"
    YEARLY = "Yearly"

    __str__ = str.__str__


ArgsIntervalOrStr: TypeAlias = Annotated[ArgsInterval | str, open_enum_validator(ArgsInterval)]
