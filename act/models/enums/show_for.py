from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ShowFor(str, Enum):
    ALL = "All"
    COMPANY = "Company"
    COMPANY_CONTACT = "CompanyContact"

    __str__ = str.__str__


ShowForOrStr: TypeAlias = Annotated[ShowFor | str, open_enum_validator(ShowFor)]
