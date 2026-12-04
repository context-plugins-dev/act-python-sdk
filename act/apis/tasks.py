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
from ..errors.tasks_delete_associated_tasks_from_contact_b922_c336_error import (
    TasksDeleteAssociatedTasksFromContactB922C336ErrorBody,
    tasks_delete_associated_tasks_from_contact_b922_c336_error_mapper,
)
from ..errors.tasks_delete_clear_task3_dc85_a04_error import (
    TasksDeleteClearTask3Dc85A04ErrorBody,
    tasks_delete_clear_task3_dc85_a04_error_mapper,
)
from ..errors.tasks_delete_clear_task_e382_b558_error import (
    TasksDeleteClearTaskE382B558ErrorBody,
    tasks_delete_clear_task_e382_b558_error_mapper,
)
from ..errors.tasks_delete_recurring_tasks82_deae6_f_error import (
    TasksDeleteRecurringTasks82Deae6FErrorBody,
    tasks_delete_recurring_tasks82_deae6_f_error_mapper,
)
from ..errors.tasks_delete_task79_c0_b39_f_error import (
    TasksDeleteTask79C0B39FErrorBody,
    tasks_delete_task79_c0_b39_f_error_mapper,
)
from ..errors.tasks_delete_tasks1_fef77_b8_error import (
    TasksDeleteTasks1Fef77B8ErrorBody,
    tasks_delete_tasks1_fef77_b8_error_mapper,
)
from ..errors.tasks_get_associated_tasks_from_company_eb48_d54_f_error import (
    TasksGetAssociatedTasksFromCompanyEb48D54FErrorBody,
    tasks_get_associated_tasks_from_company_eb48_d54_f_error_mapper,
)
from ..errors.tasks_get_associated_tasks_from_contact416_bb7_a5_error import (
    TasksGetAssociatedTasksFromContact416Bb7A5ErrorBody,
    tasks_get_associated_tasks_from_contact416_bb7_a5_error_mapper,
)
from ..errors.tasks_get_associated_tasks_from_group_dcedde6_d_error import (
    TasksGetAssociatedTasksFromGroupDcedde6DErrorBody,
    tasks_get_associated_tasks_from_group_dcedde6_d_error_mapper,
)
from ..errors.tasks_get_associated_tasks_from_opportunity_a2697_d87_error import (
    TasksGetAssociatedTasksFromOpportunityA2697D87ErrorBody,
    tasks_get_associated_tasks_from_opportunity_a2697_d87_error_mapper,
)
from ..errors.tasks_get_recurring_tasks6_d8_fb44_e_error import (
    TasksGetRecurringTasks6D8Fb44EErrorBody,
    tasks_get_recurring_tasks6_d8_fb44_e_error_mapper,
)
from ..errors.tasks_get_recurring_tasks662_bb41_b_error import (
    TasksGetRecurringTasks662Bb41BErrorBody,
    tasks_get_recurring_tasks662_bb41_b_error_mapper,
)
from ..errors.tasks_get_task_alarm_updates31784_c81_error import (
    TasksGetTaskAlarmUpdates31784C81ErrorBody,
    tasks_get_task_alarm_updates31784_c81_error_mapper,
)
from ..errors.tasks_get_task_alarms_e7125_a25_error import (
    TasksGetTaskAlarmsE7125A25ErrorBody,
    tasks_get_task_alarms_e7125_a25_error_mapper,
)
from ..errors.tasks_get_task_priorities7082_f9_ff_error import (
    TasksGetTaskPriorities7082F9FfErrorBody,
    tasks_get_task_priorities7082_f9_ff_error_mapper,
)
from ..errors.tasks_get_tasks95690_a14_error import (
    TasksGetTasks95690A14ErrorBody,
    tasks_get_tasks95690_a14_error_mapper,
)
from ..errors.tasks_get_tasks82532732_error import TasksGetTasks82532732ErrorBody, tasks_get_tasks82532732_error_mapper
from ..errors.tasks_get_tasks_a7_ae9362_error import (
    TasksGetTasksA7Ae9362ErrorBody,
    tasks_get_tasks_a7_ae9362_error_mapper,
)
from ..errors.tasks_patch_recurring_tasks_ae95_dd6_c_error import (
    TasksPatchRecurringTasksAe95Dd6CErrorBody,
    tasks_patch_recurring_tasks_ae95_dd6_c_error_mapper,
)
from ..errors.tasks_patch_tasks419_eca90_error import (
    TasksPatchTasks419Eca90ErrorBody,
    tasks_patch_tasks419_eca90_error_mapper,
)
from ..errors.tasks_post_recurring_task6_d08_c5_a4_error import (
    TasksPostRecurringTask6D08C5A4ErrorBody,
    tasks_post_recurring_task6_d08_c5_a4_error_mapper,
)
from ..errors.tasks_post_scheduled_for_activity8_c8_b84_e3_error import (
    TasksPostScheduledForActivity8C8B84E3ErrorBody,
    tasks_post_scheduled_for_activity8_c8_b84_e3_error_mapper,
)
from ..errors.tasks_post_tasks87_e31868_error import (
    TasksPostTasks87E31868ErrorBody,
    tasks_post_tasks87_e31868_error_mapper,
)
from ..errors.tasks_put_associated_tasks_from_contact70092312_error import (
    TasksPutAssociatedTasksFromContact70092312ErrorBody,
    tasks_put_associated_tasks_from_contact70092312_error_mapper,
)
from ..errors.tasks_put_clear_all_task_alarms_bfab9_d20_error import (
    TasksPutClearAllTaskAlarmsBfab9D20ErrorBody,
    tasks_put_clear_all_task_alarms_bfab9_d20_error_mapper,
)
from ..errors.tasks_put_clear_task4_bc27298_error import (
    TasksPutClearTask4Bc27298ErrorBody,
    tasks_put_clear_task4_bc27298_error_mapper,
)
from ..errors.tasks_put_clear_task0212212_a_error import (
    TasksPutClearTask0212212AErrorBody,
    tasks_put_clear_task0212212_a_error_mapper,
)
from ..errors.tasks_put_clear_task_alarms_a1_bc070_f_error import (
    TasksPutClearTaskAlarmsA1Bc070FErrorBody,
    tasks_put_clear_task_alarms_a1_bc070_f_error_mapper,
)
from ..errors.tasks_put_clear_task_alarms_multi6_d1600_dd_error import (
    TasksPutClearTaskAlarmsMulti6D1600DdErrorBody,
    tasks_put_clear_task_alarms_multi6_d1600_dd_error_mapper,
)
from ..errors.tasks_put_duplicate_tasks315_f2_fb1_error import (
    TasksPutDuplicateTasks315F2Fb1ErrorBody,
    tasks_put_duplicate_tasks315_f2_fb1_error_mapper,
)
from ..errors.tasks_put_duplicate_tasks207483_be_error import (
    TasksPutDuplicateTasks207483BeErrorBody,
    tasks_put_duplicate_tasks207483_be_error_mapper,
)
from ..errors.tasks_put_mark_all_task_snooze_alarms_read25_db106_b_error import (
    TasksPutMarkAllTaskSnoozeAlarmsRead25Db106BErrorBody,
    tasks_put_mark_all_task_snooze_alarms_read25_db106_b_error_mapper,
)
from ..errors.tasks_put_mark_task_snooze_alarms_read3_a2_bcc86_error import (
    TasksPutMarkTaskSnoozeAlarmsRead3A2Bcc86ErrorBody,
    tasks_put_mark_task_snooze_alarms_read3_a2_bcc86_error_mapper,
)
from ..errors.tasks_put_recurring_task0777_aa11_error import (
    TasksPutRecurringTask0777Aa11ErrorBody,
    tasks_put_recurring_task0777_aa11_error_mapper,
)
from ..errors.tasks_put_scheduled_for_activity625_fbbdc_error import (
    TasksPutScheduledForActivity625FbbdcErrorBody,
    tasks_put_scheduled_for_activity625_fbbdc_error_mapper,
)
from ..errors.tasks_put_snooze_task_alarms0_badf053_error import (
    TasksPutSnoozeTaskAlarms0Badf053ErrorBody,
    tasks_put_snooze_task_alarms0_badf053_error_mapper,
)
from ..errors.tasks_put_tasks_f1_b2_c288_error import (
    TasksPutTasksF1B2C288ErrorBody,
    tasks_put_tasks_f1_b2_c288_error_mapper,
)
from ..models.act_web_api_models_activities_activity_occurrence import ActWebApiModelsActivitiesActivityOccurrence
from ..models.act_web_api_models_activities_activity_priority import ActWebApiModelsActivitiesActivityPriority
from ..models.act_web_api_models_activities_activity_series import ActWebApiModelsActivitiesActivitySeries
from ..models.act_web_api_models_activities_alarmed_activity import ActWebApiModelsActivitiesAlarmedActivity
from ..models.act_web_api_models_activities_alarmed_activity_changes import (
    ActWebApiModelsActivitiesAlarmedActivityChanges,
)
from ..models.act_web_api_models_activities_clear_activity import ActWebApiModelsActivitiesClearActivity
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
from ..models.act_web_api_models_tasks_clear_result_type import (
    ActWebApiModelsTasksClearResultType,
    ActWebApiModelsTasksClearResultTypeDict,
)
from ..models.act_web_api_models_tasks_clear_task_history import (
    ActWebApiModelsTasksClearTaskHistory,
    ActWebApiModelsTasksClearTaskHistoryDict,
)
from ..models.enums.filter_by import FilterByOrStr
from ..models.enums.format import FormatOrStr
from ..models.enums.restriction import RestrictionOrStr
from ..models.enums.show_for import ShowForOrStr
from ..server.server import Server


