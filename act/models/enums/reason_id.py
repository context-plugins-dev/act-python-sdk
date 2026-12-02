from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReasonId(str, Enum):
    """An identifier for the reason of the lock being applied."""

    GENERAL = "General"
    RESTORE = "Restore"
    DELETE = "Delete"
    REPAIR = "Repair"
    SCHEMA_CHANGES = "SchemaChanges"
    TIER_UPGRADE = "TierUpgrade"
    SCHEMA_UPDATE = "SchemaUpdate"
    MOVE_DATABASE = "MoveDatabase"

    __str__ = str.__str__


ReasonIdOrStr: TypeAlias = Annotated[ReasonId | str, open_enum_validator(ReasonId)]
