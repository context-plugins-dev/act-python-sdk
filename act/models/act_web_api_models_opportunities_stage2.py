from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_opportunities_process2 import (
    ActWebApiModelsOpportunitiesProcess2,
    ActWebApiModelsOpportunitiesProcess2Dict,
)


class ActWebApiModelsOpportunitiesStage2(SdkBaseModel):
    """The stage of the opportunity."""

    id: Optional[str] = UNSET
    """Gets the unique identifier of the stage."""

    name: Optional[str] = UNSET
    """Gets/Sets the name of the stage."""

    description: Optional[str] = UNSET
    """Gets/Sets the description of the stage."""

    probability: Optional[int] = UNSET
    """Gets/Sets the probability of the stage."""

    number: Optional[int] = UNSET
    """The order of the stage progresses throw the process lifecycle."""

    process: Optional[ActWebApiModelsOpportunitiesProcess2] = UNSET
    """Represents the current process for a given opportunity"""


class ActWebApiModelsOpportunitiesStage2Dict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    probability: NotRequired[int]
    number: NotRequired[int]
    process: NotRequired[ActWebApiModelsOpportunitiesProcess2Dict]
