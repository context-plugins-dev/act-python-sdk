from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusActWebApiUsersApi(str, Enum):
    ACTIVE = "Active"
    INACTIVE = "Inactive"
    DELETED = "Deleted"

    __str__ = str.__str__


StatusActWebApiUsersApiOrStr: TypeAlias = Annotated[
    StatusActWebApiUsersApi | str, open_enum_validator(StatusActWebApiUsersApi)
]
