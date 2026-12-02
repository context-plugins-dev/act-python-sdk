from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_opportunities_stage_info import (
    ActWebApiModelsOpportunitiesStageInfo,
    ActWebApiModelsOpportunitiesStageInfoDict,
)
from .enums.status1_act_web_api_opportunities_api import Status1ActWebApiOpportunitiesApiOrStr


class ActWebApiModelsOpportunitiesProcessRequest(SdkBaseModel):
    """The current process for a given opportunity."""

    name: Optional[str] = UNSET
    """The name of the process."""

    status: Optional[Status1ActWebApiOpportunitiesApiOrStr] = UNSET
    description: Optional[str] = UNSET
    """The description of the process."""

    stages: Optional[list[ActWebApiModelsOpportunitiesStageInfo]] = UNSET
    """Customized stages for the new process."""


class ActWebApiModelsOpportunitiesProcessRequestDict(TypedDict):
    name: NotRequired[str]
    status: NotRequired[Status1ActWebApiOpportunitiesApiOrStr]
    description: NotRequired[str]
    stages: NotRequired[list[ActWebApiModelsOpportunitiesStageInfoDict]]
