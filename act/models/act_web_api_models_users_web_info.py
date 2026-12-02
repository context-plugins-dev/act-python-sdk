from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_users_hyper_links import ActWebApiModelsUsersHyperLinks, ActWebApiModelsUsersHyperLinksDict


class ActWebApiModelsUsersWebInfo(SdkBaseModel):
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    hyper_links: Optional[list[ActWebApiModelsUsersHyperLinks]] = Field(default=UNSET, alias="hyperLinks")


class ActWebApiModelsUsersWebInfoDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    hyper_links: NotRequired[list[ActWebApiModelsUsersHyperLinksDict]]
