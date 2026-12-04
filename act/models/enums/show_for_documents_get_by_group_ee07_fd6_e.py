from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ShowForDocumentsGetByGroupEe07Fd6E(str, Enum):
    ALL = "All"
    GROUP = "Group"
    GROUP_CONTACT = "GroupContact"

    __str__ = str.__str__


ShowForDocumentsGetByGroupEe07Fd6EOrStr: TypeAlias = Annotated[
    ShowForDocumentsGetByGroupEe07Fd6E | str, open_enum_validator(ShowForDocumentsGetByGroupEe07Fd6E)
]
