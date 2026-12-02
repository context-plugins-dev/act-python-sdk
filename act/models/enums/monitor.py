from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Monitor(str, Enum):
    """The entity the webhook will monitor."""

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


MonitorOrStr: TypeAlias = Annotated[Monitor | str, open_enum_validator(Monitor)]
