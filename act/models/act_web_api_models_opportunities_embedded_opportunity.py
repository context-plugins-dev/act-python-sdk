from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsOpportunitiesEmbeddedOpportunity(SdkBaseModel):
    """An opportunity entity that displayed as a sub-child to a parent entity."""

    id: Optional[str] = UNSET
    """Gets a unique identifier (id) for a given opportunity."""

    name: Optional[str] = UNSET
    """Gets the name of the opportunity."""


class ActWebApiModelsOpportunitiesEmbeddedOpportunityDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
