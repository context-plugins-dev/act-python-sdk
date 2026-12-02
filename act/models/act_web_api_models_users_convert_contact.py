from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_users_permission import ActWebApiModelsUsersPermission, ActWebApiModelsUsersPermissionDict
from .enums.status_act_web_api_users_api import StatusActWebApiUsersApiOrStr


class ActWebApiModelsUsersConvertContact(SdkBaseModel):
    """Create a new user account"""

    username: Optional[str] = UNSET
    """A unique login id"""

    password: Optional[str] = UNSET
    """The password used to login"""

    role_name: Optional[str] = Field(default=UNSET, alias="roleName")
    status: Optional[StatusActWebApiUsersApiOrStr] = UNSET
    must_change_password: Optional[bool] = Field(default=UNSET, alias="mustChangePassword")
    can_change_password: Optional[bool] = Field(default=UNSET, alias="canChangePassword")
    password_expires: Optional[bool] = Field(default=UNSET, alias="passwordExpires")
    permissions: Optional[list[ActWebApiModelsUsersPermission]] = UNSET


class ActWebApiModelsUsersConvertContactDict(TypedDict):
    username: NotRequired[str]
    password: NotRequired[str]
    role_name: NotRequired[str]
    status: NotRequired[StatusActWebApiUsersApiOrStr]
    must_change_password: NotRequired[bool]
    can_change_password: NotRequired[bool]
    password_expires: NotRequired[bool]
    permissions: NotRequired[list[ActWebApiModelsUsersPermissionDict]]
