from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_opportunities_stage import (
    ActWebApiModelsOpportunitiesStage,
    ActWebApiModelsOpportunitiesStageDict,
)
from .enums.status_act_web_api_groups_api import StatusActWebApiGroupsApiOrStr


class ActWebApiModelsOpportunitiesProcessActWebApiModelsOpportunitiesStage(SdkBaseModel):
    """Represents the current process for a given opportunity"""

    id: Optional[str] = UNSET
    """Gets the unique identifier of the process."""

    name: Optional[str] = UNSET
    """The name of the process."""

    description: Optional[str] = UNSET
    """The description of the process."""

    status: Optional[StatusActWebApiGroupsApiOrStr] = UNSET
    """The description of the process."""

    stages_count: Optional[int] = Field(default=UNSET, alias="stagesCount")
    """Count of stages of current process"""

    stages: Optional[list[ActWebApiModelsOpportunitiesStage]] = UNSET
    """Customized stages for the new process"""


class ActWebApiModelsOpportunitiesProcessActWebApiModelsOpportunitiesStageDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusActWebApiGroupsApiOrStr]
    stages_count: NotRequired[int]
    stages: NotRequired[list[ActWebApiModelsOpportunitiesStageDict]]
