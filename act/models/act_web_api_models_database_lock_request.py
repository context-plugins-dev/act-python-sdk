from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reason import ReasonOrStr


class ActWebApiModelsDatabaseLockRequest(SdkBaseModel):
    """The request model when posting a database lock."""

    comments: Optional[str] = UNSET
    """A brief description for the database lock."""

    delay_until_lock: Optional[int] = Field(default=UNSET, alias="delayUntilLock")
    """The number of minutes to delay before a lock is placed on the database."""

    reason: Optional[ReasonOrStr] = UNSET
    """The reason for the lock."""


class ActWebApiModelsDatabaseLockRequestDict(TypedDict):
    comments: NotRequired[str]
    delay_until_lock: NotRequired[int]
    reason: NotRequired[ReasonOrStr]
