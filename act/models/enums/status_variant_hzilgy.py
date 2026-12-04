from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantHzilgy(str, Enum):
    NONE = "None"
    ACTIVE = "Active"
    INACTIVE = "Inactive"

    __str__ = str.__str__


StatusVariantHzilgyOrStr: TypeAlias = Annotated[StatusVariantHzilgy | str, open_enum_validator(StatusVariantHzilgy)]
