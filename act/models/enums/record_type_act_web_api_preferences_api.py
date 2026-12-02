from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RecordTypeActWebApiPreferencesApi(str, Enum):
    CONTACT = "Contact"
    COMPANY = "Company"
    GROUP = "Group"

    __str__ = str.__str__


RecordTypeActWebApiPreferencesApiOrStr: TypeAlias = Annotated[
    RecordTypeActWebApiPreferencesApi | str, open_enum_validator(RecordTypeActWebApiPreferencesApi)
]
