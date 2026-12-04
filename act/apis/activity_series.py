from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    async_json_decoder,
    form_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.activity_series_delete_deprecated_fbe2_ffcb_error import (
    ActivitySeriesDeleteDeprecatedFbe2FfcbErrorBody,
    activity_series_delete_deprecated_fbe2_ffcb_error_mapper,
)
from ..errors.activity_series_get_deprecated1026_bb09_error import (
    ActivitySeriesGetDeprecated1026Bb09ErrorBody,
    activity_series_get_deprecated1026_bb09_error_mapper,
)
from ..errors.activity_series_get_deprecated_fe2_f02_d8_error import (
    ActivitySeriesGetDeprecatedFe2F02D8ErrorBody,
    activity_series_get_deprecated_fe2_f02_d8_error_mapper,
)
from ..errors.activity_series_patch_deprecated70_f1_ee46_error import (
    ActivitySeriesPatchDeprecated70F1Ee46ErrorBody,
    activity_series_patch_deprecated70_f1_ee46_error_mapper,
)
from ..errors.activity_series_post_deprecated3028_aef2_error import (
    ActivitySeriesPostDeprecated3028Aef2ErrorBody,
    activity_series_post_deprecated3028_aef2_error_mapper,
)
from ..errors.activity_series_put_deprecated_cda0_e3_cc_error import (
    ActivitySeriesPutDeprecatedCda0E3CcErrorBody,
    activity_series_put_deprecated_cda0_e3_cc_error_mapper,
)
from ..models.act_web_api_models_activities_activity_series import ActWebApiModelsActivitiesActivitySeries
from ..models.act_web_api_models_activities_embeded_activity_contact import (
    ActWebApiModelsActivitiesEmbededActivityContact,
    ActWebApiModelsActivitiesEmbededActivityContactDict,
)
from ..models.act_web_api_models_activities_recur_spec_variant_vdwzqe import (
    ActWebApiModelsActivitiesRecurSpecVariantVdwzqe,
    ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict,
)
from ..models.act_web_api_models_attachments_attachment_variant_evjgva import (
    ActWebApiModelsAttachmentsAttachmentVariantEvjgva,
    ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict,
)
from ..models.act_web_api_models_companies_embedded_company import (
    ActWebApiModelsCompaniesEmbeddedCompany,
    ActWebApiModelsCompaniesEmbeddedCompanyDict,
)
from ..models.act_web_api_models_groups_embedded_group import (
    ActWebApiModelsGroupsEmbeddedGroup,
    ActWebApiModelsGroupsEmbeddedGroupDict,
)
from ..models.act_web_api_models_opportunities_embedded_opportunity import (
    ActWebApiModelsOpportunitiesEmbeddedOpportunity,
    ActWebApiModelsOpportunitiesEmbeddedOpportunityDict,
)
from ..models.enums.filter_by import FilterByOrStr
from ..models.enums.format import FormatOrStr
from ..server.server import Server


