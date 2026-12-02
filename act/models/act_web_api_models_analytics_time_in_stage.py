from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAnalyticsTimeInStage(SdkBaseModel):
    """Describes information about the average time an opportunity is in a stage."""

    stage_id: Optional[str] = Field(default=UNSET, alias="stageId")
    """Unique identifier for the stage."""

    stage_name: Optional[str] = Field(default=UNSET, alias="stageName")
    """The name of the stage."""

    avg_days: Optional[float] = Field(default=UNSET, alias="avgDays")
    """The average time in stage (days)."""


class ActWebApiModelsAnalyticsTimeInStageDict(TypedDict):
    stage_id: NotRequired[str]
    stage_name: NotRequired[str]
    avg_days: NotRequired[float]
