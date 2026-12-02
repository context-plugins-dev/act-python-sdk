from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsDatabaseNewDatabaseRequest(SdkBaseModel):
    """The database name must begin with a letter, consists only of letters, numbers, and underscore characters."""

    database_name: str = Field(alias="databaseName")
    """Database name (no spaces, punctuation, and must begin with a letter) Maximum length is 32 characters."""

    username: str
    """The database administrator"""

    password: str
    """The database administrator's password."""

    shared: Optional[bool] = UNSET
    """Database will be a shared"""

    currency: Optional[str] = UNSET
    """The currency format that will be used (default if not supplied).
                api/multilanguage/currencies -- (DisplayText)"""


class ActWebApiModelsDatabaseNewDatabaseRequestDict(TypedDict):
    database_name: str
    username: str
    password: str
    shared: NotRequired[bool]
    currency: NotRequired[str]
