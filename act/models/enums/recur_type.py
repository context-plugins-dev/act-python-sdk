from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecurType(str, Enum):
    """Represents a unit of time used to separate recurences (i.e. Daily, Weekly, Monthly, Yearly)."""

    NONE = "None"
    DAILY = "Daily"
    WEEKLY = "Weekly"
    MONTHLY = "Monthly"
    YEARLY = "Yearly"

    __str__ = str.__str__


RecurTypeOrStr: TypeAlias = Annotated[RecurType | str, open_enum_validator(RecurType)]
