from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsActivitiesActivityPriority(SdkBaseModel):
    id: Optional[int] = UNSET
    """Gets the unique identifier"""

    name: Optional[str] = UNSET
    """Gets the textual name."""

    description: Optional[str] = UNSET
    """Gets brief description of this activity priority."""

    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    """Indicates that the priority is active."""


class ActWebApiModelsActivitiesActivityPriorityDict(TypedDict):
    id: NotRequired[int]
    name: NotRequired[str]
    description: NotRequired[str]
    is_active: NotRequired[bool]
