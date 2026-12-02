from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_users_permission import ActWebApiModelsUsersPermission, ActWebApiModelsUsersPermissionDict
from .enums.status_act_web_api_users_api import StatusActWebApiUsersApiOrStr


class ActWebApiModelsUsersNewUser(SdkBaseModel):
    """Create a new user account"""

    username: Optional[str] = UNSET
    """A unique login id"""

    password: Optional[str] = UNSET
    """The password used to login"""

    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    """Represents the first name of a contact name."""

    middle_name: Optional[str] = Field(default=UNSET, alias="middleName")
    """Represents the middle name of a contact name."""

    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    """Represents the last name of a contact name."""

    name_prefix: Optional[str] = Field(default=UNSET, alias="namePrefix")
    """Represents the first name prefix of a contact name."""

    name_suffix: Optional[str] = Field(default=UNSET, alias="nameSuffix")
    """Represents the suffix of a contact name."""

    full_name: Optional[str] = Field(default=UNSET, alias="fullName")
    """The first name, any middle names, and surname of a contact. This may also include name prefixes and sufixes that
    are defined within Act!"""

    salutation: Optional[str] = UNSET
    """Represents the salutation of the contact name"""

    role_name: Optional[str] = Field(default=UNSET, alias="roleName")
    status: Optional[StatusActWebApiUsersApiOrStr] = UNSET
    must_change_password: Optional[bool] = Field(default=UNSET, alias="mustChangePassword")
    can_change_password: Optional[bool] = Field(default=UNSET, alias="canChangePassword")
    password_expires: Optional[bool] = Field(default=UNSET, alias="passwordExpires")
    permissions: Optional[list[ActWebApiModelsUsersPermission]] = UNSET


class ActWebApiModelsUsersNewUserDict(TypedDict):
    username: NotRequired[str]
    password: NotRequired[str]
    first_name: NotRequired[str]
    middle_name: NotRequired[str]
    last_name: NotRequired[str]
    name_prefix: NotRequired[str]
    name_suffix: NotRequired[str]
    full_name: NotRequired[str]
    salutation: NotRequired[str]
    role_name: NotRequired[str]
    status: NotRequired[StatusActWebApiUsersApiOrStr]
    must_change_password: NotRequired[bool]
    can_change_password: NotRequired[bool]
    password_expires: NotRequired[bool]
    permissions: NotRequired[list[ActWebApiModelsUsersPermissionDict]]
