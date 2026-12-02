from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TriggerEvent1(str, Enum):
    """The action that will trigger the webhook."""

    ALARMS = "Alarms"
    CREATED = "Created"
    UPDATED = "Updated"

    __str__ = str.__str__


TriggerEvent1OrStr: TypeAlias = Annotated[TriggerEvent1 | str, open_enum_validator(TriggerEvent1)]
