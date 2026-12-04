from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ShowForNotesGetByGroup032215Ff(str, Enum):
    ALL = "All"
    GROUP = "Group"
    GROUP_CONTACT = "GroupContact"

    __str__ = str.__str__


ShowForNotesGetByGroup032215FfOrStr: TypeAlias = Annotated[
    ShowForNotesGetByGroup032215Ff | str, open_enum_validator(ShowForNotesGetByGroup032215Ff)
]
