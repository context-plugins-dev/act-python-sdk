from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAnalyticsOpportunityStageCount(SdkBaseModel):
    stage_id: Optional[str] = Field(default=UNSET, alias="stageId")
    """A unique identifier that represents the stage of the opportunity."""

    stage_name: Optional[str] = Field(default=UNSET, alias="stageName")
    """The name of the stage that the opportunity is in."""

    value: Optional[float] = UNSET
    """The total cost of the product or services."""

    count: Optional[int] = UNSET
    """Total number of opportunties in this stage."""

    ordinal: Optional[int] = UNSET


class ActWebApiModelsAnalyticsOpportunityStageCountDict(TypedDict):
    stage_id: NotRequired[str]
    stage_name: NotRequired[str]
    value: NotRequired[float]
    count: NotRequired[int]
    ordinal: NotRequired[int]
