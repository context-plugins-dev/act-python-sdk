from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsTasksClearResultType(SdkBaseModel):
    id: Optional[int] = UNSET
    """This unique identifier (HistoryTypeId) for a given history type."""

    name: Optional[str] = UNSET
    """This defines the type of history event at which it will be known."""


class ActWebApiModelsTasksClearResultTypeDict(TypedDict):
    id: NotRequired[int]
    name: NotRequired[str]
