from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PhoneFormat(str, Enum):
    NONE = "None"
    E164 = "E164"

    __str__ = str.__str__


PhoneFormatOrStr: TypeAlias = Annotated[PhoneFormat | str, open_enum_validator(PhoneFormat)]
