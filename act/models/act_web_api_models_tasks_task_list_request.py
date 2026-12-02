from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsTasksTaskListRequest(SdkBaseModel):
    """Creates a history when clearing an activity"""

    tasks: Optional[list[str]] = UNSET
    """List of tasks identifiers."""


class ActWebApiModelsTasksTaskListRequestDict(TypedDict):
    tasks: NotRequired[list[str]]
