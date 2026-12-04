from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MonitorActWebApiModelsWebHooksRegistrationViewModel(str, Enum):
    """The entity that the webhook will monitor and raise events for."""

    ACTIVITIES = "Activities"
    COMPANIES = "Companies"
    CONTACTS = "Contacts"
    FIELDS = "Fields"
    GROUPS = "Groups"
    HISTORY = "History"
    OPPORTUNITIES = "Opportunities"
    PRODUCTS = "Products"
    CUSTOM = "Custom"

    __str__ = str.__str__


MonitorActWebApiModelsWebHooksRegistrationViewModelOrStr: TypeAlias = Annotated[
    MonitorActWebApiModelsWebHooksRegistrationViewModel | str,
    open_enum_validator(MonitorActWebApiModelsWebHooksRegistrationViewModel),
]
