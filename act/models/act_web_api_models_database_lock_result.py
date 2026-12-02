from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.lock_type_id import LockTypeIdOrStr
from .enums.reason_id import ReasonIdOrStr


class ActWebApiModelsDatabaseLockResult(SdkBaseModel):
    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """The user identifier that is requesting a database lock."""

    username: Optional[str] = UNSET
    """The user's name."""

    lock_type_id: Optional[LockTypeIdOrStr] = Field(default=UNSET, alias="lockTypeId")
    """An identifier for the type of lock being applied."""

    lock_type: Optional[str] = Field(default=UNSET, alias="lockType")
    """The name of the locking type."""

    reason_id: Optional[ReasonIdOrStr] = Field(default=UNSET, alias="reasonId")
    """An identifier for the reason of the lock being applied."""

    reason: Optional[str] = UNSET
    """The name of the locking reason."""

    issued: Optional[RFC3339DateTime] = UNSET
    """The datetime that the database lock was requested."""

    effective: Optional[RFC3339DateTime] = UNSET
    """The datetime that the database lock was applied or will be applied."""

    apply_lock_in: Optional[str] = Field(default=UNSET, alias="applyLockIn")
    """Amount of time until a database lock is applied."""

    comments: Optional[str] = UNSET
    """A brief description for the database lock."""


class ActWebApiModelsDatabaseLockResultDict(TypedDict):
    user_id: NotRequired[str]
    username: NotRequired[str]
    lock_type_id: NotRequired[LockTypeIdOrStr]
    lock_type: NotRequired[str]
    reason_id: NotRequired[ReasonIdOrStr]
    reason: NotRequired[str]
    issued: NotRequired[RFC3339DateTime]
    effective: NotRequired[RFC3339DateTime]
    apply_lock_in: NotRequired[str]
    comments: NotRequired[str]
