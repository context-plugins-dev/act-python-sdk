from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Reason(str, Enum):
    """The reason for the lock."""

    GENERAL = "General"
    RESTORE = "Restore"
    SCHEMA_CHANGES = "SchemaChanges"

    __str__ = str.__str__


ReasonOrStr: TypeAlias = Annotated[Reason | str, open_enum_validator(Reason)]
