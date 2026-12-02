from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsGroupsGroupListRequest(SdkBaseModel):
    """Assign group request model."""

    groups: Optional[list[str]] = UNSET
    """List of group identifiers."""


class ActWebApiModelsGroupsGroupListRequestDict(TypedDict):
    groups: NotRequired[list[str]]
