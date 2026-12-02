from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusActWebApiGroupsApi(str, Enum):
    """The description of the process."""

    NONE = "None"
    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


StatusActWebApiGroupsApiOrStr: TypeAlias = Annotated[
    StatusActWebApiGroupsApi | str, open_enum_validator(StatusActWebApiGroupsApi)
]
