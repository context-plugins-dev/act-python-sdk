from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsAnalyticsTaskListActivity(SdkBaseModel):
    """Activity to display in user's analytics task list"""

    id: Optional[str] = UNSET
    """A unique identifier for the activity"""

    accessor_activity_id: Optional[str] = Field(default=UNSET, alias="accessorActivityId")
    """The unique id of the intersection between the accessor and the activity"""

    contact_count: Optional[int] = Field(default=UNSET, alias="contactCount")
    """The number of contacts associated with this activity"""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The start time of the activity"""

    regarding: Optional[str] = UNSET
    """The subject of the activity"""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The type of the activity"""

    type_id: Optional[int] = Field(default=UNSET, alias="typeId")
    """The numerical type of the activity"""

    priority: Optional[str] = UNSET
    """The priority of the activity"""

    scheduled_with: Optional[str] = Field(default=UNSET, alias="scheduledWith")
    """One or more of the contacts associated with the activity"""


class ActWebApiModelsAnalyticsTaskListActivityDict(TypedDict):
    id: NotRequired[str]
    accessor_activity_id: NotRequired[str]
    contact_count: NotRequired[int]
    start_time: NotRequired[RFC3339DateTime]
    regarding: NotRequired[str]
    type_: NotRequired[str]
    type_id: NotRequired[int]
    priority: NotRequired[str]
    scheduled_with: NotRequired[str]
