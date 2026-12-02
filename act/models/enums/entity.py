from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Entity(str, Enum):
    """The record type is the entity (Company, Contact, Group, Opportunity) that the layout definition represents."""

    CONTACT = "Contact"
    COMPANY = "Company"
    GROUP = "Group"
    OPPORTUNITY = "Opportunity"
    PRODUCT = "Product"

    __str__ = str.__str__


EntityOrStr: TypeAlias = Annotated[Entity | str, open_enum_validator(Entity)]
