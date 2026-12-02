from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TriggerEvent(str, Enum):
    """WebhookRequest action on the monitored table."""

    ALARMS = "Alarms"
    CREATED = "Created"
    UPDATED = "Updated"

    __str__ = str.__str__


TriggerEventOrStr: TypeAlias = Annotated[TriggerEvent | str, open_enum_validator(TriggerEvent)]
