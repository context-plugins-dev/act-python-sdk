from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsActivitiesAlarmedActivity(SdkBaseModel):
    """Represents an activity with an active alarm."""

    id: Optional[str] = UNSET
    """A composite identifier combining the activity ID and occurrence date (activityId + MMddyyyy)."""

    activity_id: Optional[str] = Field(default=UNSET, alias="activityID")
    """The unique identifier of the underlying activity."""

    accessor_id: Optional[str] = Field(default=UNSET, alias="accessorId")
    """The unique identifier of the accessor-specific activity instance."""

    subject: Optional[str] = UNSET
    """A description of the action to be completed."""

    activity_type_id: Optional[int] = Field(default=UNSET, alias="activityTypeId")
    """The activity type identifier."""

    activity_type_name: Optional[str] = Field(default=UNSET, alias="activityTypeName")
    """The activity type name (e.g. Call, Meeting, To-do)."""

    banner_color: Optional[str] = Field(default=UNSET, alias="bannerColor")
    """The banner color associated with the activity type."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The activity occurrence time in the server's local timezone."""

    alarm_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="alarmTime")
    """The local time at which the alarm is due to fire."""

    edited: Optional[RFC3339DateTime] = UNSET
    """The last time the activity was updated."""

    is_recurring: Optional[bool] = Field(default=UNSET, alias="isRecurring")
    """True if activity is recurring, otherwise false."""

    activity_priority_id: Optional[int] = Field(default=UNSET, alias="activityPriorityId")
    """The activity priority identifier."""

    is_timeless: Optional[bool] = Field(default=UNSET, alias="isTimeless")
    """Indicates whether this activity has no specific time (all-day)."""

    is_unread_snooze: Optional[bool] = Field(default=UNSET, alias="isUnreadSnooze")
    """Indicates whether there is an active snooze that has not yet been acknowledged."""

    can_edit: Optional[bool] = Field(default=UNSET, alias="canEdit")
    """Indicates whether the current user can edit this activity."""

    can_go_to: Optional[bool] = Field(default=UNSET, alias="canGoTo")
    """Indicates whether the current user can navigate to the activity's associated contacts."""

    companies: Optional[list[str]] = UNSET
    """Display names of companies associated with this activity."""

    contacts: Optional[list[str]] = UNSET
    """Display names of relevant contacts associated with this activity."""


class ActWebApiModelsActivitiesAlarmedActivityDict(TypedDict):
    id: NotRequired[str]
    activity_id: NotRequired[str]
    accessor_id: NotRequired[str]
    subject: NotRequired[str]
    activity_type_id: NotRequired[int]
    activity_type_name: NotRequired[str]
    banner_color: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    alarm_time: NotRequired[RFC3339DateTime]
    edited: NotRequired[RFC3339DateTime]
    is_recurring: NotRequired[bool]
    activity_priority_id: NotRequired[int]
    is_timeless: NotRequired[bool]
    is_unread_snooze: NotRequired[bool]
    can_edit: NotRequired[bool]
    can_go_to: NotRequired[bool]
    companies: NotRequired[list[str]]
    contacts: NotRequired[list[str]]
