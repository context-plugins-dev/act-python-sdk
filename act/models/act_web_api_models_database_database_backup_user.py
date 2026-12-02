from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsDatabaseDatabaseBackupUser(SdkBaseModel):
    """This model is used to create a database backup file."""

    username: Optional[str] = UNSET
    """An Act! user that has administrative privileges"""

    password: Optional[str] = UNSET
    """The password that will be used to secure the database basckup file."""


class ActWebApiModelsDatabaseDatabaseBackupUserDict(TypedDict):
    username: NotRequired[str]
    password: NotRequired[str]
