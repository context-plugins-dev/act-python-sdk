from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LockTypeId(str, Enum):
    """An identifier for the type of lock being applied."""

    UNLOCK = "UNLOCK"
    PENDING_LOCK = "PENDING_LOCK"
    LOCK = "LOCK"

    __str__ = str.__str__


LockTypeIdOrStr: TypeAlias = Annotated[LockTypeId | str, open_enum_validator(LockTypeId)]
