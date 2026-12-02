from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status1ActWebApiOpportunitiesApi(str, Enum):
    NONE = "None"
    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


Status1ActWebApiOpportunitiesApiOrStr: TypeAlias = Annotated[
    Status1ActWebApiOpportunitiesApi | str, open_enum_validator(Status1ActWebApiOpportunitiesApi)
]
