from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .act_web_api_models_activities_embeded_activity_contact import (
    ActWebApiModelsActivitiesEmbededActivityContact,
    ActWebApiModelsActivitiesEmbededActivityContactDict,
)
from .act_web_api_models_activities_recur_spec_variant_vdwzqe import (
    ActWebApiModelsActivitiesRecurSpecVariantVdwzqe,
    ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict,
)
from .act_web_api_models_attachments_attachment_variant_evjgva import (
    ActWebApiModelsAttachmentsAttachmentVariantEvjgva,
    ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict,
)
from .act_web_api_models_companies_embedded_company import (
    ActWebApiModelsCompaniesEmbeddedCompany,
    ActWebApiModelsCompaniesEmbeddedCompanyDict,
)
from .act_web_api_models_groups_embedded_group import (
    ActWebApiModelsGroupsEmbeddedGroup,
    ActWebApiModelsGroupsEmbeddedGroupDict,
)
from .act_web_api_models_opportunities_embedded_opportunity import (
    ActWebApiModelsOpportunitiesEmbeddedOpportunity,
    ActWebApiModelsOpportunitiesEmbeddedOpportunityDict,
)


class ActWebApiModelsActivitiesActivityOccurrence(SdkBaseModel):
    id: Optional[str] = UNSET
    """A unique identifier that represents the activity."""

    is_cleared: Optional[bool] = Field(default=UNSET, alias="isCleared")
    """Indicates that the activity has been cleared."""

    is_alarm_cleared: Optional[bool] = Field(default=UNSET, alias="isAlarmCleared")
    is_alarmed: Optional[bool] = Field(default=UNSET, alias="isAlarmed")
    """Turns on/off an alarm for this activity."""

    lead_minutes: Optional[int] = Field(default=UNSET, alias="leadMinutes")
    """Indicates the number of minutes the alarm will sounds before an activity is scheduled to start."""

    alarm_due: Optional[str] = Field(default=UNSET, alias="alarmDue")
    series_id: Optional[str] = Field(default=UNSET, alias="seriesID")
    """A unique identifier that represents the activity. The id that is returned is based on if it is a recurring or
    not.
                Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID"""

    original_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="originalTime")
    """Gets the date and time for which this activity was originally scheduled."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="startTime")
    """The time the activity is to begin"""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="endTime")
    """The time the activity is to end"""

    duration: Optional[str] = UNSET
    """The difference between the start time and end time of the {act.web.api.models.Activities.ActivityOccurrence}."""

    external_id: Optional[str] = Field(default=UNSET, alias="externalId")
    """Provides a unique identifier to an external system."""

    calendar_uid: Optional[str] = Field(default=UNSET, alias="calendarUid")
    """Provides a unique calendar uid, common for all invited users."""

    accessor_id: Optional[str] = Field(default=UNSET, alias="accessorId")
    """The unique id of the activity accessor who's view of the this."""

    location: Optional[str] = UNSET
    """Describes the physical location that the activity is to take place."""

    is_timeless: Optional[bool] = Field(default=UNSET, alias="isTimeless")
    """Indicates whether a specifies action is to be completed at a specific time-of-day."""

    is_all_day: Optional[bool] = Field(default=UNSET, alias="isAllDay")
    """Indicates whether a specified activity takes up entire day."""

    is_private: Optional[bool] = Field(default=UNSET, alias="isPrivate")
    """Indicates elevated security that only the creator/owner has access to this activity."""

    is_recurring: Optional[bool] = Field(default=UNSET, alias="isRecurring")
    """True: if activity is recurring, otherwise false."""

    activity_priority_id: Optional[int] = Field(default=UNSET, alias="activityPriorityId")
    """Displays the type of the activity."""

    activity_priority_name: Optional[str] = Field(default=UNSET, alias="activityPriorityName")
    """Displays the priority of the activity."""

    activity_type_id: Optional[int] = Field(default=UNSET, alias="activityTypeId")
    """Displays the type of the activity."""

    activity_type_name: Optional[str] = Field(default=UNSET, alias="activityTypeName")
    """Displays the type of the activity."""

    attachment: Optional[ActWebApiModelsAttachmentsAttachmentVariantEvjgva] = UNSET
    """Gets the attachment referenced by this note."""

    banner_color: Optional[str] = Field(default=UNSET, alias="bannerColor")
    """The banner color."""

    details: Optional[str] = UNSET
    """Additional detailed information about the activity."""

    subject: Optional[str] = UNSET
    """A description of the action to be completed."""

    recur_spec: Optional[ActWebApiModelsActivitiesRecurSpecVariantVdwzqe] = Field(default=UNSET, alias="recurSpec")
    """The recurrence pattern for the activity."""

    created: Optional[RFC3339DateTime] = UNSET
    """The date and time the activity was created."""

    edited: Optional[RFC3339DateTime] = UNSET
    """The date and time the activity was last updated."""

    scheduled_by_id: Optional[str] = Field(default=UNSET, alias="scheduledById")
    """The id of the activity's organizer."""

    scheduled_by: Optional[str] = Field(default=UNSET, alias="scheduledBy")
    """The contact who created this activity."""

    scheduled_for_id: Optional[str] = Field(default=UNSET, alias="scheduledForId")
    """The id of the activity's organizer."""

    scheduled_for: Optional[str] = Field(default=UNSET, alias="scheduledFor")
    """The name of the activity's organizer."""

    scheduled_with_company: Optional[str] = Field(default=UNSET, alias="scheduledWithCompany")
    """Company name of the contact with whom this activity was scheduled. If more than one contact, first encountered"""

    scheduled_with_email: Optional[str] = Field(default=UNSET, alias="scheduledWithEmail")
    """Business Email address of the contact with whom this activity was scheduled. If more than one contact, first
    encountered is used"""

    scheduled_with_phone: Optional[str] = Field(default=UNSET, alias="scheduledWithPhone")
    """Phone number of the contact with whom this activity was scheduled. If more than one contact, first encountered is
    used"""

    scheduled_with_phone_ext: Optional[str] = Field(default=UNSET, alias="scheduledWithPhoneExt")
    """Phone number extension of the contact with whom this activity was scheduled. If more than one contact, first
    encountered is used"""

    companies: Optional[list[ActWebApiModelsCompaniesEmbeddedCompany]] = UNSET
    """List of companies that are associated to this activity."""

    contacts: Optional[list[ActWebApiModelsActivitiesEmbededActivityContact]] = UNSET
    """The attendees scheduled for the activity. Note: at least one contact is required."""

    groups: Optional[list[ActWebApiModelsGroupsEmbeddedGroup]] = UNSET
    """List a groups that are associated to this activity."""

    opportunities: Optional[list[ActWebApiModelsOpportunitiesEmbeddedOpportunity]] = UNSET
    """List a opportunities that are associated to this activity."""