class ActivitySeries:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = ActivitySeriesWithRawResponse(client, server)

    def activity_series_delete_deprecated_fbe2_ffcb(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """This will not remove activities that were part of the series and were rescheduled.

        Args:
            id_: The unique identifier (id) for a given series activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.activity_series_delete_deprecated_fbe2_ffcb(id_, request_options=request_options)
        )

    def activity_series_get_deprecated_1026_bb09(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsActivitiesActivitySeries:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given series activity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.activity_series_get_deprecated_1026_bb09(
                id_, format_=format_, request_options=request_options
            ),
        )

    def activity_series_get_deprecated_fe2_f02_d8(
        self,
        *,
        format_: FormatOrStr | None = None,
        filter_by: FilterByOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsActivitiesActivitySeries]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            filter_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.activity_series_get_deprecated_fe2_f02_d8(
                format_=format_, filter_by=filter_by, request_options=request_options
            ),
        )

    def activity_series_patch_deprecated_70_f1_ee46(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        duration: str | None = None,
        duration_display: str | None = None,
        location: str | None = None,
        is_timeless: bool | None = None,
        is_all_day: bool | None = None,
        is_private: bool | None = None,
        is_recurring: bool | None = None,
        activity_priority_id: int | None = None,
        activity_priority_name: str | None = None,
        activity_type_id: int | None = None,
        activity_type_name: str | None = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        banner_color: str | None = None,
        details: str | None = None,
        subject: str | None = None,
        recur_spec: (
            ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None
        ) = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        scheduled_by_id: str | None = None,
        scheduled_by: str | None = None,
        scheduled_for_id: str | None = None,
        scheduled_for: str | None = None,
        scheduled_with_company: str | None = None,
        scheduled_with_email: str | None = None,
        scheduled_with_phone: str | None = None,
        scheduled_with_phone_ext: str | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict]
            | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsActivitiesActivitySeries:
        """Send a ``PATCH`` request.

        Args:
            id_template: The unique identifier (id) for a given series activity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Value sent with the request.
            lead_minutes: Value sent with the request.
            alarm_due: Value sent with the request.
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            duration: Representing the difference between the start time and end time of the activity.
            duration_display: Human-readable representation of the activity's duration (e.g. "1 hour"), formatted
                identically to the Duration string on ActivityOccurrence.
            location: Describes the physical location that the activity is to take place.
            is_timeless: Indicates whether a specifies action is to be completed at a specific time-of-day.
            is_all_day: Indicates whether a specified activity takes up entire day.
            is_private: Indicates elevated security that only the creator/owner has access to this activity.
            is_recurring: True: if activity is recurring, otherwise false.
            activity_priority_id: Displays the type of the activity.
            activity_priority_name: Displays the priority of the activity.
            activity_type_id: Displays the type of the activity.
            activity_type_name: Displays the type of the activity.
            attachment: Gets the attachment referenced by this note.
            banner_color: The banner color.
            details: Additional detailed information about the activity.
            subject: A description of the action to be completed.
            recur_spec: The recurrence pattern for the activity.
            created: The date and time the activity was created.
            edited: The date and time the activity was last updated.
            scheduled_by_id: The id of the activity's organizer.
            scheduled_by: The contact who created this activity.
            scheduled_for_id: The id of the activity's organizer.
            scheduled_for: The name of the activity's organizer.
            scheduled_with_company: Company name of the contact with whom this activity was scheduled. If more than one
                contact, first encountered
            scheduled_with_email: Business Email address of the contact with whom this activity was scheduled. If more
                than one contact, first encountered is used
            scheduled_with_phone: Phone number of the contact with whom this activity was scheduled. If more than one
                contact, first encountered is used
            scheduled_with_phone_ext: Phone number extension of the contact with whom this activity was scheduled. If
                more than one contact, first encountered is used
            companies: List of companies that are associated to this activity.
            contacts: The attendees scheduled for the activity. Note: at least one contact is required.
            groups: List a groups that are associated to this activity.
            opportunities: List a opportunities that are associated to this activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.activity_series_patch_deprecated_70_f1_ee46(
                id_template,
                format_=format_,
                id_=id_,
                is_cleared=is_cleared,
                is_alarm_cleared=is_alarm_cleared,
                is_alarmed=is_alarmed,
                lead_minutes=lead_minutes,
                alarm_due=alarm_due,
                original_time=original_time,
                start_time=start_time,
                end_time=end_time,
                external_id=external_id,
                calendar_uid=calendar_uid,
                duration=duration,
                duration_display=duration_display,
                location=location,
                is_timeless=is_timeless,
                is_all_day=is_all_day,
                is_private=is_private,
                is_recurring=is_recurring,
                activity_priority_id=activity_priority_id,
                activity_priority_name=activity_priority_name,
                activity_type_id=activity_type_id,
                activity_type_name=activity_type_name,
                attachment=attachment,
                banner_color=banner_color,
                details=details,
                subject=subject,
                recur_spec=recur_spec,
                created=created,
                edited=edited,
                scheduled_by_id=scheduled_by_id,
                scheduled_by=scheduled_by,
                scheduled_for_id=scheduled_for_id,
                scheduled_for=scheduled_for,
                scheduled_with_company=scheduled_with_company,
                scheduled_with_email=scheduled_with_email,
                scheduled_with_phone=scheduled_with_phone,
                scheduled_with_phone_ext=scheduled_with_phone_ext,
                companies=companies,
                contacts=contacts,
                groups=groups,
                opportunities=opportunities,
                request_options=request_options,
            ),
        )

    def activity_series_post_deprecated_3028_aef2(
        self,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        duration: str | None = None,
        duration_display: str | None = None,
        location: str | None = None,
        is_timeless: bool | None = None,
        is_all_day: bool | None = None,
        is_private: bool | None = None,
        is_recurring: bool | None = None,
        activity_priority_id: int | None = None,
        activity_priority_name: str | None = None,
        activity_type_id: int | None = None,
        activity_type_name: str | None = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        banner_color: str | None = None,
        details: str | None = None,
        subject: str | None = None,
        recur_spec: (
            ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None
        ) = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        scheduled_by_id: str | None = None,
        scheduled_by: str | None = None,
        scheduled_for_id: str | None = None,
        scheduled_for: str | None = None,
        scheduled_with_company: str | None = None,
        scheduled_with_email: str | None = None,
        scheduled_with_phone: str | None = None,
        scheduled_with_phone_ext: str | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict]
            | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsActivitiesActivitySeries:
        """Send a ``POST`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Value sent with the request.
            lead_minutes: Value sent with the request.
            alarm_due: Value sent with the request.
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            duration: Representing the difference between the start time and end time of the activity.
            duration_display: Human-readable representation of the activity's duration (e.g. "1 hour"), formatted
                identically to the Duration string on ActivityOccurrence.
            location: Describes the physical location that the activity is to take place.
            is_timeless: Indicates whether a specifies action is to be completed at a specific time-of-day.
            is_all_day: Indicates whether a specified activity takes up entire day.
            is_private: Indicates elevated security that only the creator/owner has access to this activity.
            is_recurring: True: if activity is recurring, otherwise false.
            activity_priority_id: Displays the type of the activity.
            activity_priority_name: Displays the priority of the activity.
            activity_type_id: Displays the type of the activity.
            activity_type_name: Displays the type of the activity.
            attachment: Gets the attachment referenced by this note.
            banner_color: The banner color.
            details: Additional detailed information about the activity.
            subject: A description of the action to be completed.
            recur_spec: The recurrence pattern for the activity.
            created: The date and time the activity was created.
            edited: The date and time the activity was last updated.
            scheduled_by_id: The id of the activity's organizer.
            scheduled_by: The contact who created this activity.
            scheduled_for_id: The id of the activity's organizer.
            scheduled_for: The name of the activity's organizer.
            scheduled_with_company: Company name of the contact with whom this activity was scheduled. If more than one
                contact, first encountered
            scheduled_with_email: Business Email address of the contact with whom this activity was scheduled. If more
                than one contact, first encountered is used
            scheduled_with_phone: Phone number of the contact with whom this activity was scheduled. If more than one
                contact, first encountered is used
            scheduled_with_phone_ext: Phone number extension of the contact with whom this activity was scheduled. If
                more than one contact, first encountered is used
            companies: List of companies that are associated to this activity.
            contacts: The attendees scheduled for the activity. Note: at least one contact is required.
            groups: List a groups that are associated to this activity.
            opportunities: List a opportunities that are associated to this activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created indicates that the request resulted in a new resource created before the response was sent.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.activity_series_post_deprecated_3028_aef2(
                format_=format_,
                id_=id_,
                is_cleared=is_cleared,
                is_alarm_cleared=is_alarm_cleared,
                is_alarmed=is_alarmed,
                lead_minutes=lead_minutes,
                alarm_due=alarm_due,
                original_time=original_time,
                start_time=start_time,
                end_time=end_time,
                external_id=external_id,
                calendar_uid=calendar_uid,
                duration=duration,
                duration_display=duration_display,
                location=location,
                is_timeless=is_timeless,
                is_all_day=is_all_day,
                is_private=is_private,
                is_recurring=is_recurring,
                activity_priority_id=activity_priority_id,
                activity_priority_name=activity_priority_name,
                activity_type_id=activity_type_id,
                activity_type_name=activity_type_name,
                attachment=attachment,
                banner_color=banner_color,
                details=details,
                subject=subject,
                recur_spec=recur_spec,
                created=created,
                edited=edited,
                scheduled_by_id=scheduled_by_id,
                scheduled_by=scheduled_by,
                scheduled_for_id=scheduled_for_id,
                scheduled_for=scheduled_for,
                scheduled_with_company=scheduled_with_company,
                scheduled_with_email=scheduled_with_email,
                scheduled_with_phone=scheduled_with_phone,
                scheduled_with_phone_ext=scheduled_with_phone_ext,
                companies=companies,
                contacts=contacts,
                groups=groups,
                opportunities=opportunities,
                request_options=request_options,
            ),
        )

    def activity_series_put_deprecated_cda0_e3_cc(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        duration: str | None = None,
        duration_display: str | None = None,
        location: str | None = None,
        is_timeless: bool | None = None,
        is_all_day: bool | None = None,
        is_private: bool | None = None,
        is_recurring: bool | None = None,
        activity_priority_id: int | None = None,
        activity_priority_name: str | None = None,
        activity_type_id: int | None = None,
        activity_type_name: str | None = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        banner_color: str | None = None,
        details: str | None = None,
        subject: str | None = None,
        recur_spec: (
            ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None
        ) = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        scheduled_by_id: str | None = None,
        scheduled_by: str | None = None,
        scheduled_for_id: str | None = None,
        scheduled_for: str | None = None,
        scheduled_with_company: str | None = None,
        scheduled_with_email: str | None = None,
        scheduled_with_phone: str | None = None,
        scheduled_with_phone_ext: str | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict]
            | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsActivitiesActivitySeries:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given series activity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Value sent with the request.
            lead_minutes: Value sent with the request.
            alarm_due: Value sent with the request.
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            duration: Representing the difference between the start time and end time of the activity.
            duration_display: Human-readable representation of the activity's duration (e.g. "1 hour"), formatted
                identically to the Duration string on ActivityOccurrence.
            location: Describes the physical location that the activity is to take place.
            is_timeless: Indicates whether a specifies action is to be completed at a specific time-of-day.
            is_all_day: Indicates whether a specified activity takes up entire day.
            is_private: Indicates elevated security that only the creator/owner has access to this activity.
            is_recurring: True: if activity is recurring, otherwise false.
            activity_priority_id: Displays the type of the activity.
            activity_priority_name: Displays the priority of the activity.
            activity_type_id: Displays the type of the activity.
            activity_type_name: Displays the type of the activity.
            attachment: Gets the attachment referenced by this note.
            banner_color: The banner color.
            details: Additional detailed information about the activity.
            subject: A description of the action to be completed.
            recur_spec: The recurrence pattern for the activity.
            created: The date and time the activity was created.
            edited: The date and time the activity was last updated.
            scheduled_by_id: The id of the activity's organizer.
            scheduled_by: The contact who created this activity.
            scheduled_for_id: The id of the activity's organizer.
            scheduled_for: The name of the activity's organizer.
            scheduled_with_company: Company name of the contact with whom this activity was scheduled. If more than one
                contact, first encountered
            scheduled_with_email: Business Email address of the contact with whom this activity was scheduled. If more
                than one contact, first encountered is used
            scheduled_with_phone: Phone number of the contact with whom this activity was scheduled. If more than one
                contact, first encountered is used
            scheduled_with_phone_ext: Phone number extension of the contact with whom this activity was scheduled. If
                more than one contact, first encountered is used
            companies: List of companies that are associated to this activity.
            contacts: The attendees scheduled for the activity. Note: at least one contact is required.
            groups: List a groups that are associated to this activity.
            opportunities: List a opportunities that are associated to this activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.activity_series_put_deprecated_cda0_e3_cc(
                id_template,
                format_=format_,
                id_=id_,
                is_cleared=is_cleared,
                is_alarm_cleared=is_alarm_cleared,
                is_alarmed=is_alarmed,
                lead_minutes=lead_minutes,
                alarm_due=alarm_due,
                original_time=original_time,
                start_time=start_time,
                end_time=end_time,
                external_id=external_id,
                calendar_uid=calendar_uid,
                duration=duration,
                duration_display=duration_display,
                location=location,
                is_timeless=is_timeless,
                is_all_day=is_all_day,
                is_private=is_private,
                is_recurring=is_recurring,
                activity_priority_id=activity_priority_id,
                activity_priority_name=activity_priority_name,
                activity_type_id=activity_type_id,
                activity_type_name=activity_type_name,
                attachment=attachment,
                banner_color=banner_color,
                details=details,
                subject=subject,
                recur_spec=recur_spec,
                created=created,
                edited=edited,
                scheduled_by_id=scheduled_by_id,
                scheduled_by=scheduled_by,
                scheduled_for_id=scheduled_for_id,
                scheduled_for=scheduled_for,
                scheduled_with_company=scheduled_with_company,
                scheduled_with_email=scheduled_with_email,
                scheduled_with_phone=scheduled_with_phone,
                scheduled_with_phone_ext=scheduled_with_phone_ext,
                companies=companies,
                contacts=contacts,
                groups=groups,
                opportunities=opportunities,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ActivitySeriesWithRawResponse:
        return self._with_raw_response


class AsyncActivitySeries:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncActivitySeriesWithRawResponse(client, server)

    async def activity_series_delete_deprecated_fbe2_ffcb(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """This will not remove activities that were part of the series and were rescheduled.

        Args:
            id_: The unique identifier (id) for a given series activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.activity_series_delete_deprecated_fbe2_ffcb(
                id_, request_options=request_options
            ),
        )

    async def activity_series_get_deprecated_1026_bb09(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsActivitiesActivitySeries:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given series activity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.activity_series_get_deprecated_1026_bb09(
                id_, format_=format_, request_options=request_options
            ),
        )

    async def activity_series_get_deprecated_fe2_f02_d8(
        self,
        *,
        format_: FormatOrStr | None = None,
        filter_by: FilterByOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsActivitiesActivitySeries]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            filter_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.activity_series_get_deprecated_fe2_f02_d8(
                format_=format_, filter_by=filter_by, request_options=request_options
            ),
        )

    async def activity_series_patch_deprecated_70_f1_ee46(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        duration: str | None = None,
        duration_display: str | None = None,
        location: str | None = None,
        is_timeless: bool | None = None,
        is_all_day: bool | None = None,
        is_private: bool | None = None,
        is_recurring: bool | None = None,
        activity_priority_id: int | None = None,
        activity_priority_name: str | None = None,
        activity_type_id: int | None = None,
        activity_type_name: str | None = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        banner_color: str | None = None,
        details: str | None = None,
        subject: str | None = None,
        recur_spec: (
            ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None
        ) = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        scheduled_by_id: str | None = None,
        scheduled_by: str | None = None,
        scheduled_for_id: str | None = None,
        scheduled_for: str | None = None,
        scheduled_with_company: str | None = None,
        scheduled_with_email: str | None = None,
        scheduled_with_phone: str | None = None,
        scheduled_with_phone_ext: str | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict]
            | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsActivitiesActivitySeries:
        """Send a ``PATCH`` request.

        Args:
            id_template: The unique identifier (id) for a given series activity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Value sent with the request.
            lead_minutes: Value sent with the request.
            alarm_due: Value sent with the request.
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            duration: Representing the difference between the start time and end time of the activity.
            duration_display: Human-readable representation of the activity's duration (e.g. "1 hour"), formatted
                identically to the Duration string on ActivityOccurrence.
            location: Describes the physical location that the activity is to take place.
            is_timeless: Indicates whether a specifies action is to be completed at a specific time-of-day.
            is_all_day: Indicates whether a specified activity takes up entire day.
            is_private: Indicates elevated security that only the creator/owner has access to this activity.
            is_recurring: True: if activity is recurring, otherwise false.
            activity_priority_id: Displays the type of the activity.
            activity_priority_name: Displays the priority of the activity.
            activity_type_id: Displays the type of the activity.
            activity_type_name: Displays the type of the activity.
            attachment: Gets the attachment referenced by this note.
            banner_color: The banner color.
            details: Additional detailed information about the activity.
            subject: A description of the action to be completed.
            recur_spec: The recurrence pattern for the activity.
            created: The date and time the activity was created.
            edited: The date and time the activity was last updated.
            scheduled_by_id: The id of the activity's organizer.
            scheduled_by: The contact who created this activity.
            scheduled_for_id: The id of the activity's organizer.
            scheduled_for: The name of the activity's organizer.
            scheduled_with_company: Company name of the contact with whom this activity was scheduled. If more than one
                contact, first encountered
            scheduled_with_email: Business Email address of the contact with whom this activity was scheduled. If more
                than one contact, first encountered is used
            scheduled_with_phone: Phone number of the contact with whom this activity was scheduled. If more than one
                contact, first encountered is used
            scheduled_with_phone_ext: Phone number extension of the contact with whom this activity was scheduled. If
                more than one contact, first encountered is used
            companies: List of companies that are associated to this activity.
            contacts: The attendees scheduled for the activity. Note: at least one contact is required.
            groups: List a groups that are associated to this activity.
            opportunities: List a opportunities that are associated to this activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.activity_series_patch_deprecated_70_f1_ee46(
                id_template,
                format_=format_,
                id_=id_,
                is_cleared=is_cleared,
                is_alarm_cleared=is_alarm_cleared,
                is_alarmed=is_alarmed,
                lead_minutes=lead_minutes,
                alarm_due=alarm_due,
                original_time=original_time,
                start_time=start_time,
                end_time=end_time,
                external_id=external_id,
                calendar_uid=calendar_uid,
                duration=duration,
                duration_display=duration_display,
                location=location,
                is_timeless=is_timeless,
                is_all_day=is_all_day,
                is_private=is_private,
                is_recurring=is_recurring,
                activity_priority_id=activity_priority_id,
                activity_priority_name=activity_priority_name,
                activity_type_id=activity_type_id,
                activity_type_name=activity_type_name,
                attachment=attachment,
                banner_color=banner_color,
                details=details,
                subject=subject,
                recur_spec=recur_spec,
                created=created,
                edited=edited,
                scheduled_by_id=scheduled_by_id,
                scheduled_by=scheduled_by,
                scheduled_for_id=scheduled_for_id,
                scheduled_for=scheduled_for,
                scheduled_with_company=scheduled_with_company,
                scheduled_with_email=scheduled_with_email,
                scheduled_with_phone=scheduled_with_phone,
                scheduled_with_phone_ext=scheduled_with_phone_ext,
                companies=companies,
                contacts=contacts,
                groups=groups,
                opportunities=opportunities,
                request_options=request_options,
            ),
        )

    async def activity_series_post_deprecated_3028_aef2(
        self,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        duration: str | None = None,
        duration_display: str | None = None,
        location: str | None = None,
        is_timeless: bool | None = None,
        is_all_day: bool | None = None,
        is_private: bool | None = None,
        is_recurring: bool | None = None,
        activity_priority_id: int | None = None,
        activity_priority_name: str | None = None,
        activity_type_id: int | None = None,
        activity_type_name: str | None = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        banner_color: str | None = None,
        details: str | None = None,
        subject: str | None = None,
        recur_spec: (
            ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None
        ) = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        scheduled_by_id: str | None = None,
        scheduled_by: str | None = None,
        scheduled_for_id: str | None = None,
        scheduled_for: str | None = None,
        scheduled_with_company: str | None = None,
        scheduled_with_email: str | None = None,
        scheduled_with_phone: str | None = None,
        scheduled_with_phone_ext: str | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict]
            | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsActivitiesActivitySeries:
        """Send a ``POST`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Value sent with the request.
            lead_minutes: Value sent with the request.
            alarm_due: Value sent with the request.
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            duration: Representing the difference between the start time and end time of the activity.
            duration_display: Human-readable representation of the activity's duration (e.g. "1 hour"), formatted
                identically to the Duration string on ActivityOccurrence.
            location: Describes the physical location that the activity is to take place.
            is_timeless: Indicates whether a specifies action is to be completed at a specific time-of-day.
            is_all_day: Indicates whether a specified activity takes up entire day.
            is_private: Indicates elevated security that only the creator/owner has access to this activity.
            is_recurring: True: if activity is recurring, otherwise false.
            activity_priority_id: Displays the type of the activity.
            activity_priority_name: Displays the priority of the activity.
            activity_type_id: Displays the type of the activity.
            activity_type_name: Displays the type of the activity.
            attachment: Gets the attachment referenced by this note.
            banner_color: The banner color.
            details: Additional detailed information about the activity.
            subject: A description of the action to be completed.
            recur_spec: The recurrence pattern for the activity.
            created: The date and time the activity was created.
            edited: The date and time the activity was last updated.
            scheduled_by_id: The id of the activity's organizer.
            scheduled_by: The contact who created this activity.
            scheduled_for_id: The id of the activity's organizer.
            scheduled_for: The name of the activity's organizer.
            scheduled_with_company: Company name of the contact with whom this activity was scheduled. If more than one
                contact, first encountered
            scheduled_with_email: Business Email address of the contact with whom this activity was scheduled. If more
                than one contact, first encountered is used
            scheduled_with_phone: Phone number of the contact with whom this activity was scheduled. If more than one
                contact, first encountered is used
            scheduled_with_phone_ext: Phone number extension of the contact with whom this activity was scheduled. If
                more than one contact, first encountered is used
            companies: List of companies that are associated to this activity.
            contacts: The attendees scheduled for the activity. Note: at least one contact is required.
            groups: List a groups that are associated to this activity.
            opportunities: List a opportunities that are associated to this activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created indicates that the request resulted in a new resource created before the response was sent.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.activity_series_post_deprecated_3028_aef2(
                format_=format_,
                id_=id_,
                is_cleared=is_cleared,
                is_alarm_cleared=is_alarm_cleared,
                is_alarmed=is_alarmed,
                lead_minutes=lead_minutes,
                alarm_due=alarm_due,
                original_time=original_time,
                start_time=start_time,
                end_time=end_time,
                external_id=external_id,
                calendar_uid=calendar_uid,
                duration=duration,
                duration_display=duration_display,
                location=location,
                is_timeless=is_timeless,
                is_all_day=is_all_day,
                is_private=is_private,
                is_recurring=is_recurring,
                activity_priority_id=activity_priority_id,
                activity_priority_name=activity_priority_name,
                activity_type_id=activity_type_id,
                activity_type_name=activity_type_name,
                attachment=attachment,
                banner_color=banner_color,
                details=details,
                subject=subject,
                recur_spec=recur_spec,
                created=created,
                edited=edited,
                scheduled_by_id=scheduled_by_id,
                scheduled_by=scheduled_by,
                scheduled_for_id=scheduled_for_id,
                scheduled_for=scheduled_for,
                scheduled_with_company=scheduled_with_company,
                scheduled_with_email=scheduled_with_email,
                scheduled_with_phone=scheduled_with_phone,
                scheduled_with_phone_ext=scheduled_with_phone_ext,
                companies=companies,
                contacts=contacts,
                groups=groups,
                opportunities=opportunities,
                request_options=request_options,
            ),
        )

    async def activity_series_put_deprecated_cda0_e3_cc(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        duration: str | None = None,
        duration_display: str | None = None,
        location: str | None = None,
        is_timeless: bool | None = None,
        is_all_day: bool | None = None,
        is_private: bool | None = None,
        is_recurring: bool | None = None,
        activity_priority_id: int | None = None,
        activity_priority_name: str | None = None,
        activity_type_id: int | None = None,
        activity_type_name: str | None = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        banner_color: str | None = None,
        details: str | None = None,
        subject: str | None = None,
        recur_spec: (
            ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None
        ) = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        scheduled_by_id: str | None = None,
        scheduled_by: str | None = None,
        scheduled_for_id: str | None = None,
        scheduled_for: str | None = None,
        scheduled_with_company: str | None = None,
        scheduled_with_email: str | None = None,
        scheduled_with_phone: str | None = None,
        scheduled_with_phone_ext: str | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict]
            | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsActivitiesActivitySeries:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given series activity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Value sent with the request.
            lead_minutes: Value sent with the request.
            alarm_due: Value sent with the request.
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            duration: Representing the difference between the start time and end time of the activity.
            duration_display: Human-readable representation of the activity's duration (e.g. "1 hour"), formatted
                identically to the Duration string on ActivityOccurrence.
            location: Describes the physical location that the activity is to take place.
            is_timeless: Indicates whether a specifies action is to be completed at a specific time-of-day.
            is_all_day: Indicates whether a specified activity takes up entire day.
            is_private: Indicates elevated security that only the creator/owner has access to this activity.
            is_recurring: True: if activity is recurring, otherwise false.
            activity_priority_id: Displays the type of the activity.
            activity_priority_name: Displays the priority of the activity.
            activity_type_id: Displays the type of the activity.
            activity_type_name: Displays the type of the activity.
            attachment: Gets the attachment referenced by this note.
            banner_color: The banner color.
            details: Additional detailed information about the activity.
            subject: A description of the action to be completed.
            recur_spec: The recurrence pattern for the activity.
            created: The date and time the activity was created.
            edited: The date and time the activity was last updated.
            scheduled_by_id: The id of the activity's organizer.
            scheduled_by: The contact who created this activity.
            scheduled_for_id: The id of the activity's organizer.
            scheduled_for: The name of the activity's organizer.
            scheduled_with_company: Company name of the contact with whom this activity was scheduled. If more than one
                contact, first encountered
            scheduled_with_email: Business Email address of the contact with whom this activity was scheduled. If more
                than one contact, first encountered is used
            scheduled_with_phone: Phone number of the contact with whom this activity was scheduled. If more than one
                contact, first encountered is used
            scheduled_with_phone_ext: Phone number extension of the contact with whom this activity was scheduled. If
                more than one contact, first encountered is used
            companies: List of companies that are associated to this activity.
            contacts: The attendees scheduled for the activity. Note: at least one contact is required.
            groups: List a groups that are associated to this activity.
            opportunities: List a opportunities that are associated to this activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.activity_series_put_deprecated_cda0_e3_cc(
                id_template,
                format_=format_,
                id_=id_,
                is_cleared=is_cleared,
                is_alarm_cleared=is_alarm_cleared,
                is_alarmed=is_alarmed,
                lead_minutes=lead_minutes,
                alarm_due=alarm_due,
                original_time=original_time,
                start_time=start_time,
                end_time=end_time,
                external_id=external_id,
                calendar_uid=calendar_uid,
                duration=duration,
                duration_display=duration_display,
                location=location,
                is_timeless=is_timeless,
                is_all_day=is_all_day,
                is_private=is_private,
                is_recurring=is_recurring,
                activity_priority_id=activity_priority_id,
                activity_priority_name=activity_priority_name,
                activity_type_id=activity_type_id,
                activity_type_name=activity_type_name,
                attachment=attachment,
                banner_color=banner_color,
                details=details,
                subject=subject,
                recur_spec=recur_spec,
                created=created,
                edited=edited,
                scheduled_by_id=scheduled_by_id,
                scheduled_by=scheduled_by,
                scheduled_for_id=scheduled_for_id,
                scheduled_for=scheduled_for,
                scheduled_with_company=scheduled_with_company,
                scheduled_with_email=scheduled_with_email,
                scheduled_with_phone=scheduled_with_phone,
                scheduled_with_phone_ext=scheduled_with_phone_ext,
                companies=companies,
                contacts=contacts,
                groups=groups,
                opportunities=opportunities,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncActivitySeriesWithRawResponse:
        return self._with_raw_response


class ActivitySeriesWithRawResponse(BaseRawResponse[RawClient, Server]):
    def activity_series_delete_deprecated_fbe2_ffcb(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ActivitySeriesDeleteDeprecatedFbe2FfcbErrorBody]:
        """This will not remove activities that were part of the series and were rescheduled.

        Args:
            id_: The unique identifier (id) for a given series activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/ActivitySeries/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=activity_series_delete_deprecated_fbe2_ffcb_error_mapper,
            request_options=request_options,
        )

    def activity_series_get_deprecated_1026_bb09(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsActivitiesActivitySeries, ActivitySeriesGetDeprecated1026Bb09ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given series activity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/ActivitySeries/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[ActWebApiModelsActivitiesActivitySeries],
            error_mapper=activity_series_get_deprecated1026_bb09_error_mapper,
            request_options=request_options,
        )

    def activity_series_get_deprecated_fe2_f02_d8(
        self,
        *,
        format_: FormatOrStr | None = None,
        filter_by: FilterByOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsActivitiesActivitySeries], ActivitySeriesGetDeprecatedFe2F02D8ErrorBody]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            filter_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/ActivitySeries"),
            query_params=[
                param[FormatOrStr | None]("format", format_),
                param[FilterByOrStr | None]("filterBy", filter_by),
            ],
            decoder=json_decoder[list[ActWebApiModelsActivitiesActivitySeries]],
            error_mapper=activity_series_get_deprecated_fe2_f02_d8_error_mapper,
            request_options=request_options,
        )

    def activity_series_patch_deprecated_70_f1_ee46(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        duration: str | None = None,
        duration_display: str | None = None,
        location: str | None = None,
        is_timeless: bool | None = None,
        is_all_day: bool | None = None,
        is_private: bool | None = None,
        is_recurring: bool | None = None,
        activity_priority_id: int | None = None,
        activity_priority_name: str | None = None,
        activity_type_id: int | None = None,
        activity_type_name: str | None = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        banner_color: str | None = None,
        details: str | None = None,
        subject: str | None = None,
        recur_spec: (
            ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None
        ) = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        scheduled_by_id: str | None = None,
        scheduled_by: str | None = None,
        scheduled_for_id: str | None = None,
        scheduled_for: str | None = None,
        scheduled_with_company: str | None = None,
        scheduled_with_email: str | None = None,
        scheduled_with_phone: str | None = None,
        scheduled_with_phone_ext: str | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict]
            | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsActivitiesActivitySeries, ActivitySeriesPatchDeprecated70F1Ee46ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_template: The unique identifier (id) for a given series activity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Value sent with the request.
            lead_minutes: Value sent with the request.
            alarm_due: Value sent with the request.
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            duration: Representing the difference between the start time and end time of the activity.
            duration_display: Human-readable representation of the activity's duration (e.g. "1 hour"), formatted
                identically to the Duration string on ActivityOccurrence.
            location: Describes the physical location that the activity is to take place.
            is_timeless: Indicates whether a specifies action is to be completed at a specific time-of-day.
            is_all_day: Indicates whether a specified activity takes up entire day.
            is_private: Indicates elevated security that only the creator/owner has access to this activity.
            is_recurring: True: if activity is recurring, otherwise false.
            activity_priority_id: Displays the type of the activity.
            activity_priority_name: Displays the priority of the activity.
            activity_type_id: Displays the type of the activity.
            activity_type_name: Displays the type of the activity.
            attachment: Gets the attachment referenced by this note.
            banner_color: The banner color.
            details: Additional detailed information about the activity.
            subject: A description of the action to be completed.
            recur_spec: The recurrence pattern for the activity.
            created: The date and time the activity was created.
            edited: The date and time the activity was last updated.
            scheduled_by_id: The id of the activity's organizer.
            scheduled_by: The contact who created this activity.
            scheduled_for_id: The id of the activity's organizer.
            scheduled_for: The name of the activity's organizer.
            scheduled_with_company: Company name of the contact with whom this activity was scheduled. If more than one
                contact, first encountered
            scheduled_with_email: Business Email address of the contact with whom this activity was scheduled. If more
                than one contact, first encountered is used
            scheduled_with_phone: Phone number of the contact with whom this activity was scheduled. If more than one
                contact, first encountered is used
            scheduled_with_phone_ext: Phone number extension of the contact with whom this activity was scheduled. If
                more than one contact, first encountered is used
            companies: List of companies that are associated to this activity.
            contacts: The attendees scheduled for the activity. Note: at least one contact is required.
            groups: List a groups that are associated to this activity.
            opportunities: List a opportunities that are associated to this activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/ActivitySeries/{id}"),
            path_params=[param[str]("id", id_template)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[bool | None]("isCleared", is_cleared),
                param[bool | None]("isAlarmCleared", is_alarm_cleared),
                param[bool | None]("isAlarmed", is_alarmed),
                param[int | None]("leadMinutes", lead_minutes),
                param[str | None]("alarmDue", alarm_due),
                param[RFC3339DateTime | None]("originalTime", original_time),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("externalId", external_id),
                param[str | None]("calendarUid", calendar_uid),
                param[str | None]("duration", duration),
                param[str | None]("durationDisplay", duration_display),
                param[str | None]("location", location),
                param[bool | None]("isTimeless", is_timeless),
                param[bool | None]("isAllDay", is_all_day),
                param[bool | None]("isPrivate", is_private),
                param[bool | None]("isRecurring", is_recurring),
                param[int | None]("activityPriorityId", activity_priority_id),
                param[str | None]("activityPriorityName", activity_priority_name),
                param[int | None]("activityTypeId", activity_type_id),
                param[str | None]("activityTypeName", activity_type_name),
                param[
                    (
                        ActWebApiModelsAttachmentsAttachmentVariantEvjgva
                        | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
                        | None
                    )
                ]("attachment", attachment),
                param[str | None]("bannerColor", banner_color),
                param[str | None]("details", details),
                param[str | None]("subject", subject),
                param[
                    (
                        ActWebApiModelsActivitiesRecurSpecVariantVdwzqe
                        | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict
                        | None
                    )
                ]("recurSpec", recur_spec),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("scheduledById", scheduled_by_id),
                param[str | None]("scheduledBy", scheduled_by),
                param[str | None]("scheduledForId", scheduled_for_id),
                param[str | None]("scheduledFor", scheduled_for),
                param[str | None]("scheduledWithCompany", scheduled_with_company),
                param[str | None]("scheduledWithEmail", scheduled_with_email),
                param[str | None]("scheduledWithPhone", scheduled_with_phone),
                param[str | None]("scheduledWithPhoneExt", scheduled_with_phone_ext),
                param[
                    list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
                ]("companies", companies),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsActivitiesEmbededActivityContact
                                | ActWebApiModelsActivitiesEmbededActivityContactDict
                            )
                        ]
                        | None
                    )
                ]("contacts", contacts),
                param[list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None](
                    "groups", groups
                ),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsOpportunitiesEmbeddedOpportunity
                                | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict
                            )
                        ]
                        | None
                    )
                ]("opportunities", opportunities),
            ),
            decoder=json_decoder[ActWebApiModelsActivitiesActivitySeries],
            error_mapper=activity_series_patch_deprecated70_f1_ee46_error_mapper,
            request_options=request_options,
        )

    def activity_series_post_deprecated_3028_aef2(
        self,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        duration: str | None = None,
        duration_display: str | None = None,
        location: str | None = None,
        is_timeless: bool | None = None,
        is_all_day: bool | None = None,
        is_private: bool | None = None,
        is_recurring: bool | None = None,
        activity_priority_id: int | None = None,
        activity_priority_name: str | None = None,
        activity_type_id: int | None = None,
        activity_type_name: str | None = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        banner_color: str | None = None,
        details: str | None = None,
        subject: str | None = None,
        recur_spec: (
            ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None
        ) = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        scheduled_by_id: str | None = None,
        scheduled_by: str | None = None,
        scheduled_for_id: str | None = None,
        scheduled_for: str | None = None,
        scheduled_with_company: str | None = None,
        scheduled_with_email: str | None = None,
        scheduled_with_phone: str | None = None,
        scheduled_with_phone_ext: str | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict]
            | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsActivitiesActivitySeries, ActivitySeriesPostDeprecated3028Aef2ErrorBody]:
        """Send a ``POST`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Value sent with the request.
            lead_minutes: Value sent with the request.
            alarm_due: Value sent with the request.
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            duration: Representing the difference between the start time and end time of the activity.
            duration_display: Human-readable representation of the activity's duration (e.g. "1 hour"), formatted
                identically to the Duration string on ActivityOccurrence.
            location: Describes the physical location that the activity is to take place.
            is_timeless: Indicates whether a specifies action is to be completed at a specific time-of-day.
            is_all_day: Indicates whether a specified activity takes up entire day.
            is_private: Indicates elevated security that only the creator/owner has access to this activity.
            is_recurring: True: if activity is recurring, otherwise false.
            activity_priority_id: Displays the type of the activity.
            activity_priority_name: Displays the priority of the activity.
            activity_type_id: Displays the type of the activity.
            activity_type_name: Displays the type of the activity.
            attachment: Gets the attachment referenced by this note.
            banner_color: The banner color.
            details: Additional detailed information about the activity.
            subject: A description of the action to be completed.
            recur_spec: The recurrence pattern for the activity.
            created: The date and time the activity was created.
            edited: The date and time the activity was last updated.
            scheduled_by_id: The id of the activity's organizer.
            scheduled_by: The contact who created this activity.
            scheduled_for_id: The id of the activity's organizer.
            scheduled_for: The name of the activity's organizer.
            scheduled_with_company: Company name of the contact with whom this activity was scheduled. If more than one
                contact, first encountered
            scheduled_with_email: Business Email address of the contact with whom this activity was scheduled. If more
                than one contact, first encountered is used
            scheduled_with_phone: Phone number of the contact with whom this activity was scheduled. If more than one
                contact, first encountered is used
            scheduled_with_phone_ext: Phone number extension of the contact with whom this activity was scheduled. If
                more than one contact, first encountered is used
            companies: List of companies that are associated to this activity.
            contacts: The attendees scheduled for the activity. Note: at least one contact is required.
            groups: List a groups that are associated to this activity.
            opportunities: List a opportunities that are associated to this activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/ActivitySeries"),
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[bool | None]("isCleared", is_cleared),
                param[bool | None]("isAlarmCleared", is_alarm_cleared),
                param[bool | None]("isAlarmed", is_alarmed),
                param[int | None]("leadMinutes", lead_minutes),
                param[str | None]("alarmDue", alarm_due),
                param[RFC3339DateTime | None]("originalTime", original_time),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("externalId", external_id),
                param[str | None]("calendarUid", calendar_uid),
                param[str | None]("duration", duration),
                param[str | None]("durationDisplay", duration_display),
                param[str | None]("location", location),
                param[bool | None]("isTimeless", is_timeless),
                param[bool | None]("isAllDay", is_all_day),
                param[bool | None]("isPrivate", is_private),
                param[bool | None]("isRecurring", is_recurring),
                param[int | None]("activityPriorityId", activity_priority_id),
                param[str | None]("activityPriorityName", activity_priority_name),
                param[int | None]("activityTypeId", activity_type_id),
                param[str | None]("activityTypeName", activity_type_name),
                param[
                    (
                        ActWebApiModelsAttachmentsAttachmentVariantEvjgva
                        | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
                        | None
                    )
                ]("attachment", attachment),
                param[str | None]("bannerColor", banner_color),
                param[str | None]("details", details),
                param[str | None]("subject", subject),
                param[
                    (
                        ActWebApiModelsActivitiesRecurSpecVariantVdwzqe
                        | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict
                        | None
                    )
                ]("recurSpec", recur_spec),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("scheduledById", scheduled_by_id),
                param[str | None]("scheduledBy", scheduled_by),
                param[str | None]("scheduledForId", scheduled_for_id),
                param[str | None]("scheduledFor", scheduled_for),
                param[str | None]("scheduledWithCompany", scheduled_with_company),
                param[str | None]("scheduledWithEmail", scheduled_with_email),
                param[str | None]("scheduledWithPhone", scheduled_with_phone),
                param[str | None]("scheduledWithPhoneExt", scheduled_with_phone_ext),
                param[
                    list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
                ]("companies", companies),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsActivitiesEmbededActivityContact
                                | ActWebApiModelsActivitiesEmbededActivityContactDict
                            )
                        ]
                        | None
                    )
                ]("contacts", contacts),
                param[list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None](
                    "groups", groups
                ),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsOpportunitiesEmbeddedOpportunity
                                | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict
                            )
                        ]
                        | None
                    )
                ]("opportunities", opportunities),
            ),
            decoder=json_decoder[ActWebApiModelsActivitiesActivitySeries],
            error_mapper=activity_series_post_deprecated3028_aef2_error_mapper,
            request_options=request_options,
        )

    def activity_series_put_deprecated_cda0_e3_cc(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        duration: str | None = None,
        duration_display: str | None = None,
        location: str | None = None,
        is_timeless: bool | None = None,
        is_all_day: bool | None = None,
        is_private: bool | None = None,
        is_recurring: bool | None = None,
        activity_priority_id: int | None = None,
        activity_priority_name: str | None = None,
        activity_type_id: int | None = None,
        activity_type_name: str | None = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        banner_color: str | None = None,
        details: str | None = None,
        subject: str | None = None,
        recur_spec: (
            ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None
        ) = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        scheduled_by_id: str | None = None,
        scheduled_by: str | None = None,
        scheduled_for_id: str | None = None,
        scheduled_for: str | None = None,
        scheduled_with_company: str | None = None,
        scheduled_with_email: str | None = None,
        scheduled_with_phone: str | None = None,
        scheduled_with_phone_ext: str | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict]
            | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsActivitiesActivitySeries, ActivitySeriesPutDeprecatedCda0E3CcErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given series activity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Value sent with the request.
            lead_minutes: Value sent with the request.
            alarm_due: Value sent with the request.
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            duration: Representing the difference between the start time and end time of the activity.
            duration_display: Human-readable representation of the activity's duration (e.g. "1 hour"), formatted
                identically to the Duration string on ActivityOccurrence.
            location: Describes the physical location that the activity is to take place.
            is_timeless: Indicates whether a specifies action is to be completed at a specific time-of-day.
            is_all_day: Indicates whether a specified activity takes up entire day.
            is_private: Indicates elevated security that only the creator/owner has access to this activity.
            is_recurring: True: if activity is recurring, otherwise false.
            activity_priority_id: Displays the type of the activity.
            activity_priority_name: Displays the priority of the activity.
            activity_type_id: Displays the type of the activity.
            activity_type_name: Displays the type of the activity.
            attachment: Gets the attachment referenced by this note.
            banner_color: The banner color.
            details: Additional detailed information about the activity.
            subject: A description of the action to be completed.
            recur_spec: The recurrence pattern for the activity.
            created: The date and time the activity was created.
            edited: The date and time the activity was last updated.
            scheduled_by_id: The id of the activity's organizer.
            scheduled_by: The contact who created this activity.
            scheduled_for_id: The id of the activity's organizer.
            scheduled_for: The name of the activity's organizer.
            scheduled_with_company: Company name of the contact with whom this activity was scheduled. If more than one
                contact, first encountered
            scheduled_with_email: Business Email address of the contact with whom this activity was scheduled. If more
                than one contact, first encountered is used
            scheduled_with_phone: Phone number of the contact with whom this activity was scheduled. If more than one
                contact, first encountered is used
            scheduled_with_phone_ext: Phone number extension of the contact with whom this activity was scheduled. If
                more than one contact, first encountered is used
            companies: List of companies that are associated to this activity.
            contacts: The attendees scheduled for the activity. Note: at least one contact is required.
            groups: List a groups that are associated to this activity.
            opportunities: List a opportunities that are associated to this activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/ActivitySeries/{id}"),
            path_params=[param[str]("id", id_template)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[bool | None]("isCleared", is_cleared),
                param[bool | None]("isAlarmCleared", is_alarm_cleared),
                param[bool | None]("isAlarmed", is_alarmed),
                param[int | None]("leadMinutes", lead_minutes),
                param[str | None]("alarmDue", alarm_due),
                param[RFC3339DateTime | None]("originalTime", original_time),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("externalId", external_id),
                param[str | None]("calendarUid", calendar_uid),
                param[str | None]("duration", duration),
                param[str | None]("durationDisplay", duration_display),
                param[str | None]("location", location),
                param[bool | None]("isTimeless", is_timeless),
                param[bool | None]("isAllDay", is_all_day),
                param[bool | None]("isPrivate", is_private),
                param[bool | None]("isRecurring", is_recurring),
                param[int | None]("activityPriorityId", activity_priority_id),
                param[str | None]("activityPriorityName", activity_priority_name),
                param[int | None]("activityTypeId", activity_type_id),
                param[str | None]("activityTypeName", activity_type_name),
                param[
                    (
                        ActWebApiModelsAttachmentsAttachmentVariantEvjgva
                        | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
                        | None
                    )
                ]("attachment", attachment),
                param[str | None]("bannerColor", banner_color),
                param[str | None]("details", details),
                param[str | None]("subject", subject),
                param[
                    (
                        ActWebApiModelsActivitiesRecurSpecVariantVdwzqe
                        | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict
                        | None
                    )
                ]("recurSpec", recur_spec),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("scheduledById", scheduled_by_id),
                param[str | None]("scheduledBy", scheduled_by),
                param[str | None]("scheduledForId", scheduled_for_id),
                param[str | None]("scheduledFor", scheduled_for),
                param[str | None]("scheduledWithCompany", scheduled_with_company),
                param[str | None]("scheduledWithEmail", scheduled_with_email),
                param[str | None]("scheduledWithPhone", scheduled_with_phone),
                param[str | None]("scheduledWithPhoneExt", scheduled_with_phone_ext),
                param[
                    list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
                ]("companies", companies),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsActivitiesEmbededActivityContact
                                | ActWebApiModelsActivitiesEmbededActivityContactDict
                            )
                        ]
                        | None
                    )
                ]("contacts", contacts),
                param[list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None](
                    "groups", groups
                ),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsOpportunitiesEmbeddedOpportunity
                                | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict
                            )
                        ]
                        | None
                    )
                ]("opportunities", opportunities),
            ),
            decoder=json_decoder[ActWebApiModelsActivitiesActivitySeries],
            error_mapper=activity_series_put_deprecated_cda0_e3_cc_error_mapper,
            request_options=request_options,
        )


class AsyncActivitySeriesWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def activity_series_delete_deprecated_fbe2_ffcb(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ActivitySeriesDeleteDeprecatedFbe2FfcbErrorBody]:
        """This will not remove activities that were part of the series and were rescheduled.

        Args:
            id_: The unique identifier (id) for a given series activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/ActivitySeries/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=activity_series_delete_deprecated_fbe2_ffcb_error_mapper,
            request_options=request_options,
        )

    async def activity_series_get_deprecated_1026_bb09(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsActivitiesActivitySeries, ActivitySeriesGetDeprecated1026Bb09ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given series activity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/ActivitySeries/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[ActWebApiModelsActivitiesActivitySeries],
            error_mapper=activity_series_get_deprecated1026_bb09_error_mapper,
            request_options=request_options,
        )

    async def activity_series_get_deprecated_fe2_f02_d8(
        self,
        *,
        format_: FormatOrStr | None = None,
        filter_by: FilterByOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsActivitiesActivitySeries], ActivitySeriesGetDeprecatedFe2F02D8ErrorBody]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            filter_by: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/ActivitySeries"),
            query_params=[
                param[FormatOrStr | None]("format", format_),
                param[FilterByOrStr | None]("filterBy", filter_by),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsActivitiesActivitySeries]],
            error_mapper=activity_series_get_deprecated_fe2_f02_d8_error_mapper,
            request_options=request_options,
        )

    async def activity_series_patch_deprecated_70_f1_ee46(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        duration: str | None = None,
        duration_display: str | None = None,
        location: str | None = None,
        is_timeless: bool | None = None,
        is_all_day: bool | None = None,
        is_private: bool | None = None,
        is_recurring: bool | None = None,
        activity_priority_id: int | None = None,
        activity_priority_name: str | None = None,
        activity_type_id: int | None = None,
        activity_type_name: str | None = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        banner_color: str | None = None,
        details: str | None = None,
        subject: str | None = None,
        recur_spec: (
            ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None
        ) = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        scheduled_by_id: str | None = None,
        scheduled_by: str | None = None,
        scheduled_for_id: str | None = None,
        scheduled_for: str | None = None,
        scheduled_with_company: str | None = None,
        scheduled_with_email: str | None = None,
        scheduled_with_phone: str | None = None,
        scheduled_with_phone_ext: str | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict]
            | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsActivitiesActivitySeries, ActivitySeriesPatchDeprecated70F1Ee46ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_template: The unique identifier (id) for a given series activity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Value sent with the request.
            lead_minutes: Value sent with the request.
            alarm_due: Value sent with the request.
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            duration: Representing the difference between the start time and end time of the activity.
            duration_display: Human-readable representation of the activity's duration (e.g. "1 hour"), formatted
                identically to the Duration string on ActivityOccurrence.
            location: Describes the physical location that the activity is to take place.
            is_timeless: Indicates whether a specifies action is to be completed at a specific time-of-day.
            is_all_day: Indicates whether a specified activity takes up entire day.
            is_private: Indicates elevated security that only the creator/owner has access to this activity.
            is_recurring: True: if activity is recurring, otherwise false.
            activity_priority_id: Displays the type of the activity.
            activity_priority_name: Displays the priority of the activity.
            activity_type_id: Displays the type of the activity.
            activity_type_name: Displays the type of the activity.
            attachment: Gets the attachment referenced by this note.
            banner_color: The banner color.
            details: Additional detailed information about the activity.
            subject: A description of the action to be completed.
            recur_spec: The recurrence pattern for the activity.
            created: The date and time the activity was created.
            edited: The date and time the activity was last updated.
            scheduled_by_id: The id of the activity's organizer.
            scheduled_by: The contact who created this activity.
            scheduled_for_id: The id of the activity's organizer.
            scheduled_for: The name of the activity's organizer.
            scheduled_with_company: Company name of the contact with whom this activity was scheduled. If more than one
                contact, first encountered
            scheduled_with_email: Business Email address of the contact with whom this activity was scheduled. If more
                than one contact, first encountered is used
            scheduled_with_phone: Phone number of the contact with whom this activity was scheduled. If more than one
                contact, first encountered is used
            scheduled_with_phone_ext: Phone number extension of the contact with whom this activity was scheduled. If
                more than one contact, first encountered is used
            companies: List of companies that are associated to this activity.
            contacts: The attendees scheduled for the activity. Note: at least one contact is required.
            groups: List a groups that are associated to this activity.
            opportunities: List a opportunities that are associated to this activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/ActivitySeries/{id}"),
            path_params=[param[str]("id", id_template)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[bool | None]("isCleared", is_cleared),
                param[bool | None]("isAlarmCleared", is_alarm_cleared),
                param[bool | None]("isAlarmed", is_alarmed),
                param[int | None]("leadMinutes", lead_minutes),
                param[str | None]("alarmDue", alarm_due),
                param[RFC3339DateTime | None]("originalTime", original_time),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("externalId", external_id),
                param[str | None]("calendarUid", calendar_uid),
                param[str | None]("duration", duration),
                param[str | None]("durationDisplay", duration_display),
                param[str | None]("location", location),
                param[bool | None]("isTimeless", is_timeless),
                param[bool | None]("isAllDay", is_all_day),
                param[bool | None]("isPrivate", is_private),
                param[bool | None]("isRecurring", is_recurring),
                param[int | None]("activityPriorityId", activity_priority_id),
                param[str | None]("activityPriorityName", activity_priority_name),
                param[int | None]("activityTypeId", activity_type_id),
                param[str | None]("activityTypeName", activity_type_name),
                param[
                    (
                        ActWebApiModelsAttachmentsAttachmentVariantEvjgva
                        | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
                        | None
                    )
                ]("attachment", attachment),
                param[str | None]("bannerColor", banner_color),
                param[str | None]("details", details),
                param[str | None]("subject", subject),
                param[
                    (
                        ActWebApiModelsActivitiesRecurSpecVariantVdwzqe
                        | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict
                        | None
                    )
                ]("recurSpec", recur_spec),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("scheduledById", scheduled_by_id),
                param[str | None]("scheduledBy", scheduled_by),
                param[str | None]("scheduledForId", scheduled_for_id),
                param[str | None]("scheduledFor", scheduled_for),
                param[str | None]("scheduledWithCompany", scheduled_with_company),
                param[str | None]("scheduledWithEmail", scheduled_with_email),
                param[str | None]("scheduledWithPhone", scheduled_with_phone),
                param[str | None]("scheduledWithPhoneExt", scheduled_with_phone_ext),
                param[
                    list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
                ]("companies", companies),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsActivitiesEmbededActivityContact
                                | ActWebApiModelsActivitiesEmbededActivityContactDict
                            )
                        ]
                        | None
                    )
                ]("contacts", contacts),
                param[list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None](
                    "groups", groups
                ),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsOpportunitiesEmbeddedOpportunity
                                | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict
                            )
                        ]
                        | None
                    )
                ]("opportunities", opportunities),
            ),
            decoder=async_json_decoder[ActWebApiModelsActivitiesActivitySeries],
            error_mapper=activity_series_patch_deprecated70_f1_ee46_error_mapper,
            request_options=request_options,
        )

    async def activity_series_post_deprecated_3028_aef2(
        self,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        duration: str | None = None,
        duration_display: str | None = None,
        location: str | None = None,
        is_timeless: bool | None = None,
        is_all_day: bool | None = None,
        is_private: bool | None = None,
        is_recurring: bool | None = None,
        activity_priority_id: int | None = None,
        activity_priority_name: str | None = None,
        activity_type_id: int | None = None,
        activity_type_name: str | None = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        banner_color: str | None = None,
        details: str | None = None,
        subject: str | None = None,
        recur_spec: (
            ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None
        ) = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        scheduled_by_id: str | None = None,
        scheduled_by: str | None = None,
        scheduled_for_id: str | None = None,
        scheduled_for: str | None = None,
        scheduled_with_company: str | None = None,
        scheduled_with_email: str | None = None,
        scheduled_with_phone: str | None = None,
        scheduled_with_phone_ext: str | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict]
            | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsActivitiesActivitySeries, ActivitySeriesPostDeprecated3028Aef2ErrorBody]:
        """Send a ``POST`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Value sent with the request.
            lead_minutes: Value sent with the request.
            alarm_due: Value sent with the request.
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            duration: Representing the difference between the start time and end time of the activity.
            duration_display: Human-readable representation of the activity's duration (e.g. "1 hour"), formatted
                identically to the Duration string on ActivityOccurrence.
            location: Describes the physical location that the activity is to take place.
            is_timeless: Indicates whether a specifies action is to be completed at a specific time-of-day.
            is_all_day: Indicates whether a specified activity takes up entire day.
            is_private: Indicates elevated security that only the creator/owner has access to this activity.
            is_recurring: True: if activity is recurring, otherwise false.
            activity_priority_id: Displays the type of the activity.
            activity_priority_name: Displays the priority of the activity.
            activity_type_id: Displays the type of the activity.
            activity_type_name: Displays the type of the activity.
            attachment: Gets the attachment referenced by this note.
            banner_color: The banner color.
            details: Additional detailed information about the activity.
            subject: A description of the action to be completed.
            recur_spec: The recurrence pattern for the activity.
            created: The date and time the activity was created.
            edited: The date and time the activity was last updated.
            scheduled_by_id: The id of the activity's organizer.
            scheduled_by: The contact who created this activity.
            scheduled_for_id: The id of the activity's organizer.
            scheduled_for: The name of the activity's organizer.
            scheduled_with_company: Company name of the contact with whom this activity was scheduled. If more than one
                contact, first encountered
            scheduled_with_email: Business Email address of the contact with whom this activity was scheduled. If more
                than one contact, first encountered is used
            scheduled_with_phone: Phone number of the contact with whom this activity was scheduled. If more than one
                contact, first encountered is used
            scheduled_with_phone_ext: Phone number extension of the contact with whom this activity was scheduled. If
                more than one contact, first encountered is used
            companies: List of companies that are associated to this activity.
            contacts: The attendees scheduled for the activity. Note: at least one contact is required.
            groups: List a groups that are associated to this activity.
            opportunities: List a opportunities that are associated to this activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/ActivitySeries"),
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[bool | None]("isCleared", is_cleared),
                param[bool | None]("isAlarmCleared", is_alarm_cleared),
                param[bool | None]("isAlarmed", is_alarmed),
                param[int | None]("leadMinutes", lead_minutes),
                param[str | None]("alarmDue", alarm_due),
                param[RFC3339DateTime | None]("originalTime", original_time),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("externalId", external_id),
                param[str | None]("calendarUid", calendar_uid),
                param[str | None]("duration", duration),
                param[str | None]("durationDisplay", duration_display),
                param[str | None]("location", location),
                param[bool | None]("isTimeless", is_timeless),
                param[bool | None]("isAllDay", is_all_day),
                param[bool | None]("isPrivate", is_private),
                param[bool | None]("isRecurring", is_recurring),
                param[int | None]("activityPriorityId", activity_priority_id),
                param[str | None]("activityPriorityName", activity_priority_name),
                param[int | None]("activityTypeId", activity_type_id),
                param[str | None]("activityTypeName", activity_type_name),
                param[
                    (
                        ActWebApiModelsAttachmentsAttachmentVariantEvjgva
                        | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
                        | None
                    )
                ]("attachment", attachment),
                param[str | None]("bannerColor", banner_color),
                param[str | None]("details", details),
                param[str | None]("subject", subject),
                param[
                    (
                        ActWebApiModelsActivitiesRecurSpecVariantVdwzqe
                        | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict
                        | None
                    )
                ]("recurSpec", recur_spec),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("scheduledById", scheduled_by_id),
                param[str | None]("scheduledBy", scheduled_by),
                param[str | None]("scheduledForId", scheduled_for_id),
                param[str | None]("scheduledFor", scheduled_for),
                param[str | None]("scheduledWithCompany", scheduled_with_company),
                param[str | None]("scheduledWithEmail", scheduled_with_email),
                param[str | None]("scheduledWithPhone", scheduled_with_phone),
                param[str | None]("scheduledWithPhoneExt", scheduled_with_phone_ext),
                param[
                    list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
                ]("companies", companies),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsActivitiesEmbededActivityContact
                                | ActWebApiModelsActivitiesEmbededActivityContactDict
                            )
                        ]
                        | None
                    )
                ]("contacts", contacts),
                param[list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None](
                    "groups", groups
                ),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsOpportunitiesEmbeddedOpportunity
                                | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict
                            )
                        ]
                        | None
                    )
                ]("opportunities", opportunities),
            ),
            decoder=async_json_decoder[ActWebApiModelsActivitiesActivitySeries],
            error_mapper=activity_series_post_deprecated3028_aef2_error_mapper,
            request_options=request_options,
        )

    async def activity_series_put_deprecated_cda0_e3_cc(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        duration: str | None = None,
        duration_display: str | None = None,
        location: str | None = None,
        is_timeless: bool | None = None,
        is_all_day: bool | None = None,
        is_private: bool | None = None,
        is_recurring: bool | None = None,
        activity_priority_id: int | None = None,
        activity_priority_name: str | None = None,
        activity_type_id: int | None = None,
        activity_type_name: str | None = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        banner_color: str | None = None,
        details: str | None = None,
        subject: str | None = None,
        recur_spec: (
            ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None
        ) = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        scheduled_by_id: str | None = None,
        scheduled_by: str | None = None,
        scheduled_for_id: str | None = None,
        scheduled_for: str | None = None,
        scheduled_with_company: str | None = None,
        scheduled_with_email: str | None = None,
        scheduled_with_phone: str | None = None,
        scheduled_with_phone_ext: str | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict]
            | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsActivitiesActivitySeries, ActivitySeriesPutDeprecatedCda0E3CcErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given series activity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Value sent with the request.
            lead_minutes: Value sent with the request.
            alarm_due: Value sent with the request.
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            duration: Representing the difference between the start time and end time of the activity.
            duration_display: Human-readable representation of the activity's duration (e.g. "1 hour"), formatted
                identically to the Duration string on ActivityOccurrence.
            location: Describes the physical location that the activity is to take place.
            is_timeless: Indicates whether a specifies action is to be completed at a specific time-of-day.
            is_all_day: Indicates whether a specified activity takes up entire day.
            is_private: Indicates elevated security that only the creator/owner has access to this activity.
            is_recurring: True: if activity is recurring, otherwise false.
            activity_priority_id: Displays the type of the activity.
            activity_priority_name: Displays the priority of the activity.
            activity_type_id: Displays the type of the activity.
            activity_type_name: Displays the type of the activity.
            attachment: Gets the attachment referenced by this note.
            banner_color: The banner color.
            details: Additional detailed information about the activity.
            subject: A description of the action to be completed.
            recur_spec: The recurrence pattern for the activity.
            created: The date and time the activity was created.
            edited: The date and time the activity was last updated.
            scheduled_by_id: The id of the activity's organizer.
            scheduled_by: The contact who created this activity.
            scheduled_for_id: The id of the activity's organizer.
            scheduled_for: The name of the activity's organizer.
            scheduled_with_company: Company name of the contact with whom this activity was scheduled. If more than one
                contact, first encountered
            scheduled_with_email: Business Email address of the contact with whom this activity was scheduled. If more
                than one contact, first encountered is used
            scheduled_with_phone: Phone number of the contact with whom this activity was scheduled. If more than one
                contact, first encountered is used
            scheduled_with_phone_ext: Phone number extension of the contact with whom this activity was scheduled. If
                more than one contact, first encountered is used
            companies: List of companies that are associated to this activity.
            contacts: The attendees scheduled for the activity. Note: at least one contact is required.
            groups: List a groups that are associated to this activity.
            opportunities: List a opportunities that are associated to this activity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/ActivitySeries/{id}"),
            path_params=[param[str]("id", id_template)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[bool | None]("isCleared", is_cleared),
                param[bool | None]("isAlarmCleared", is_alarm_cleared),
                param[bool | None]("isAlarmed", is_alarmed),
                param[int | None]("leadMinutes", lead_minutes),
                param[str | None]("alarmDue", alarm_due),
                param[RFC3339DateTime | None]("originalTime", original_time),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("externalId", external_id),
                param[str | None]("calendarUid", calendar_uid),
                param[str | None]("duration", duration),
                param[str | None]("durationDisplay", duration_display),
                param[str | None]("location", location),
                param[bool | None]("isTimeless", is_timeless),
                param[bool | None]("isAllDay", is_all_day),
                param[bool | None]("isPrivate", is_private),
                param[bool | None]("isRecurring", is_recurring),
                param[int | None]("activityPriorityId", activity_priority_id),
                param[str | None]("activityPriorityName", activity_priority_name),
                param[int | None]("activityTypeId", activity_type_id),
                param[str | None]("activityTypeName", activity_type_name),
                param[
                    (
                        ActWebApiModelsAttachmentsAttachmentVariantEvjgva
                        | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
                        | None
                    )
                ]("attachment", attachment),
                param[str | None]("bannerColor", banner_color),
                param[str | None]("details", details),
                param[str | None]("subject", subject),
                param[
                    (
                        ActWebApiModelsActivitiesRecurSpecVariantVdwzqe
                        | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict
                        | None
                    )
                ]("recurSpec", recur_spec),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("scheduledById", scheduled_by_id),
                param[str | None]("scheduledBy", scheduled_by),
                param[str | None]("scheduledForId", scheduled_for_id),
                param[str | None]("scheduledFor", scheduled_for),
                param[str | None]("scheduledWithCompany", scheduled_with_company),
                param[str | None]("scheduledWithEmail", scheduled_with_email),
                param[str | None]("scheduledWithPhone", scheduled_with_phone),
                param[str | None]("scheduledWithPhoneExt", scheduled_with_phone_ext),
                param[
                    list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
                ]("companies", companies),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsActivitiesEmbededActivityContact
                                | ActWebApiModelsActivitiesEmbededActivityContactDict
                            )
                        ]
                        | None
                    )
                ]("contacts", contacts),
                param[list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None](
                    "groups", groups
                ),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsOpportunitiesEmbeddedOpportunity
                                | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict
                            )
                        ]
                        | None
                    )
                ]("opportunities", opportunities),
            ),
            decoder=async_json_decoder[ActWebApiModelsActivitiesActivitySeries],
            error_mapper=activity_series_put_deprecated_cda0_e3_cc_error_mapper,
            request_options=request_options,
        )
