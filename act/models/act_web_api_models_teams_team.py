from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_users_user_info import ActWebApiModelsUsersUserInfo, ActWebApiModelsUsersUserInfoDict


class ActWebApiModelsTeamsTeam(SdkBaseModel):
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    description: Optional[str] = UNSET
    roster: Optional[list[ActWebApiModelsUsersUserInfo]] = UNSET


class ActWebApiModelsTeamsTeamDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    roster: NotRequired[list[ActWebApiModelsUsersUserInfoDict]]
