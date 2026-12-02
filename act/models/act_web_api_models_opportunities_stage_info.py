from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsOpportunitiesStageInfo(SdkBaseModel):
    """A class describes the stage of a particular {act.web.api.models.Opportunities.Opportunity} object."""

    name: Optional[str] = UNSET
    """The name of the stage."""

    description: Optional[str] = UNSET
    """The description of the stage."""

    probability: Optional[int] = UNSET
    """The probability of the stage."""

    number: Optional[int] = UNSET
    """The order of the stage progresses throw the process lifecycle."""


class ActWebApiModelsOpportunitiesStageInfoDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    probability: NotRequired[int]
    number: NotRequired[int]