class Tasks:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = TasksWithRawResponse(client, server)

    def tasks_delete_associated_tasks_from_contact_b922_c336(
        self, contact_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            task_id: The unique identifier (id) for a given task.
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
            self._with_raw_response.tasks_delete_associated_tasks_from_contact_b922_c336(
                contact_id, task_id, request_options=request_options
            ),
        )

    def tasks_delete_clear_task_3_dc85_a04(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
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
            self._with_raw_response.tasks_delete_clear_task_3_dc85_a04(task_id, request_options=request_options)
        )

    def tasks_delete_clear_task_e382_b558(
        self, *, tasks: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            tasks: List of tasks identifiers.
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
            self._with_raw_response.tasks_delete_clear_task_e382_b558(tasks=tasks, request_options=request_options)
        )

    def tasks_delete_recurring_tasks_82_deae6_f(
        self, recurring_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """This will not remove activities that were part of the series and were rescheduled.

        Args:
            recurring_id: The unique identifier (id) for a given recurring tasks.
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
            self._with_raw_response.tasks_delete_recurring_tasks_82_deae6_f(
                recurring_id, request_options=request_options
            ),
        )

    def tasks_delete_task_79_c0_b39_f(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            task_id: A unique identifier (id) for a given task.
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
        return unwrap(self._with_raw_response.tasks_delete_task_79_c0_b39_f(task_id, request_options=request_options))

    def tasks_delete_tasks_1_fef77_b8(
        self, *, tasks: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            tasks: List of tasks identifiers.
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
            self._with_raw_response.tasks_delete_tasks_1_fef77_b8(tasks=tasks, request_options=request_options)
        )

    def tasks_get_associated_tasks_from_company_eb48_d54_f(
        self,
        company_id: str,
        *,
        show_for: ShowForOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsActivitiesActivityOccurrence]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for a given company that is associated with a task.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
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
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.tasks_get_associated_tasks_from_company_eb48_d54_f(
                company_id, show_for=show_for, format_=format_, request_options=request_options
            ),
        )

    def tasks_get_associated_tasks_from_contact_416_bb7_a5(
        self,
        contact_id: str,
        *,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsActivitiesActivityOccurrence]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact that is associated with a tasks.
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
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.tasks_get_associated_tasks_from_contact_416_bb7_a5(
                contact_id, format_=format_, request_options=request_options
            ),
        )

    def tasks_get_associated_tasks_from_group_dcedde6_d(
        self, group_id: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsActivitiesActivityOccurrence]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group that is associated with a tasks.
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
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.tasks_get_associated_tasks_from_group_dcedde6_d(
                group_id, format_=format_, request_options=request_options
            ),
        )

    def tasks_get_associated_tasks_from_opportunity_a2697_d87(
        self,
        opportunity_id: str,
        *,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsActivitiesActivityOccurrence]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity that is associated with a task.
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
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.tasks_get_associated_tasks_from_opportunity_a2697_d87(
                opportunity_id, format_=format_, request_options=request_options
            ),
        )

    def tasks_get_recurring_tasks_662_bb41_b(
        self,
        *,
        format_: FormatOrStr | None = None,
        restriction: RestrictionOrStr | None = None,
        filter_by: FilterByOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsActivitiesActivitySeries]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            restriction: Controls how each recurring series is represented: All (every occurrence), FirstOccurrence (the
                first occurrence of each series - the default), or FirstUnclearedOccurrence (the first uncleared
                occurrence). Defaults to FirstOccurrence.
            filter_by: Controls how a startTime filter is interpreted: InRange (the default - the filter selects
                occurrences in the range, so a series spanning several ranges is returned once per range) or InSeries
                (the filter is applied to the first occurrence of the whole series, so each series is returned only from
                the range containing its first occurrence). InSeries requires a startTime filter and cannot be combined
                with restriction=FirstUnclearedOccurrence.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.tasks_get_recurring_tasks_662_bb41_b(
                format_=format_, restriction=restriction, filter_by=filter_by, request_options=request_options
            ),
        )

    def tasks_get_recurring_tasks_6_d8_fb44_e(
        self,
        recurring_id: str,
        *,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsActivitiesActivitySeries:
        """Send a ``GET`` request.

        Args:
            recurring_id: The unique identifier (id) for a given recurring tasks.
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
            self._with_raw_response.tasks_get_recurring_tasks_6_d8_fb44_e(
                recurring_id, format_=format_, request_options=request_options
            ),
        )

    def tasks_get_task_alarm_updates_31784_c81(
        self, activity_ids: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsActivitiesAlarmedActivityChanges:
        """Send a ``GET`` request.

        Args:
            activity_ids: The activity IDs to check.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.tasks_get_task_alarm_updates_31784_c81(
                activity_ids, request_options=request_options
            ),
        )

    def tasks_get_task_alarms_e7125_a25(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsActivitiesAlarmedActivity]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.tasks_get_task_alarms_e7125_a25(request_options=request_options))

    def tasks_get_task_priorities_7082_f9_ff(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsActivitiesActivityPriority:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.tasks_get_task_priorities_7082_f9_ff(request_options=request_options))

    def tasks_get_tasks_82532732(
        self, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsActivitiesActivityOccurrence]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.tasks_get_tasks_82532732(format_=format_, request_options=request_options)
        )

    def tasks_get_tasks_95690_a14(
        self,
        task_ids: list[str],
        *,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsActivitiesActivityOccurrence]:
        """Send a ``GET`` request.

        Args:
            task_ids: An array of unique identifier (id) for a given tasks.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.tasks_get_tasks_95690_a14(
                task_ids, format_=format_, request_options=request_options
            ),
        )

    def tasks_get_tasks_a7_ae9362(
        self, task_id: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsActivitiesActivityOccurrence:
        """Send a ``GET`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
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
            self._with_raw_response.tasks_get_tasks_a7_ae9362(task_id, format_=format_, request_options=request_options)
        )

    def tasks_patch_recurring_tasks_ae95_dd6_c(
        self,
        recurring_id: str,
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
            recurring_id: The unique identifier (id) for a given recurring tasks.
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
            self._with_raw_response.tasks_patch_recurring_tasks_ae95_dd6_c(
                recurring_id,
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

    def tasks_patch_tasks_419_eca90(
        self,
        task_id: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        series_id: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        duration: str | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        accessor_id: str | None = None,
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
    ) -> ActWebApiModelsActivitiesActivityOccurrence:
        """Send a ``PATCH`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Turns on/off an alarm for this activity.
            lead_minutes: Indicates the number of minutes the alarm will sounds before an activity is scheduled to
                start.
            alarm_due: Value sent with the request.
            series_id: A unique identifier that represents the activity. The id that is returned is based on if it is a
                recurring or not. Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            duration: The difference between the start time and end time of the
                {act.web.api.models.Activities.ActivityOccurrence}.
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            accessor_id: The unique id of the activity accessor who's view of the this.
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
            self._with_raw_response.tasks_patch_tasks_419_eca90(
                task_id,
                format_=format_,
                id_=id_,
                is_cleared=is_cleared,
                is_alarm_cleared=is_alarm_cleared,
                is_alarmed=is_alarmed,
                lead_minutes=lead_minutes,
                alarm_due=alarm_due,
                series_id=series_id,
                original_time=original_time,
                start_time=start_time,
                end_time=end_time,
                duration=duration,
                external_id=external_id,
                calendar_uid=calendar_uid,
                accessor_id=accessor_id,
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

    def tasks_post_recurring_task_6_d08_c5_a4(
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
            self._with_raw_response.tasks_post_recurring_task_6_d08_c5_a4(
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

    def tasks_post_scheduled_for_activity_8_c8_b84_e3(
        self,
        user_id: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        series_id: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        duration: str | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        accessor_id: str | None = None,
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
    ) -> ActWebApiModelsActivitiesActivityOccurrence:
        """Send a ``POST`` request.

        Args:
            user_id: The unique identifier (id) for the user that is organizing the task (ScheduledFor).
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Turns on/off an alarm for this activity.
            lead_minutes: Indicates the number of minutes the alarm will sounds before an activity is scheduled to
                start.
            alarm_due: Value sent with the request.
            series_id: A unique identifier that represents the activity. The id that is returned is based on if it is a
                recurring or not. Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            duration: The difference between the start time and end time of the
                {act.web.api.models.Activities.ActivityOccurrence}.
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            accessor_id: The unique id of the activity accessor who's view of the this.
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
            self._with_raw_response.tasks_post_scheduled_for_activity_8_c8_b84_e3(
                user_id,
                format_=format_,
                id_=id_,
                is_cleared=is_cleared,
                is_alarm_cleared=is_alarm_cleared,
                is_alarmed=is_alarmed,
                lead_minutes=lead_minutes,
                alarm_due=alarm_due,
                series_id=series_id,
                original_time=original_time,
                start_time=start_time,
                end_time=end_time,
                duration=duration,
                external_id=external_id,
                calendar_uid=calendar_uid,
                accessor_id=accessor_id,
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

    def tasks_post_tasks_87_e31868(
        self,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        series_id: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        duration: str | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        accessor_id: str | None = None,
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
    ) -> ActWebApiModelsActivitiesActivityOccurrence:
        """Send a ``POST`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Turns on/off an alarm for this activity.
            lead_minutes: Indicates the number of minutes the alarm will sounds before an activity is scheduled to
                start.
            alarm_due: Value sent with the request.
            series_id: A unique identifier that represents the activity. The id that is returned is based on if it is a
                recurring or not. Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            duration: The difference between the start time and end time of the
                {act.web.api.models.Activities.ActivityOccurrence}.
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            accessor_id: The unique id of the activity accessor who's view of the this.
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
            self._with_raw_response.tasks_post_tasks_87_e31868(
                format_=format_,
                id_=id_,
                is_cleared=is_cleared,
                is_alarm_cleared=is_alarm_cleared,
                is_alarmed=is_alarmed,
                lead_minutes=lead_minutes,
                alarm_due=alarm_due,
                series_id=series_id,
                original_time=original_time,
                start_time=start_time,
                end_time=end_time,
                duration=duration,
                external_id=external_id,
                calendar_uid=calendar_uid,
                accessor_id=accessor_id,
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

    def tasks_put_associated_tasks_from_contact_70092312(
        self, contact_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsActivitiesActivityOccurrence:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            task_id: The unique identifier (id) for a given task.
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
            self._with_raw_response.tasks_put_associated_tasks_from_contact_70092312(
                contact_id, task_id, request_options=request_options
            ),
        )

    def tasks_put_clear_all_task_alarms_bfab9_d20(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.tasks_put_clear_all_task_alarms_bfab9_d20(request_options=request_options)
        )

    def tasks_put_clear_task_alarms_multi_6_d1600_dd(
        self, *, ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            ids: IDs of the alarms to clear. Accepts either the 44-character composite format (activityId + MMddyyyy, as
                returned by the alarms endpoint) or a plain 36-character GUID (activityId only). When a GUID-only ID is
                provided, all occurrences of that activity within the configured search range are cleared.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.tasks_put_clear_task_alarms_multi_6_d1600_dd(
                ids=ids, request_options=request_options
            ),
        )

    def tasks_put_clear_task_alarms_a1_bc070_f(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsActivitiesClearActivity:
        """Send a ``PUT`` request.

        Args:
            id_: The alarm identifier — either the 44-character composite format (activityId+MMddyyyy) or a plain
                36-character activity GUID.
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
            self._with_raw_response.tasks_put_clear_task_alarms_a1_bc070_f(id_, request_options=request_options)
        )

    def tasks_put_clear_task_0212212_a(
        self,
        *,
        result: ActWebApiModelsTasksClearResultType | ActWebApiModelsTasksClearResultTypeDict | None = None,
        history: ActWebApiModelsTasksClearTaskHistory | ActWebApiModelsTasksClearTaskHistoryDict | None = None,
        tasks: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsActivitiesClearActivity:
        """Send a ``PUT`` request.

        Args:
            result: Value sent with the request.
            history: Creates a history when clearing an activity
            tasks: List of tasks identifiers.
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
            self._with_raw_response.tasks_put_clear_task_0212212_a(
                result=result, history=history, tasks=tasks, request_options=request_options
            ),
        )

    def tasks_put_clear_task_4_bc27298(
        self,
        task_id: str,
        *,
        result: ActWebApiModelsTasksClearResultType | ActWebApiModelsTasksClearResultTypeDict | None = None,
        history: ActWebApiModelsTasksClearTaskHistory | ActWebApiModelsTasksClearTaskHistoryDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsActivitiesClearActivity:
        """Send a ``PUT`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
            result: Value sent with the request.
            history: Creates a history when clearing an activity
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
            self._with_raw_response.tasks_put_clear_task_4_bc27298(
                task_id, result=result, history=history, request_options=request_options
            ),
        )

    def tasks_put_duplicate_tasks_207483_be(
        self, *, tasks: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsActivitiesActivityOccurrence]:
        """Send a ``PUT`` request.

        Args:
            tasks: List of tasks identifiers.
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
            self._with_raw_response.tasks_put_duplicate_tasks_207483_be(tasks=tasks, request_options=request_options)
        )

    def tasks_put_duplicate_tasks_315_f2_fb1(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsActivitiesActivityOccurrence]:
        """Send a ``PUT`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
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
            self._with_raw_response.tasks_put_duplicate_tasks_315_f2_fb1(task_id, request_options=request_options)
        )

    def tasks_put_mark_all_task_snooze_alarms_read_25_db106_b(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.tasks_put_mark_all_task_snooze_alarms_read_25_db106_b(
                request_options=request_options
            ),
        )

    def tasks_put_mark_task_snooze_alarms_read_3_a2_bcc86(
        self, *, activity_ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            activity_ids: The ActivityID values of the activities to act on. Corresponds to the ActivityID field
                returned by the alarm endpoints.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.tasks_put_mark_task_snooze_alarms_read_3_a2_bcc86(
                activity_ids=activity_ids, request_options=request_options
            ),
        )

    def tasks_put_recurring_task_0777_aa11(
        self,
        recurring_id: str,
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
            recurring_id: The unique identifier (id) for a given recurring tasks.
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
            self._with_raw_response.tasks_put_recurring_task_0777_aa11(
                recurring_id,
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

    def tasks_put_scheduled_for_activity_625_fbbdc(
        self, task_id: str, user_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            task_id: The unique identifier (id) for a given task.
            user_id: The unique identifier (id) for the user that is organizing the task (ScheduledFor).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.tasks_put_scheduled_for_activity_625_fbbdc(
                task_id, user_id, request_options=request_options
            ),
        )

    def tasks_put_snooze_task_alarms_0_badf053(
        self,
        *,
        activity_ids: list[str] | None = None,
        snooze_minutes: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            activity_ids: The ActivityID values of the activities whose alarms should be snoozed. Corresponds to the
                ActivityID field returned by the alarm endpoints.
            snooze_minutes: The number of minutes to snooze the alarms for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.tasks_put_snooze_task_alarms_0_badf053(
                activity_ids=activity_ids, snooze_minutes=snooze_minutes, request_options=request_options
            ),
        )

    def tasks_put_tasks_f1_b2_c288(
        self,
        task_id: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        series_id: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        duration: str | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        accessor_id: str | None = None,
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
    ) -> ActWebApiModelsActivitiesActivityOccurrence:
        """Send a ``PUT`` request.

        Args:
            task_id: The unique identifier (id) for a given task.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Turns on/off an alarm for this activity.
            lead_minutes: Indicates the number of minutes the alarm will sounds before an activity is scheduled to
                start.
            alarm_due: Value sent with the request.
            series_id: A unique identifier that represents the activity. The id that is returned is based on if it is a
                recurring or not. Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            duration: The difference between the start time and end time of the
                {act.web.api.models.Activities.ActivityOccurrence}.
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            accessor_id: The unique id of the activity accessor who's view of the this.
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
            self._with_raw_response.tasks_put_tasks_f1_b2_c288(
                task_id,
                format_=format_,
                id_=id_,
                is_cleared=is_cleared,
                is_alarm_cleared=is_alarm_cleared,
                is_alarmed=is_alarmed,
                lead_minutes=lead_minutes,
                alarm_due=alarm_due,
                series_id=series_id,
                original_time=original_time,
                start_time=start_time,
                end_time=end_time,
                duration=duration,
                external_id=external_id,
                calendar_uid=calendar_uid,
                accessor_id=accessor_id,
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
    def with_raw_response(self) -> TasksWithRawResponse:
        return self._with_raw_response


class AsyncTasks:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncTasksWithRawResponse(client, server)

    async def tasks_delete_associated_tasks_from_contact_b922_c336(
        self, contact_id: str, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            task_id: The unique identifier (id) for a given task.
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
            await self._with_raw_response.tasks_delete_associated_tasks_from_contact_b922_c336(
                contact_id, task_id, request_options=request_options
            ),
        )

    async def tasks_delete_clear_task_3_dc85_a04(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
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
            await self._with_raw_response.tasks_delete_clear_task_3_dc85_a04(task_id, request_options=request_options)
        )

    async def tasks_delete_clear_task_e382_b558(
        self, *, tasks: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            tasks: List of tasks identifiers.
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
            await self._with_raw_response.tasks_delete_clear_task_e382_b558(
                tasks=tasks, request_options=request_options
            ),
        )

    async def tasks_delete_recurring_tasks_82_deae6_f(
        self, recurring_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """This will not remove activities that were part of the series and were rescheduled.

        Args:
            recurring_id: The unique identifier (id) for a given recurring tasks.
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
            await self._with_raw_response.tasks_delete_recurring_tasks_82_deae6_f(
                recurring_id, request_options=request_options
            ),
        )

    async def tasks_delete_task_79_c0_b39_f(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            task_id: A unique identifier (id) for a given task.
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
            await self._with_raw_response.tasks_delete_task_79_c0_b39_f(task_id, request_options=request_options)
        )

    async def tasks_delete_tasks_1_fef77_b8(
        self, *, tasks: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            tasks: List of tasks identifiers.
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
            await self._with_raw_response.tasks_delete_tasks_1_fef77_b8(tasks=tasks, request_options=request_options)
        )

    async def tasks_get_associated_tasks_from_company_eb48_d54_f(
        self,
        company_id: str,
        *,
        show_for: ShowForOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsActivitiesActivityOccurrence]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for a given company that is associated with a task.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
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
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.tasks_get_associated_tasks_from_company_eb48_d54_f(
                company_id, show_for=show_for, format_=format_, request_options=request_options
            ),
        )

    async def tasks_get_associated_tasks_from_contact_416_bb7_a5(
        self,
        contact_id: str,
        *,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsActivitiesActivityOccurrence]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact that is associated with a tasks.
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
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.tasks_get_associated_tasks_from_contact_416_bb7_a5(
                contact_id, format_=format_, request_options=request_options
            ),
        )

    async def tasks_get_associated_tasks_from_group_dcedde6_d(
        self,
        group_id: str,
        *,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsActivitiesActivityOccurrence]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group that is associated with a tasks.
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
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.tasks_get_associated_tasks_from_group_dcedde6_d(
                group_id, format_=format_, request_options=request_options
            ),
        )

    async def tasks_get_associated_tasks_from_opportunity_a2697_d87(
        self,
        opportunity_id: str,
        *,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsActivitiesActivityOccurrence]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity that is associated with a task.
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
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.tasks_get_associated_tasks_from_opportunity_a2697_d87(
                opportunity_id, format_=format_, request_options=request_options
            ),
        )

    async def tasks_get_recurring_tasks_662_bb41_b(
        self,
        *,
        format_: FormatOrStr | None = None,
        restriction: RestrictionOrStr | None = None,
        filter_by: FilterByOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsActivitiesActivitySeries]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            restriction: Controls how each recurring series is represented: All (every occurrence), FirstOccurrence (the
                first occurrence of each series - the default), or FirstUnclearedOccurrence (the first uncleared
                occurrence). Defaults to FirstOccurrence.
            filter_by: Controls how a startTime filter is interpreted: InRange (the default - the filter selects
                occurrences in the range, so a series spanning several ranges is returned once per range) or InSeries
                (the filter is applied to the first occurrence of the whole series, so each series is returned only from
                the range containing its first occurrence). InSeries requires a startTime filter and cannot be combined
                with restriction=FirstUnclearedOccurrence.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.tasks_get_recurring_tasks_662_bb41_b(
                format_=format_, restriction=restriction, filter_by=filter_by, request_options=request_options
            ),
        )

    async def tasks_get_recurring_tasks_6_d8_fb44_e(
        self,
        recurring_id: str,
        *,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsActivitiesActivitySeries:
        """Send a ``GET`` request.

        Args:
            recurring_id: The unique identifier (id) for a given recurring tasks.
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
            await self._with_raw_response.tasks_get_recurring_tasks_6_d8_fb44_e(
                recurring_id, format_=format_, request_options=request_options
            ),
        )

    async def tasks_get_task_alarm_updates_31784_c81(
        self, activity_ids: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsActivitiesAlarmedActivityChanges:
        """Send a ``GET`` request.

        Args:
            activity_ids: The activity IDs to check.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.tasks_get_task_alarm_updates_31784_c81(
                activity_ids, request_options=request_options
            ),
        )

    async def tasks_get_task_alarms_e7125_a25(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsActivitiesAlarmedActivity]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.tasks_get_task_alarms_e7125_a25(request_options=request_options))

    async def tasks_get_task_priorities_7082_f9_ff(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsActivitiesActivityPriority:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.tasks_get_task_priorities_7082_f9_ff(request_options=request_options)
        )

    async def tasks_get_tasks_82532732(
        self, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsActivitiesActivityOccurrence]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.tasks_get_tasks_82532732(format_=format_, request_options=request_options)
        )

    async def tasks_get_tasks_95690_a14(
        self,
        task_ids: list[str],
        *,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsActivitiesActivityOccurrence]:
        """Send a ``GET`` request.

        Args:
            task_ids: An array of unique identifier (id) for a given tasks.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.tasks_get_tasks_95690_a14(
                task_ids, format_=format_, request_options=request_options
            ),
        )

    async def tasks_get_tasks_a7_ae9362(
        self,
        task_id: str,
        *,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsActivitiesActivityOccurrence:
        """Send a ``GET`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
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
            await self._with_raw_response.tasks_get_tasks_a7_ae9362(
                task_id, format_=format_, request_options=request_options
            ),
        )

    async def tasks_patch_recurring_tasks_ae95_dd6_c(
        self,
        recurring_id: str,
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
            recurring_id: The unique identifier (id) for a given recurring tasks.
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
            await self._with_raw_response.tasks_patch_recurring_tasks_ae95_dd6_c(
                recurring_id,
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

    async def tasks_patch_tasks_419_eca90(
        self,
        task_id: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        series_id: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        duration: str | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        accessor_id: str | None = None,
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
    ) -> ActWebApiModelsActivitiesActivityOccurrence:
        """Send a ``PATCH`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Turns on/off an alarm for this activity.
            lead_minutes: Indicates the number of minutes the alarm will sounds before an activity is scheduled to
                start.
            alarm_due: Value sent with the request.
            series_id: A unique identifier that represents the activity. The id that is returned is based on if it is a
                recurring or not. Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            duration: The difference between the start time and end time of the
                {act.web.api.models.Activities.ActivityOccurrence}.
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            accessor_id: The unique id of the activity accessor who's view of the this.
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
            await self._with_raw_response.tasks_patch_tasks_419_eca90(
                task_id,
                format_=format_,
                id_=id_,
                is_cleared=is_cleared,
                is_alarm_cleared=is_alarm_cleared,
                is_alarmed=is_alarmed,
                lead_minutes=lead_minutes,
                alarm_due=alarm_due,
                series_id=series_id,
                original_time=original_time,
                start_time=start_time,
                end_time=end_time,
                duration=duration,
                external_id=external_id,
                calendar_uid=calendar_uid,
                accessor_id=accessor_id,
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

    async def tasks_post_recurring_task_6_d08_c5_a4(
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
            await self._with_raw_response.tasks_post_recurring_task_6_d08_c5_a4(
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

    async def tasks_post_scheduled_for_activity_8_c8_b84_e3(
        self,
        user_id: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        series_id: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        duration: str | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        accessor_id: str | None = None,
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
    ) -> ActWebApiModelsActivitiesActivityOccurrence:
        """Send a ``POST`` request.

        Args:
            user_id: The unique identifier (id) for the user that is organizing the task (ScheduledFor).
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Turns on/off an alarm for this activity.
            lead_minutes: Indicates the number of minutes the alarm will sounds before an activity is scheduled to
                start.
            alarm_due: Value sent with the request.
            series_id: A unique identifier that represents the activity. The id that is returned is based on if it is a
                recurring or not. Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            duration: The difference between the start time and end time of the
                {act.web.api.models.Activities.ActivityOccurrence}.
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            accessor_id: The unique id of the activity accessor who's view of the this.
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
            await self._with_raw_response.tasks_post_scheduled_for_activity_8_c8_b84_e3(
                user_id,
                format_=format_,
                id_=id_,
                is_cleared=is_cleared,
                is_alarm_cleared=is_alarm_cleared,
                is_alarmed=is_alarmed,
                lead_minutes=lead_minutes,
                alarm_due=alarm_due,
                series_id=series_id,
                original_time=original_time,
                start_time=start_time,
                end_time=end_time,
                duration=duration,
                external_id=external_id,
                calendar_uid=calendar_uid,
                accessor_id=accessor_id,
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

    async def tasks_post_tasks_87_e31868(
        self,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        series_id: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        duration: str | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        accessor_id: str | None = None,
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
    ) -> ActWebApiModelsActivitiesActivityOccurrence:
        """Send a ``POST`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Turns on/off an alarm for this activity.
            lead_minutes: Indicates the number of minutes the alarm will sounds before an activity is scheduled to
                start.
            alarm_due: Value sent with the request.
            series_id: A unique identifier that represents the activity. The id that is returned is based on if it is a
                recurring or not. Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            duration: The difference between the start time and end time of the
                {act.web.api.models.Activities.ActivityOccurrence}.
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            accessor_id: The unique id of the activity accessor who's view of the this.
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
            await self._with_raw_response.tasks_post_tasks_87_e31868(
                format_=format_,
                id_=id_,
                is_cleared=is_cleared,
                is_alarm_cleared=is_alarm_cleared,
                is_alarmed=is_alarmed,
                lead_minutes=lead_minutes,
                alarm_due=alarm_due,
                series_id=series_id,
                original_time=original_time,
                start_time=start_time,
                end_time=end_time,
                duration=duration,
                external_id=external_id,
                calendar_uid=calendar_uid,
                accessor_id=accessor_id,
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

    async def tasks_put_associated_tasks_from_contact_70092312(
        self, contact_id: str, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsActivitiesActivityOccurrence:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            task_id: The unique identifier (id) for a given task.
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
            await self._with_raw_response.tasks_put_associated_tasks_from_contact_70092312(
                contact_id, task_id, request_options=request_options
            ),
        )

    async def tasks_put_clear_all_task_alarms_bfab9_d20(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.tasks_put_clear_all_task_alarms_bfab9_d20(request_options=request_options)
        )

    async def tasks_put_clear_task_alarms_multi_6_d1600_dd(
        self, *, ids: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            ids: IDs of the alarms to clear. Accepts either the 44-character composite format (activityId + MMddyyyy, as
                returned by the alarms endpoint) or a plain 36-character GUID (activityId only). When a GUID-only ID is
                provided, all occurrences of that activity within the configured search range are cleared.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.tasks_put_clear_task_alarms_multi_6_d1600_dd(
                ids=ids, request_options=request_options
            ),
        )

    async def tasks_put_clear_task_alarms_a1_bc070_f(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsActivitiesClearActivity:
        """Send a ``PUT`` request.

        Args:
            id_: The alarm identifier — either the 44-character composite format (activityId+MMddyyyy) or a plain
                36-character activity GUID.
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
            await self._with_raw_response.tasks_put_clear_task_alarms_a1_bc070_f(id_, request_options=request_options)
        )

    async def tasks_put_clear_task_0212212_a(
        self,
        *,
        result: ActWebApiModelsTasksClearResultType | ActWebApiModelsTasksClearResultTypeDict | None = None,
        history: ActWebApiModelsTasksClearTaskHistory | ActWebApiModelsTasksClearTaskHistoryDict | None = None,
        tasks: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsActivitiesClearActivity:
        """Send a ``PUT`` request.

        Args:
            result: Value sent with the request.
            history: Creates a history when clearing an activity
            tasks: List of tasks identifiers.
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
            await self._with_raw_response.tasks_put_clear_task_0212212_a(
                result=result, history=history, tasks=tasks, request_options=request_options
            ),
        )

    async def tasks_put_clear_task_4_bc27298(
        self,
        task_id: str,
        *,
        result: ActWebApiModelsTasksClearResultType | ActWebApiModelsTasksClearResultTypeDict | None = None,
        history: ActWebApiModelsTasksClearTaskHistory | ActWebApiModelsTasksClearTaskHistoryDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsActivitiesClearActivity:
        """Send a ``PUT`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
            result: Value sent with the request.
            history: Creates a history when clearing an activity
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
            await self._with_raw_response.tasks_put_clear_task_4_bc27298(
                task_id, result=result, history=history, request_options=request_options
            ),
        )

    async def tasks_put_duplicate_tasks_207483_be(
        self, *, tasks: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsActivitiesActivityOccurrence]:
        """Send a ``PUT`` request.

        Args:
            tasks: List of tasks identifiers.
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
            await self._with_raw_response.tasks_put_duplicate_tasks_207483_be(
                tasks=tasks, request_options=request_options
            ),
        )

    async def tasks_put_duplicate_tasks_315_f2_fb1(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsActivitiesActivityOccurrence]:
        """Send a ``PUT`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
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
            await self._with_raw_response.tasks_put_duplicate_tasks_315_f2_fb1(task_id, request_options=request_options)
        )

    async def tasks_put_mark_all_task_snooze_alarms_read_25_db106_b(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.tasks_put_mark_all_task_snooze_alarms_read_25_db106_b(
                request_options=request_options
            ),
        )

    async def tasks_put_mark_task_snooze_alarms_read_3_a2_bcc86(
        self, *, activity_ids: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            activity_ids: The ActivityID values of the activities to act on. Corresponds to the ActivityID field
                returned by the alarm endpoints.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.tasks_put_mark_task_snooze_alarms_read_3_a2_bcc86(
                activity_ids=activity_ids, request_options=request_options
            ),
        )

    async def tasks_put_recurring_task_0777_aa11(
        self,
        recurring_id: str,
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
            recurring_id: The unique identifier (id) for a given recurring tasks.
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
            await self._with_raw_response.tasks_put_recurring_task_0777_aa11(
                recurring_id,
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

    async def tasks_put_scheduled_for_activity_625_fbbdc(
        self, task_id: str, user_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            task_id: The unique identifier (id) for a given task.
            user_id: The unique identifier (id) for the user that is organizing the task (ScheduledFor).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.tasks_put_scheduled_for_activity_625_fbbdc(
                task_id, user_id, request_options=request_options
            ),
        )

    async def tasks_put_snooze_task_alarms_0_badf053(
        self,
        *,
        activity_ids: list[str] | None = None,
        snooze_minutes: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``PUT`` request.

        Args:
            activity_ids: The ActivityID values of the activities whose alarms should be snoozed. Corresponds to the
                ActivityID field returned by the alarm endpoints.
            snooze_minutes: The number of minutes to snooze the alarms for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.tasks_put_snooze_task_alarms_0_badf053(
                activity_ids=activity_ids, snooze_minutes=snooze_minutes, request_options=request_options
            ),
        )

    async def tasks_put_tasks_f1_b2_c288(
        self,
        task_id: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        series_id: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        duration: str | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        accessor_id: str | None = None,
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
    ) -> ActWebApiModelsActivitiesActivityOccurrence:
        """Send a ``PUT`` request.

        Args:
            task_id: The unique identifier (id) for a given task.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Turns on/off an alarm for this activity.
            lead_minutes: Indicates the number of minutes the alarm will sounds before an activity is scheduled to
                start.
            alarm_due: Value sent with the request.
            series_id: A unique identifier that represents the activity. The id that is returned is based on if it is a
                recurring or not. Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            duration: The difference between the start time and end time of the
                {act.web.api.models.Activities.ActivityOccurrence}.
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            accessor_id: The unique id of the activity accessor who's view of the this.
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
            await self._with_raw_response.tasks_put_tasks_f1_b2_c288(
                task_id,
                format_=format_,
                id_=id_,
                is_cleared=is_cleared,
                is_alarm_cleared=is_alarm_cleared,
                is_alarmed=is_alarmed,
                lead_minutes=lead_minutes,
                alarm_due=alarm_due,
                series_id=series_id,
                original_time=original_time,
                start_time=start_time,
                end_time=end_time,
                duration=duration,
                external_id=external_id,
                calendar_uid=calendar_uid,
                accessor_id=accessor_id,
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
    def with_raw_response(self) -> AsyncTasksWithRawResponse:
        return self._with_raw_response


class TasksWithRawResponse(BaseRawResponse[RawClient, Server]):
    def tasks_delete_associated_tasks_from_contact_b922_c336(
        self, contact_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksDeleteAssociatedTasksFromContactB922C336ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            task_id: The unique identifier (id) for a given task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/associated-tasks/{taskId}"),
            path_params=[param[str]("contactId", contact_id), param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tasks_delete_associated_tasks_from_contact_b922_c336_error_mapper,
            request_options=request_options,
        )

    def tasks_delete_clear_task_3_dc85_a04(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksDeleteClearTask3Dc85A04ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/tasks/{taskId}/clear"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tasks_delete_clear_task3_dc85_a04_error_mapper,
            request_options=request_options,
        )

    def tasks_delete_clear_task_e382_b558(
        self, *, tasks: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksDeleteClearTaskE382B558ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            tasks: List of tasks identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/tasks/clear"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("tasks", tasks)),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tasks_delete_clear_task_e382_b558_error_mapper,
            request_options=request_options,
        )

    def tasks_delete_recurring_tasks_82_deae6_f(
        self, recurring_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksDeleteRecurringTasks82Deae6FErrorBody]:
        """This will not remove activities that were part of the series and were rescheduled.

        Args:
            recurring_id: The unique identifier (id) for a given recurring tasks.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/recurring-tasks/{recurringId}"),
            path_params=[param[str]("recurringId", recurring_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tasks_delete_recurring_tasks82_deae6_f_error_mapper,
            request_options=request_options,
        )

    def tasks_delete_task_79_c0_b39_f(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksDeleteTask79C0B39FErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            task_id: A unique identifier (id) for a given task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tasks_delete_task79_c0_b39_f_error_mapper,
            request_options=request_options,
        )

    def tasks_delete_tasks_1_fef77_b8(
        self, *, tasks: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksDeleteTasks1Fef77B8ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            tasks: List of tasks identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/tasks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("tasks", tasks)),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tasks_delete_tasks1_fef77_b8_error_mapper,
            request_options=request_options,
        )

    def tasks_get_associated_tasks_from_company_eb48_d54_f(
        self,
        company_id: str,
        *,
        show_for: ShowForOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetAssociatedTasksFromCompanyEb48D54FErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for a given company that is associated with a task.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/{companyId}/associated-tasks"),
            path_params=[param[str]("companyId", company_id)],
            query_params=[
                param[ShowForOrStr | None]("showFor", show_for),
                param[FormatOrStr | None]("format", format_),
            ],
            decoder=json_decoder[list[ActWebApiModelsActivitiesActivityOccurrence]],
            error_mapper=tasks_get_associated_tasks_from_company_eb48_d54_f_error_mapper,
            request_options=request_options,
        )

    def tasks_get_associated_tasks_from_contact_416_bb7_a5(
        self,
        contact_id: str,
        *,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetAssociatedTasksFromContact416Bb7A5ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact that is associated with a tasks.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{contactId}/associated-tasks"),
            path_params=[param[str]("contactId", contact_id)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsActivitiesActivityOccurrence]],
            error_mapper=tasks_get_associated_tasks_from_contact416_bb7_a5_error_mapper,
            request_options=request_options,
        )

    def tasks_get_associated_tasks_from_group_dcedde6_d(
        self, group_id: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetAssociatedTasksFromGroupDcedde6DErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group that is associated with a tasks.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups/{groupId}/associated-tasks"),
            path_params=[param[str]("groupId", group_id)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsActivitiesActivityOccurrence]],
            error_mapper=tasks_get_associated_tasks_from_group_dcedde6_d_error_mapper,
            request_options=request_options,
        )

    def tasks_get_associated_tasks_from_opportunity_a2697_d87(
        self,
        opportunity_id: str,
        *,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetAssociatedTasksFromOpportunityA2697D87ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity that is associated with a task.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-tasks"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsActivitiesActivityOccurrence]],
            error_mapper=tasks_get_associated_tasks_from_opportunity_a2697_d87_error_mapper,
            request_options=request_options,
        )

    def tasks_get_recurring_tasks_662_bb41_b(
        self,
        *,
        format_: FormatOrStr | None = None,
        restriction: RestrictionOrStr | None = None,
        filter_by: FilterByOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsActivitiesActivitySeries], TasksGetRecurringTasks662Bb41BErrorBody]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            restriction: Controls how each recurring series is represented: All (every occurrence), FirstOccurrence (the
                first occurrence of each series - the default), or FirstUnclearedOccurrence (the first uncleared
                occurrence). Defaults to FirstOccurrence.
            filter_by: Controls how a startTime filter is interpreted: InRange (the default - the filter selects
                occurrences in the range, so a series spanning several ranges is returned once per range) or InSeries
                (the filter is applied to the first occurrence of the whole series, so each series is returned only from
                the range containing its first occurrence). InSeries requires a startTime filter and cannot be combined
                with restriction=FirstUnclearedOccurrence.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/recurring-tasks"),
            query_params=[
                param[FormatOrStr | None]("format", format_),
                param[RestrictionOrStr | None]("restriction", restriction),
                param[FilterByOrStr | None]("filterBy", filter_by),
            ],
            decoder=json_decoder[list[ActWebApiModelsActivitiesActivitySeries]],
            error_mapper=tasks_get_recurring_tasks662_bb41_b_error_mapper,
            request_options=request_options,
        )

    def tasks_get_recurring_tasks_6_d8_fb44_e(
        self,
        recurring_id: str,
        *,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsActivitiesActivitySeries, TasksGetRecurringTasks6D8Fb44EErrorBody]:
        """Send a ``GET`` request.

        Args:
            recurring_id: The unique identifier (id) for a given recurring tasks.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/recurring-tasks/{recurringId}"),
            path_params=[param[str]("recurringId", recurring_id)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[ActWebApiModelsActivitiesActivitySeries],
            error_mapper=tasks_get_recurring_tasks6_d8_fb44_e_error_mapper,
            request_options=request_options,
        )

    def tasks_get_task_alarm_updates_31784_c81(
        self, activity_ids: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsActivitiesAlarmedActivityChanges, TasksGetTaskAlarmUpdates31784C81ErrorBody]:
        """Send a ``GET`` request.

        Args:
            activity_ids: The activity IDs to check.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/tasks/alarms/updates"),
            query_params=[param[list[str]]("activityIds", activity_ids)],
            decoder=json_decoder[ActWebApiModelsActivitiesAlarmedActivityChanges],
            error_mapper=tasks_get_task_alarm_updates31784_c81_error_mapper,
            request_options=request_options,
        )

    def tasks_get_task_alarms_e7125_a25(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsActivitiesAlarmedActivity], TasksGetTaskAlarmsE7125A25ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/tasks/alarms"),
            decoder=json_decoder[list[ActWebApiModelsActivitiesAlarmedActivity]],
            error_mapper=tasks_get_task_alarms_e7125_a25_error_mapper,
            request_options=request_options,
        )

    def tasks_get_task_priorities_7082_f9_ff(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsActivitiesActivityPriority, TasksGetTaskPriorities7082F9FfErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/tasks/priorities"),
            decoder=json_decoder[ActWebApiModelsActivitiesActivityPriority],
            error_mapper=tasks_get_task_priorities7082_f9_ff_error_mapper,
            request_options=request_options,
        )

    def tasks_get_tasks_82532732(
        self, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetTasks82532732ErrorBody]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/tasks"),
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsActivitiesActivityOccurrence]],
            error_mapper=tasks_get_tasks82532732_error_mapper,
            request_options=request_options,
        )

    def tasks_get_tasks_95690_a14(
        self,
        task_ids: list[str],
        *,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetTasks95690A14ErrorBody]:
        """Send a ``GET`` request.

        Args:
            task_ids: An array of unique identifier (id) for a given tasks.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/tasks-lists"),
            query_params=[param[list[str]]("taskIds", task_ids), param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsActivitiesActivityOccurrence]],
            error_mapper=tasks_get_tasks95690_a14_error_mapper,
            request_options=request_options,
        )

    def tasks_get_tasks_a7_ae9362(
        self, task_id: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksGetTasksA7Ae9362ErrorBody]:
        """Send a ``GET`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[ActWebApiModelsActivitiesActivityOccurrence],
            error_mapper=tasks_get_tasks_a7_ae9362_error_mapper,
            request_options=request_options,
        )

    def tasks_patch_recurring_tasks_ae95_dd6_c(
        self,
        recurring_id: str,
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
    ) -> ApiResult[ActWebApiModelsActivitiesActivitySeries, TasksPatchRecurringTasksAe95Dd6CErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            recurring_id: The unique identifier (id) for a given recurring tasks.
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
            url_template=self._server.default("/api/recurring-tasks/{recurringId}"),
            path_params=[param[str]("recurringId", recurring_id)],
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
            error_mapper=tasks_patch_recurring_tasks_ae95_dd6_c_error_mapper,
            request_options=request_options,
        )

    def tasks_patch_tasks_419_eca90(
        self,
        task_id: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        series_id: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        duration: str | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        accessor_id: str | None = None,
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
    ) -> ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksPatchTasks419Eca90ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Turns on/off an alarm for this activity.
            lead_minutes: Indicates the number of minutes the alarm will sounds before an activity is scheduled to
                start.
            alarm_due: Value sent with the request.
            series_id: A unique identifier that represents the activity. The id that is returned is based on if it is a
                recurring or not. Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            duration: The difference between the start time and end time of the
                {act.web.api.models.Activities.ActivityOccurrence}.
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            accessor_id: The unique id of the activity accessor who's view of the this.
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
            url_template=self._server.default("/api/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[bool | None]("isCleared", is_cleared),
                param[bool | None]("isAlarmCleared", is_alarm_cleared),
                param[bool | None]("isAlarmed", is_alarmed),
                param[int | None]("leadMinutes", lead_minutes),
                param[str | None]("alarmDue", alarm_due),
                param[str | None]("seriesID", series_id),
                param[RFC3339DateTime | None]("originalTime", original_time),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("duration", duration),
                param[str | None]("externalId", external_id),
                param[str | None]("calendarUid", calendar_uid),
                param[str | None]("accessorId", accessor_id),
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
            decoder=json_decoder[ActWebApiModelsActivitiesActivityOccurrence],
            error_mapper=tasks_patch_tasks419_eca90_error_mapper,
            request_options=request_options,
        )

    def tasks_post_recurring_task_6_d08_c5_a4(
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
    ) -> ApiResult[ActWebApiModelsActivitiesActivitySeries, TasksPostRecurringTask6D08C5A4ErrorBody]:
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
            url_template=self._server.default("/api/recurring-tasks"),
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
            error_mapper=tasks_post_recurring_task6_d08_c5_a4_error_mapper,
            request_options=request_options,
        )

    def tasks_post_scheduled_for_activity_8_c8_b84_e3(
        self,
        user_id: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        series_id: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        duration: str | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        accessor_id: str | None = None,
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
    ) -> ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksPostScheduledForActivity8C8B84E3ErrorBody]:
        """Send a ``POST`` request.

        Args:
            user_id: The unique identifier (id) for the user that is organizing the task (ScheduledFor).
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Turns on/off an alarm for this activity.
            lead_minutes: Indicates the number of minutes the alarm will sounds before an activity is scheduled to
                start.
            alarm_due: Value sent with the request.
            series_id: A unique identifier that represents the activity. The id that is returned is based on if it is a
                recurring or not. Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            duration: The difference between the start time and end time of the
                {act.web.api.models.Activities.ActivityOccurrence}.
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            accessor_id: The unique id of the activity accessor who's view of the this.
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
            url_template=self._server.default("/api/organizers/{userId}/tasks"),
            path_params=[param[str]("userId", user_id)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[bool | None]("isCleared", is_cleared),
                param[bool | None]("isAlarmCleared", is_alarm_cleared),
                param[bool | None]("isAlarmed", is_alarmed),
                param[int | None]("leadMinutes", lead_minutes),
                param[str | None]("alarmDue", alarm_due),
                param[str | None]("seriesID", series_id),
                param[RFC3339DateTime | None]("originalTime", original_time),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("duration", duration),
                param[str | None]("externalId", external_id),
                param[str | None]("calendarUid", calendar_uid),
                param[str | None]("accessorId", accessor_id),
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
            decoder=json_decoder[ActWebApiModelsActivitiesActivityOccurrence],
            error_mapper=tasks_post_scheduled_for_activity8_c8_b84_e3_error_mapper,
            request_options=request_options,
        )

    def tasks_post_tasks_87_e31868(
        self,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        series_id: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        duration: str | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        accessor_id: str | None = None,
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
    ) -> ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksPostTasks87E31868ErrorBody]:
        """Send a ``POST`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Turns on/off an alarm for this activity.
            lead_minutes: Indicates the number of minutes the alarm will sounds before an activity is scheduled to
                start.
            alarm_due: Value sent with the request.
            series_id: A unique identifier that represents the activity. The id that is returned is based on if it is a
                recurring or not. Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            duration: The difference between the start time and end time of the
                {act.web.api.models.Activities.ActivityOccurrence}.
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            accessor_id: The unique id of the activity accessor who's view of the this.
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
            url_template=self._server.default("/api/tasks"),
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[bool | None]("isCleared", is_cleared),
                param[bool | None]("isAlarmCleared", is_alarm_cleared),
                param[bool | None]("isAlarmed", is_alarmed),
                param[int | None]("leadMinutes", lead_minutes),
                param[str | None]("alarmDue", alarm_due),
                param[str | None]("seriesID", series_id),
                param[RFC3339DateTime | None]("originalTime", original_time),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("duration", duration),
                param[str | None]("externalId", external_id),
                param[str | None]("calendarUid", calendar_uid),
                param[str | None]("accessorId", accessor_id),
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
            decoder=json_decoder[ActWebApiModelsActivitiesActivityOccurrence],
            error_mapper=tasks_post_tasks87_e31868_error_mapper,
            request_options=request_options,
        )

    def tasks_put_associated_tasks_from_contact_70092312(
        self, contact_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksPutAssociatedTasksFromContact70092312ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            task_id: The unique identifier (id) for a given task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/associated-tasks/{taskId}"),
            path_params=[param[str]("contactId", contact_id), param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[ActWebApiModelsActivitiesActivityOccurrence],
            error_mapper=tasks_put_associated_tasks_from_contact70092312_error_mapper,
            request_options=request_options,
        )

    def tasks_put_clear_all_task_alarms_bfab9_d20(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksPutClearAllTaskAlarmsBfab9D20ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/clear-all-alarms"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tasks_put_clear_all_task_alarms_bfab9_d20_error_mapper,
            request_options=request_options,
        )

    def tasks_put_clear_task_alarms_multi_6_d1600_dd(
        self, *, ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksPutClearTaskAlarmsMulti6D1600DdErrorBody]:
        """Send a ``PUT`` request.

        Args:
            ids: IDs of the alarms to clear. Accepts either the 44-character composite format (activityId + MMddyyyy, as
                returned by the alarms endpoint) or a plain 36-character GUID (activityId only). When a GUID-only ID is
                provided, all occurrences of that activity within the configured search range are cleared.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/clear-alarms"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("ids", ids)),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tasks_put_clear_task_alarms_multi6_d1600_dd_error_mapper,
            request_options=request_options,
        )

    def tasks_put_clear_task_alarms_a1_bc070_f(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsActivitiesClearActivity, TasksPutClearTaskAlarmsA1Bc070FErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The alarm identifier — either the 44-character composite format (activityId+MMddyyyy) or a plain
                36-character activity GUID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/{id}/clear-alarms"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[ActWebApiModelsActivitiesClearActivity],
            error_mapper=tasks_put_clear_task_alarms_a1_bc070_f_error_mapper,
            request_options=request_options,
        )

    def tasks_put_clear_task_0212212_a(
        self,
        *,
        result: ActWebApiModelsTasksClearResultType | ActWebApiModelsTasksClearResultTypeDict | None = None,
        history: ActWebApiModelsTasksClearTaskHistory | ActWebApiModelsTasksClearTaskHistoryDict | None = None,
        tasks: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsActivitiesClearActivity, TasksPutClearTask0212212AErrorBody]:
        """Send a ``PUT`` request.

        Args:
            result: Value sent with the request.
            history: Creates a history when clearing an activity
            tasks: List of tasks identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/clear"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActWebApiModelsTasksClearResultType | ActWebApiModelsTasksClearResultTypeDict | None](
                    "result", result
                ),
                param[ActWebApiModelsTasksClearTaskHistory | ActWebApiModelsTasksClearTaskHistoryDict | None](
                    "history", history
                ),
                param[list[str] | None]("tasks", tasks),
            ),
            decoder=json_decoder[ActWebApiModelsActivitiesClearActivity],
            error_mapper=tasks_put_clear_task0212212_a_error_mapper,
            request_options=request_options,
        )

    def tasks_put_clear_task_4_bc27298(
        self,
        task_id: str,
        *,
        result: ActWebApiModelsTasksClearResultType | ActWebApiModelsTasksClearResultTypeDict | None = None,
        history: ActWebApiModelsTasksClearTaskHistory | ActWebApiModelsTasksClearTaskHistoryDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsActivitiesClearActivity, TasksPutClearTask4Bc27298ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
            result: Value sent with the request.
            history: Creates a history when clearing an activity
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/{taskId}/clear"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActWebApiModelsTasksClearResultType | ActWebApiModelsTasksClearResultTypeDict | None](
                    "result", result
                ),
                param[ActWebApiModelsTasksClearTaskHistory | ActWebApiModelsTasksClearTaskHistoryDict | None](
                    "history", history
                ),
            ),
            decoder=json_decoder[ActWebApiModelsActivitiesClearActivity],
            error_mapper=tasks_put_clear_task4_bc27298_error_mapper,
            request_options=request_options,
        )

    def tasks_put_duplicate_tasks_207483_be(
        self, *, tasks: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsActivitiesActivityOccurrence], TasksPutDuplicateTasks207483BeErrorBody]:
        """Send a ``PUT`` request.

        Args:
            tasks: List of tasks identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/duplicate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("tasks", tasks)),
            decoder=json_decoder[list[ActWebApiModelsActivitiesActivityOccurrence]],
            error_mapper=tasks_put_duplicate_tasks207483_be_error_mapper,
            request_options=request_options,
        )

    def tasks_put_duplicate_tasks_315_f2_fb1(
        self, task_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsActivitiesActivityOccurrence], TasksPutDuplicateTasks315F2Fb1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/{taskId}/duplicate"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsActivitiesActivityOccurrence]],
            error_mapper=tasks_put_duplicate_tasks315_f2_fb1_error_mapper,
            request_options=request_options,
        )

    def tasks_put_mark_all_task_snooze_alarms_read_25_db106_b(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksPutMarkAllTaskSnoozeAlarmsRead25Db106BErrorBody]:
        """Send a ``PUT`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/alarms/mark-all-snooze-read"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tasks_put_mark_all_task_snooze_alarms_read25_db106_b_error_mapper,
            request_options=request_options,
        )

    def tasks_put_mark_task_snooze_alarms_read_3_a2_bcc86(
        self, *, activity_ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksPutMarkTaskSnoozeAlarmsRead3A2Bcc86ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            activity_ids: The ActivityID values of the activities to act on. Corresponds to the ActivityID field
                returned by the alarm endpoints.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/alarms/mark-snooze-read"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("activityIds", activity_ids)),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tasks_put_mark_task_snooze_alarms_read3_a2_bcc86_error_mapper,
            request_options=request_options,
        )

    def tasks_put_recurring_task_0777_aa11(
        self,
        recurring_id: str,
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
    ) -> ApiResult[ActWebApiModelsActivitiesActivitySeries, TasksPutRecurringTask0777Aa11ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            recurring_id: The unique identifier (id) for a given recurring tasks.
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
            url_template=self._server.default("/api/recurring-tasks/{recurringId}"),
            path_params=[param[str]("recurringId", recurring_id)],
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
            error_mapper=tasks_put_recurring_task0777_aa11_error_mapper,
            request_options=request_options,
        )

    def tasks_put_scheduled_for_activity_625_fbbdc(
        self, task_id: str, user_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksPutScheduledForActivity625FbbdcErrorBody]:
        """Send a ``PUT`` request.

        Args:
            task_id: The unique identifier (id) for a given task.
            user_id: The unique identifier (id) for the user that is organizing the task (ScheduledFor).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/organizers/{userId}/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id), param[str]("userId", user_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tasks_put_scheduled_for_activity625_fbbdc_error_mapper,
            request_options=request_options,
        )

    def tasks_put_snooze_task_alarms_0_badf053(
        self,
        *,
        activity_ids: list[str] | None = None,
        snooze_minutes: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TasksPutSnoozeTaskAlarms0Badf053ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            activity_ids: The ActivityID values of the activities whose alarms should be snoozed. Corresponds to the
                ActivityID field returned by the alarm endpoints.
            snooze_minutes: The number of minutes to snooze the alarms for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/alarms/snooze"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[list[str] | None]("activityIds", activity_ids), param[int | None]("snoozeMinutes", snooze_minutes)
            ),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=tasks_put_snooze_task_alarms0_badf053_error_mapper,
            request_options=request_options,
        )

    def tasks_put_tasks_f1_b2_c288(
        self,
        task_id: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        series_id: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        duration: str | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        accessor_id: str | None = None,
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
    ) -> ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksPutTasksF1B2C288ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            task_id: The unique identifier (id) for a given task.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Turns on/off an alarm for this activity.
            lead_minutes: Indicates the number of minutes the alarm will sounds before an activity is scheduled to
                start.
            alarm_due: Value sent with the request.
            series_id: A unique identifier that represents the activity. The id that is returned is based on if it is a
                recurring or not. Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            duration: The difference between the start time and end time of the
                {act.web.api.models.Activities.ActivityOccurrence}.
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            accessor_id: The unique id of the activity accessor who's view of the this.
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
            url_template=self._server.default("/api/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[bool | None]("isCleared", is_cleared),
                param[bool | None]("isAlarmCleared", is_alarm_cleared),
                param[bool | None]("isAlarmed", is_alarmed),
                param[int | None]("leadMinutes", lead_minutes),
                param[str | None]("alarmDue", alarm_due),
                param[str | None]("seriesID", series_id),
                param[RFC3339DateTime | None]("originalTime", original_time),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("duration", duration),
                param[str | None]("externalId", external_id),
                param[str | None]("calendarUid", calendar_uid),
                param[str | None]("accessorId", accessor_id),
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
            decoder=json_decoder[ActWebApiModelsActivitiesActivityOccurrence],
            error_mapper=tasks_put_tasks_f1_b2_c288_error_mapper,
            request_options=request_options,
        )


class AsyncTasksWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def tasks_delete_associated_tasks_from_contact_b922_c336(
        self, contact_id: str, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksDeleteAssociatedTasksFromContactB922C336ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            task_id: The unique identifier (id) for a given task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/associated-tasks/{taskId}"),
            path_params=[param[str]("contactId", contact_id), param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tasks_delete_associated_tasks_from_contact_b922_c336_error_mapper,
            request_options=request_options,
        )

    async def tasks_delete_clear_task_3_dc85_a04(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksDeleteClearTask3Dc85A04ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/tasks/{taskId}/clear"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tasks_delete_clear_task3_dc85_a04_error_mapper,
            request_options=request_options,
        )

    async def tasks_delete_clear_task_e382_b558(
        self, *, tasks: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksDeleteClearTaskE382B558ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            tasks: List of tasks identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/tasks/clear"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("tasks", tasks)),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tasks_delete_clear_task_e382_b558_error_mapper,
            request_options=request_options,
        )

    async def tasks_delete_recurring_tasks_82_deae6_f(
        self, recurring_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksDeleteRecurringTasks82Deae6FErrorBody]:
        """This will not remove activities that were part of the series and were rescheduled.

        Args:
            recurring_id: The unique identifier (id) for a given recurring tasks.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/recurring-tasks/{recurringId}"),
            path_params=[param[str]("recurringId", recurring_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tasks_delete_recurring_tasks82_deae6_f_error_mapper,
            request_options=request_options,
        )

    async def tasks_delete_task_79_c0_b39_f(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksDeleteTask79C0B39FErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            task_id: A unique identifier (id) for a given task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tasks_delete_task79_c0_b39_f_error_mapper,
            request_options=request_options,
        )

    async def tasks_delete_tasks_1_fef77_b8(
        self, *, tasks: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksDeleteTasks1Fef77B8ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            tasks: List of tasks identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/tasks"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("tasks", tasks)),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tasks_delete_tasks1_fef77_b8_error_mapper,
            request_options=request_options,
        )

    async def tasks_get_associated_tasks_from_company_eb48_d54_f(
        self,
        company_id: str,
        *,
        show_for: ShowForOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetAssociatedTasksFromCompanyEb48D54FErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for a given company that is associated with a task.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/{companyId}/associated-tasks"),
            path_params=[param[str]("companyId", company_id)],
            query_params=[
                param[ShowForOrStr | None]("showFor", show_for),
                param[FormatOrStr | None]("format", format_),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsActivitiesActivityOccurrence]],
            error_mapper=tasks_get_associated_tasks_from_company_eb48_d54_f_error_mapper,
            request_options=request_options,
        )

    async def tasks_get_associated_tasks_from_contact_416_bb7_a5(
        self,
        contact_id: str,
        *,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetAssociatedTasksFromContact416Bb7A5ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact that is associated with a tasks.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{contactId}/associated-tasks"),
            path_params=[param[str]("contactId", contact_id)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsActivitiesActivityOccurrence]],
            error_mapper=tasks_get_associated_tasks_from_contact416_bb7_a5_error_mapper,
            request_options=request_options,
        )

    async def tasks_get_associated_tasks_from_group_dcedde6_d(
        self,
        group_id: str,
        *,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetAssociatedTasksFromGroupDcedde6DErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group that is associated with a tasks.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups/{groupId}/associated-tasks"),
            path_params=[param[str]("groupId", group_id)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsActivitiesActivityOccurrence]],
            error_mapper=tasks_get_associated_tasks_from_group_dcedde6_d_error_mapper,
            request_options=request_options,
        )

    async def tasks_get_associated_tasks_from_opportunity_a2697_d87(
        self,
        opportunity_id: str,
        *,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetAssociatedTasksFromOpportunityA2697D87ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity that is associated with a task.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-tasks"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsActivitiesActivityOccurrence]],
            error_mapper=tasks_get_associated_tasks_from_opportunity_a2697_d87_error_mapper,
            request_options=request_options,
        )

    async def tasks_get_recurring_tasks_662_bb41_b(
        self,
        *,
        format_: FormatOrStr | None = None,
        restriction: RestrictionOrStr | None = None,
        filter_by: FilterByOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsActivitiesActivitySeries], TasksGetRecurringTasks662Bb41BErrorBody]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            restriction: Controls how each recurring series is represented: All (every occurrence), FirstOccurrence (the
                first occurrence of each series - the default), or FirstUnclearedOccurrence (the first uncleared
                occurrence). Defaults to FirstOccurrence.
            filter_by: Controls how a startTime filter is interpreted: InRange (the default - the filter selects
                occurrences in the range, so a series spanning several ranges is returned once per range) or InSeries
                (the filter is applied to the first occurrence of the whole series, so each series is returned only from
                the range containing its first occurrence). InSeries requires a startTime filter and cannot be combined
                with restriction=FirstUnclearedOccurrence.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/recurring-tasks"),
            query_params=[
                param[FormatOrStr | None]("format", format_),
                param[RestrictionOrStr | None]("restriction", restriction),
                param[FilterByOrStr | None]("filterBy", filter_by),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsActivitiesActivitySeries]],
            error_mapper=tasks_get_recurring_tasks662_bb41_b_error_mapper,
            request_options=request_options,
        )

    async def tasks_get_recurring_tasks_6_d8_fb44_e(
        self,
        recurring_id: str,
        *,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsActivitiesActivitySeries, TasksGetRecurringTasks6D8Fb44EErrorBody]:
        """Send a ``GET`` request.

        Args:
            recurring_id: The unique identifier (id) for a given recurring tasks.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/recurring-tasks/{recurringId}"),
            path_params=[param[str]("recurringId", recurring_id)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[ActWebApiModelsActivitiesActivitySeries],
            error_mapper=tasks_get_recurring_tasks6_d8_fb44_e_error_mapper,
            request_options=request_options,
        )

    async def tasks_get_task_alarm_updates_31784_c81(
        self, activity_ids: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsActivitiesAlarmedActivityChanges, TasksGetTaskAlarmUpdates31784C81ErrorBody]:
        """Send a ``GET`` request.

        Args:
            activity_ids: The activity IDs to check.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/tasks/alarms/updates"),
            query_params=[param[list[str]]("activityIds", activity_ids)],
            decoder=async_json_decoder[ActWebApiModelsActivitiesAlarmedActivityChanges],
            error_mapper=tasks_get_task_alarm_updates31784_c81_error_mapper,
            request_options=request_options,
        )

    async def tasks_get_task_alarms_e7125_a25(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsActivitiesAlarmedActivity], TasksGetTaskAlarmsE7125A25ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/tasks/alarms"),
            decoder=async_json_decoder[list[ActWebApiModelsActivitiesAlarmedActivity]],
            error_mapper=tasks_get_task_alarms_e7125_a25_error_mapper,
            request_options=request_options,
        )

    async def tasks_get_task_priorities_7082_f9_ff(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsActivitiesActivityPriority, TasksGetTaskPriorities7082F9FfErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/tasks/priorities"),
            decoder=async_json_decoder[ActWebApiModelsActivitiesActivityPriority],
            error_mapper=tasks_get_task_priorities7082_f9_ff_error_mapper,
            request_options=request_options,
        )

    async def tasks_get_tasks_82532732(
        self, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetTasks82532732ErrorBody]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/tasks"),
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsActivitiesActivityOccurrence]],
            error_mapper=tasks_get_tasks82532732_error_mapper,
            request_options=request_options,
        )

    async def tasks_get_tasks_95690_a14(
        self,
        task_ids: list[str],
        *,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetTasks95690A14ErrorBody]:
        """Send a ``GET`` request.

        Args:
            task_ids: An array of unique identifier (id) for a given tasks.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/tasks-lists"),
            query_params=[param[list[str]]("taskIds", task_ids), param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsActivitiesActivityOccurrence]],
            error_mapper=tasks_get_tasks95690_a14_error_mapper,
            request_options=request_options,
        )

    async def tasks_get_tasks_a7_ae9362(
        self,
        task_id: str,
        *,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksGetTasksA7Ae9362ErrorBody]:
        """Send a ``GET`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[ActWebApiModelsActivitiesActivityOccurrence],
            error_mapper=tasks_get_tasks_a7_ae9362_error_mapper,
            request_options=request_options,
        )

    async def tasks_patch_recurring_tasks_ae95_dd6_c(
        self,
        recurring_id: str,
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
    ) -> ApiResult[ActWebApiModelsActivitiesActivitySeries, TasksPatchRecurringTasksAe95Dd6CErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            recurring_id: The unique identifier (id) for a given recurring tasks.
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
            url_template=self._server.default("/api/recurring-tasks/{recurringId}"),
            path_params=[param[str]("recurringId", recurring_id)],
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
            error_mapper=tasks_patch_recurring_tasks_ae95_dd6_c_error_mapper,
            request_options=request_options,
        )

    async def tasks_patch_tasks_419_eca90(
        self,
        task_id: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        series_id: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        duration: str | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        accessor_id: str | None = None,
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
    ) -> ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksPatchTasks419Eca90ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Turns on/off an alarm for this activity.
            lead_minutes: Indicates the number of minutes the alarm will sounds before an activity is scheduled to
                start.
            alarm_due: Value sent with the request.
            series_id: A unique identifier that represents the activity. The id that is returned is based on if it is a
                recurring or not. Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            duration: The difference between the start time and end time of the
                {act.web.api.models.Activities.ActivityOccurrence}.
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            accessor_id: The unique id of the activity accessor who's view of the this.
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
            url_template=self._server.default("/api/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[bool | None]("isCleared", is_cleared),
                param[bool | None]("isAlarmCleared", is_alarm_cleared),
                param[bool | None]("isAlarmed", is_alarmed),
                param[int | None]("leadMinutes", lead_minutes),
                param[str | None]("alarmDue", alarm_due),
                param[str | None]("seriesID", series_id),
                param[RFC3339DateTime | None]("originalTime", original_time),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("duration", duration),
                param[str | None]("externalId", external_id),
                param[str | None]("calendarUid", calendar_uid),
                param[str | None]("accessorId", accessor_id),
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
            decoder=async_json_decoder[ActWebApiModelsActivitiesActivityOccurrence],
            error_mapper=tasks_patch_tasks419_eca90_error_mapper,
            request_options=request_options,
        )

    async def tasks_post_recurring_task_6_d08_c5_a4(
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
    ) -> ApiResult[ActWebApiModelsActivitiesActivitySeries, TasksPostRecurringTask6D08C5A4ErrorBody]:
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
            url_template=self._server.default("/api/recurring-tasks"),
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
            error_mapper=tasks_post_recurring_task6_d08_c5_a4_error_mapper,
            request_options=request_options,
        )

    async def tasks_post_scheduled_for_activity_8_c8_b84_e3(
        self,
        user_id: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        series_id: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        duration: str | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        accessor_id: str | None = None,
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
    ) -> ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksPostScheduledForActivity8C8B84E3ErrorBody]:
        """Send a ``POST`` request.

        Args:
            user_id: The unique identifier (id) for the user that is organizing the task (ScheduledFor).
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Turns on/off an alarm for this activity.
            lead_minutes: Indicates the number of minutes the alarm will sounds before an activity is scheduled to
                start.
            alarm_due: Value sent with the request.
            series_id: A unique identifier that represents the activity. The id that is returned is based on if it is a
                recurring or not. Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            duration: The difference between the start time and end time of the
                {act.web.api.models.Activities.ActivityOccurrence}.
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            accessor_id: The unique id of the activity accessor who's view of the this.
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
            url_template=self._server.default("/api/organizers/{userId}/tasks"),
            path_params=[param[str]("userId", user_id)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[bool | None]("isCleared", is_cleared),
                param[bool | None]("isAlarmCleared", is_alarm_cleared),
                param[bool | None]("isAlarmed", is_alarmed),
                param[int | None]("leadMinutes", lead_minutes),
                param[str | None]("alarmDue", alarm_due),
                param[str | None]("seriesID", series_id),
                param[RFC3339DateTime | None]("originalTime", original_time),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("duration", duration),
                param[str | None]("externalId", external_id),
                param[str | None]("calendarUid", calendar_uid),
                param[str | None]("accessorId", accessor_id),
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
            decoder=async_json_decoder[ActWebApiModelsActivitiesActivityOccurrence],
            error_mapper=tasks_post_scheduled_for_activity8_c8_b84_e3_error_mapper,
            request_options=request_options,
        )

    async def tasks_post_tasks_87_e31868(
        self,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        series_id: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        duration: str | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        accessor_id: str | None = None,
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
    ) -> ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksPostTasks87E31868ErrorBody]:
        """Send a ``POST`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Turns on/off an alarm for this activity.
            lead_minutes: Indicates the number of minutes the alarm will sounds before an activity is scheduled to
                start.
            alarm_due: Value sent with the request.
            series_id: A unique identifier that represents the activity. The id that is returned is based on if it is a
                recurring or not. Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            duration: The difference between the start time and end time of the
                {act.web.api.models.Activities.ActivityOccurrence}.
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            accessor_id: The unique id of the activity accessor who's view of the this.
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
            url_template=self._server.default("/api/tasks"),
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[bool | None]("isCleared", is_cleared),
                param[bool | None]("isAlarmCleared", is_alarm_cleared),
                param[bool | None]("isAlarmed", is_alarmed),
                param[int | None]("leadMinutes", lead_minutes),
                param[str | None]("alarmDue", alarm_due),
                param[str | None]("seriesID", series_id),
                param[RFC3339DateTime | None]("originalTime", original_time),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("duration", duration),
                param[str | None]("externalId", external_id),
                param[str | None]("calendarUid", calendar_uid),
                param[str | None]("accessorId", accessor_id),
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
            decoder=async_json_decoder[ActWebApiModelsActivitiesActivityOccurrence],
            error_mapper=tasks_post_tasks87_e31868_error_mapper,
            request_options=request_options,
        )

    async def tasks_put_associated_tasks_from_contact_70092312(
        self, contact_id: str, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksPutAssociatedTasksFromContact70092312ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            task_id: The unique identifier (id) for a given task.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/associated-tasks/{taskId}"),
            path_params=[param[str]("contactId", contact_id), param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[ActWebApiModelsActivitiesActivityOccurrence],
            error_mapper=tasks_put_associated_tasks_from_contact70092312_error_mapper,
            request_options=request_options,
        )

    async def tasks_put_clear_all_task_alarms_bfab9_d20(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksPutClearAllTaskAlarmsBfab9D20ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/clear-all-alarms"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tasks_put_clear_all_task_alarms_bfab9_d20_error_mapper,
            request_options=request_options,
        )

    async def tasks_put_clear_task_alarms_multi_6_d1600_dd(
        self, *, ids: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksPutClearTaskAlarmsMulti6D1600DdErrorBody]:
        """Send a ``PUT`` request.

        Args:
            ids: IDs of the alarms to clear. Accepts either the 44-character composite format (activityId + MMddyyyy, as
                returned by the alarms endpoint) or a plain 36-character GUID (activityId only). When a GUID-only ID is
                provided, all occurrences of that activity within the configured search range are cleared.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/clear-alarms"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("ids", ids)),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tasks_put_clear_task_alarms_multi6_d1600_dd_error_mapper,
            request_options=request_options,
        )

    async def tasks_put_clear_task_alarms_a1_bc070_f(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsActivitiesClearActivity, TasksPutClearTaskAlarmsA1Bc070FErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The alarm identifier — either the 44-character composite format (activityId+MMddyyyy) or a plain
                36-character activity GUID.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/{id}/clear-alarms"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[ActWebApiModelsActivitiesClearActivity],
            error_mapper=tasks_put_clear_task_alarms_a1_bc070_f_error_mapper,
            request_options=request_options,
        )

    async def tasks_put_clear_task_0212212_a(
        self,
        *,
        result: ActWebApiModelsTasksClearResultType | ActWebApiModelsTasksClearResultTypeDict | None = None,
        history: ActWebApiModelsTasksClearTaskHistory | ActWebApiModelsTasksClearTaskHistoryDict | None = None,
        tasks: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsActivitiesClearActivity, TasksPutClearTask0212212AErrorBody]:
        """Send a ``PUT`` request.

        Args:
            result: Value sent with the request.
            history: Creates a history when clearing an activity
            tasks: List of tasks identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/clear"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActWebApiModelsTasksClearResultType | ActWebApiModelsTasksClearResultTypeDict | None](
                    "result", result
                ),
                param[ActWebApiModelsTasksClearTaskHistory | ActWebApiModelsTasksClearTaskHistoryDict | None](
                    "history", history
                ),
                param[list[str] | None]("tasks", tasks),
            ),
            decoder=async_json_decoder[ActWebApiModelsActivitiesClearActivity],
            error_mapper=tasks_put_clear_task0212212_a_error_mapper,
            request_options=request_options,
        )

    async def tasks_put_clear_task_4_bc27298(
        self,
        task_id: str,
        *,
        result: ActWebApiModelsTasksClearResultType | ActWebApiModelsTasksClearResultTypeDict | None = None,
        history: ActWebApiModelsTasksClearTaskHistory | ActWebApiModelsTasksClearTaskHistoryDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsActivitiesClearActivity, TasksPutClearTask4Bc27298ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
            result: Value sent with the request.
            history: Creates a history when clearing an activity
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/{taskId}/clear"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActWebApiModelsTasksClearResultType | ActWebApiModelsTasksClearResultTypeDict | None](
                    "result", result
                ),
                param[ActWebApiModelsTasksClearTaskHistory | ActWebApiModelsTasksClearTaskHistoryDict | None](
                    "history", history
                ),
            ),
            decoder=async_json_decoder[ActWebApiModelsActivitiesClearActivity],
            error_mapper=tasks_put_clear_task4_bc27298_error_mapper,
            request_options=request_options,
        )

    async def tasks_put_duplicate_tasks_207483_be(
        self, *, tasks: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsActivitiesActivityOccurrence], TasksPutDuplicateTasks207483BeErrorBody]:
        """Send a ``PUT`` request.

        Args:
            tasks: List of tasks identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/duplicate"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("tasks", tasks)),
            decoder=async_json_decoder[list[ActWebApiModelsActivitiesActivityOccurrence]],
            error_mapper=tasks_put_duplicate_tasks207483_be_error_mapper,
            request_options=request_options,
        )

    async def tasks_put_duplicate_tasks_315_f2_fb1(
        self, task_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsActivitiesActivityOccurrence], TasksPutDuplicateTasks315F2Fb1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            task_id: The unique identifier (id) for a given tasks.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/{taskId}/duplicate"),
            path_params=[param[str]("taskId", task_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsActivitiesActivityOccurrence]],
            error_mapper=tasks_put_duplicate_tasks315_f2_fb1_error_mapper,
            request_options=request_options,
        )

    async def tasks_put_mark_all_task_snooze_alarms_read_25_db106_b(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksPutMarkAllTaskSnoozeAlarmsRead25Db106BErrorBody]:
        """Send a ``PUT`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/alarms/mark-all-snooze-read"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tasks_put_mark_all_task_snooze_alarms_read25_db106_b_error_mapper,
            request_options=request_options,
        )

    async def tasks_put_mark_task_snooze_alarms_read_3_a2_bcc86(
        self, *, activity_ids: list[str] | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksPutMarkTaskSnoozeAlarmsRead3A2Bcc86ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            activity_ids: The ActivityID values of the activities to act on. Corresponds to the ActivityID field
                returned by the alarm endpoints.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/alarms/mark-snooze-read"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("activityIds", activity_ids)),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tasks_put_mark_task_snooze_alarms_read3_a2_bcc86_error_mapper,
            request_options=request_options,
        )

    async def tasks_put_recurring_task_0777_aa11(
        self,
        recurring_id: str,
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
    ) -> ApiResult[ActWebApiModelsActivitiesActivitySeries, TasksPutRecurringTask0777Aa11ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            recurring_id: The unique identifier (id) for a given recurring tasks.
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
            url_template=self._server.default("/api/recurring-tasks/{recurringId}"),
            path_params=[param[str]("recurringId", recurring_id)],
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
            error_mapper=tasks_put_recurring_task0777_aa11_error_mapper,
            request_options=request_options,
        )

    async def tasks_put_scheduled_for_activity_625_fbbdc(
        self, task_id: str, user_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], TasksPutScheduledForActivity625FbbdcErrorBody]:
        """Send a ``PUT`` request.

        Args:
            task_id: The unique identifier (id) for a given task.
            user_id: The unique identifier (id) for the user that is organizing the task (ScheduledFor).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/organizers/{userId}/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id), param[str]("userId", user_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tasks_put_scheduled_for_activity625_fbbdc_error_mapper,
            request_options=request_options,
        )

    async def tasks_put_snooze_task_alarms_0_badf053(
        self,
        *,
        activity_ids: list[str] | None = None,
        snooze_minutes: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], TasksPutSnoozeTaskAlarms0Badf053ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            activity_ids: The ActivityID values of the activities whose alarms should be snoozed. Corresponds to the
                ActivityID field returned by the alarm endpoints.
            snooze_minutes: The number of minutes to snooze the alarms for.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/tasks/alarms/snooze"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[list[str] | None]("activityIds", activity_ids), param[int | None]("snoozeMinutes", snooze_minutes)
            ),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=tasks_put_snooze_task_alarms0_badf053_error_mapper,
            request_options=request_options,
        )

    async def tasks_put_tasks_f1_b2_c288(
        self,
        task_id: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        is_cleared: bool | None = None,
        is_alarm_cleared: bool | None = None,
        is_alarmed: bool | None = None,
        lead_minutes: int | None = None,
        alarm_due: str | None = None,
        series_id: str | None = None,
        original_time: RFC3339DateTime | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        duration: str | None = None,
        external_id: str | None = None,
        calendar_uid: str | None = None,
        accessor_id: str | None = None,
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
    ) -> ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksPutTasksF1B2C288ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            task_id: The unique identifier (id) for a given task.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: A unique identifier that represents the activity.
            is_cleared: Indicates that the activity has been cleared.
            is_alarm_cleared: Value sent with the request.
            is_alarmed: Turns on/off an alarm for this activity.
            lead_minutes: Indicates the number of minutes the alarm will sounds before an activity is scheduled to
                start.
            alarm_due: Value sent with the request.
            series_id: A unique identifier that represents the activity. The id that is returned is based on if it is a
                recurring or not. Recurrent activity: RecurSourceActivityId or Single Occurence activity: ActivityID
            original_time: Gets the date and time for which this activity was originally scheduled.
            start_time: The time the activity is to begin
            end_time: The time the activity is to end
            duration: The difference between the start time and end time of the
                {act.web.api.models.Activities.ActivityOccurrence}.
            external_id: Provides a unique identifier to an external system.
            calendar_uid: Provides a unique calendar uid, common for all invited users.
            accessor_id: The unique id of the activity accessor who's view of the this.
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
            url_template=self._server.default("/api/tasks/{taskId}"),
            path_params=[param[str]("taskId", task_id)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[bool | None]("isCleared", is_cleared),
                param[bool | None]("isAlarmCleared", is_alarm_cleared),
                param[bool | None]("isAlarmed", is_alarmed),
                param[int | None]("leadMinutes", lead_minutes),
                param[str | None]("alarmDue", alarm_due),
                param[str | None]("seriesID", series_id),
                param[RFC3339DateTime | None]("originalTime", original_time),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("duration", duration),
                param[str | None]("externalId", external_id),
                param[str | None]("calendarUid", calendar_uid),
                param[str | None]("accessorId", accessor_id),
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
            decoder=async_json_decoder[ActWebApiModelsActivitiesActivityOccurrence],
            error_mapper=tasks_put_tasks_f1_b2_c288_error_mapper,
            request_options=request_options,
        )