class ActWebApiModelsActivitiesActivityOccurrenceDict(TypedDict):
    id: NotRequired[str]
    is_cleared: NotRequired[bool]
    is_alarm_cleared: NotRequired[bool]
    is_alarmed: NotRequired[bool]
    lead_minutes: NotRequired[int]
    alarm_due: NotRequired[str]
    series_id: NotRequired[str]
    original_time: NotRequired[RFC3339DateTime]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    duration: NotRequired[str]
    external_id: NotRequired[str]
    calendar_uid: NotRequired[str]
    accessor_id: NotRequired[str]
    location: NotRequired[str]
    is_timeless: NotRequired[bool]
    is_all_day: NotRequired[bool]
    is_private: NotRequired[bool]
    is_recurring: NotRequired[bool]
    activity_priority_id: NotRequired[int]
    activity_priority_name: NotRequired[str]
    activity_type_id: NotRequired[int]
    activity_type_name: NotRequired[str]
    attachment: NotRequired[ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict]
    banner_color: NotRequired[str]
    details: NotRequired[str]
    subject: NotRequired[str]
    recur_spec: NotRequired[ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict]
    created: NotRequired[RFC3339DateTime]
    edited: NotRequired[RFC3339DateTime]
    scheduled_by_id: NotRequired[str]
    scheduled_by: NotRequired[str]
    scheduled_for_id: NotRequired[str]
    scheduled_for: NotRequired[str]
    scheduled_with_company: NotRequired[str]
    scheduled_with_email: NotRequired[str]
    scheduled_with_phone: NotRequired[str]
    scheduled_with_phone_ext: NotRequired[str]
    companies: NotRequired[list[ActWebApiModelsCompaniesEmbeddedCompanyDict]]
    contacts: NotRequired[list[ActWebApiModelsActivitiesEmbededActivityContactDict]]
    groups: NotRequired[list[ActWebApiModelsGroupsEmbeddedGroupDict]]
    opportunities: NotRequired[list[ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]]
