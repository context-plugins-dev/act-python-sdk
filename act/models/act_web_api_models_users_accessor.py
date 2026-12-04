from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type_act_web_api_models_users_accessor import TypeActWebApiModelsUsersAccessorOrStr


class ActWebApiModelsUsersAccessor(SdkBaseModel):
    """The user/team that is granted access."""

    id: Optional[str] = UNSET
    """Unique identifier for the accessor/user id"""

    type_: Optional[TypeActWebApiModelsUsersAccessorOrStr] = Field(default=UNSET, alias="type")
    """The type of accessor (User = 1 or Team = 2)"""

    name: Optional[str] = UNSET
    """The name of the accessor"""


class ActWebApiModelsUsersAccessorDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[TypeActWebApiModelsUsersAccessorOrStr]
    name: NotRequired[str]
