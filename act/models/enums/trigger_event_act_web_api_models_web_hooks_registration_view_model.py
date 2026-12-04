from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TriggerEventActWebApiModelsWebHooksRegistrationViewModel(str, Enum):
    """The action that will trigger the webhook."""

    ALARMS = "Alarms"
    CREATED = "Created"
    UPDATED = "Updated"

    __str__ = str.__str__


TriggerEventActWebApiModelsWebHooksRegistrationViewModelOrStr: TypeAlias = Annotated[
    TriggerEventActWebApiModelsWebHooksRegistrationViewModel | str,
    open_enum_validator(TriggerEventActWebApiModelsWebHooksRegistrationViewModel),
]
