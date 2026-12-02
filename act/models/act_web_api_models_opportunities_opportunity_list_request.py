from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsOpportunitiesOpportunityListRequest(SdkBaseModel):
    """Assign opportunities request model."""

    opportunities: Optional[list[str]] = UNSET
    """List of opportunity identifiers."""


class ActWebApiModelsOpportunitiesOpportunityListRequestDict(TypedDict):
    opportunities: NotRequired[list[str]]
