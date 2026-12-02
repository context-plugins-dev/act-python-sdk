from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeActWebApiUsersApi(str, Enum):
    """Gets or sets the feature type of the feature."""

    CREATE_EDIT = "CreateEdit"
    DELETE_MY = "DeleteMy"
    DELETE_OTHER = "DeleteOther"
    MANAGER_OTHER = "ManagerOther"
    OTHER = "Other"

    __str__ = str.__str__


TypeActWebApiUsersApiOrStr: TypeAlias = Annotated[
    TypeActWebApiUsersApi | str, open_enum_validator(TypeActWebApiUsersApi)
]
