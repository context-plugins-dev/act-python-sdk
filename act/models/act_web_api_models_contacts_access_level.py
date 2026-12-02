from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_users_accessor import ActWebApiModelsUsersAccessor, ActWebApiModelsUsersAccessorDict
from .enums.type import TypeOrStr


class ActWebApiModelsContactsAccessLevel(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")
    """Defines the entity's access level."""

    accessors: Optional[list[ActWebApiModelsUsersAccessor]] = UNSET
    """The accessors that have been selected for limited access."""


class ActWebApiModelsContactsAccessLevelDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    accessors: NotRequired[list[ActWebApiModelsUsersAccessorDict]]
