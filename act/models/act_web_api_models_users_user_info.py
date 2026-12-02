from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsUsersUserInfo(SdkBaseModel):
    id: Optional[str] = UNSET
    username: Optional[str] = UNSET
    role: Optional[str] = UNSET
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    email: Optional[str] = UNSET
    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    last_log_on_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastLogOnDate")
    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    status: Optional[str] = UNSET


class ActWebApiModelsUsersUserInfoDict(TypedDict):
    id: NotRequired[str]
    username: NotRequired[str]
    role: NotRequired[str]
    display_name: NotRequired[str]
    email: NotRequired[str]
    first_name: NotRequired[str]
    last_log_on_date: NotRequired[RFC3339DateTime]
    last_name: NotRequired[str]
    status: NotRequired[str]
