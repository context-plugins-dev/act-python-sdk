from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ShowForHistoryGetByGroupB093613F(str, Enum):
    ALL = "All"
    GROUP = "Group"
    GROUP_CONTACT = "GroupContact"

    __str__ = str.__str__


ShowForHistoryGetByGroupB093613FOrStr: TypeAlias = Annotated[
    ShowForHistoryGetByGroupB093613F | str, open_enum_validator(ShowForHistoryGetByGroupB093613F)
]
