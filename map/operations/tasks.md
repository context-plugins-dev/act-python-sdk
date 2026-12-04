<!-- Generated file — do not edit; regenerated with the SDK. -->

# Tasks — operations

Accessor: `client.tasks` · Source: `act/apis/tasks.py` · 37 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.tasks.tasks_delete_associated_tasks_from_contact_b922_c336

- **Route**: `DELETE /api/contacts/{contactId}/associated-tasks/{taskId}`
- **Signature**: `def tasks_delete_associated_tasks_from_contact_b922_c336(contact_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`, `task_id`
- **Params**: `contact_id` — path `contactId` · `task_id` — path `taskId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TasksDeleteAssociatedTasksFromContactB922C336ErrorBody]`
- **Error**: `TasksDeleteAssociatedTasksFromContactB922C336ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TasksDeleteAssociatedTasksFromContactB922C336ErrorBody` | `act/errors/tasks_delete_associated_tasks_from_contact_b922_c336_error.py` |

### client.tasks.tasks_delete_clear_task_3_dc85_a04

- **Route**: `DELETE /api/tasks/{taskId}/clear`
- **Signature**: `def tasks_delete_clear_task_3_dc85_a04(task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TasksDeleteClearTask3Dc85A04ErrorBody]`
- **Error**: `TasksDeleteClearTask3Dc85A04ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TasksDeleteClearTask3Dc85A04ErrorBody` | `act/errors/tasks_delete_clear_task3_dc85_a04_error.py` |

### client.tasks.tasks_delete_clear_task_e382_b558

- **Route**: `DELETE /api/tasks/clear`
- **Signature**: `def tasks_delete_clear_task_e382_b558(*, tasks: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `tasks` — form field
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TasksDeleteClearTaskE382B558ErrorBody]`
- **Error**: `TasksDeleteClearTaskE382B558ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TasksDeleteClearTaskE382B558ErrorBody` | `act/errors/tasks_delete_clear_task_e382_b558_error.py` |

### client.tasks.tasks_delete_recurring_tasks_82_deae6_f

- **Route**: `DELETE /api/recurring-tasks/{recurringId}`
- **Signature**: `def tasks_delete_recurring_tasks_82_deae6_f(recurring_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `recurring_id`
- **Params**: `recurring_id` — path `recurringId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TasksDeleteRecurringTasks82Deae6FErrorBody]`
- **Error**: `TasksDeleteRecurringTasks82Deae6FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TasksDeleteRecurringTasks82Deae6FErrorBody` | `act/errors/tasks_delete_recurring_tasks82_deae6_f_error.py` |

### client.tasks.tasks_delete_task_79_c0_b39_f

- **Route**: `DELETE /api/tasks/{taskId}`
- **Signature**: `def tasks_delete_task_79_c0_b39_f(task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TasksDeleteTask79C0B39FErrorBody]`
- **Error**: `TasksDeleteTask79C0B39FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TasksDeleteTask79C0B39FErrorBody` | `act/errors/tasks_delete_task79_c0_b39_f_error.py` |

### client.tasks.tasks_delete_tasks_1_fef77_b8

- **Route**: `DELETE /api/tasks`
- **Signature**: `def tasks_delete_tasks_1_fef77_b8(*, tasks: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `tasks` — form field
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TasksDeleteTasks1Fef77B8ErrorBody]`
- **Error**: `TasksDeleteTasks1Fef77B8ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TasksDeleteTasks1Fef77B8ErrorBody` | `act/errors/tasks_delete_tasks1_fef77_b8_error.py` |

### client.tasks.tasks_get_associated_tasks_from_company_eb48_d54_f

- **Route**: `GET /api/companies/{companyId}/associated-tasks`
- **Signature**: `def tasks_get_associated_tasks_from_company_eb48_d54_f(company_id: str, *, show_for: ShowForOrStr | None = None, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`
- **Params**: `company_id` — path `companyId` · `show_for` — query `showFor` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsActivitiesActivityOccurrence]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetAssociatedTasksFromCompanyEb48D54FErrorBody]`
- **Error**: `TasksGetAssociatedTasksFromCompanyEb48D54FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ShowForOrStr` | `act/models/enums/show_for.py` |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsActivitiesActivityOccurrence` | `act/models/act_web_api_models_activities_activity_occurrence.py` |
| `TasksGetAssociatedTasksFromCompanyEb48D54FErrorBody` | `act/errors/tasks_get_associated_tasks_from_company_eb48_d54_f_error.py` |

### client.tasks.tasks_get_associated_tasks_from_contact_416_bb7_a5

- **Route**: `GET /api/contacts/{contactId}/associated-tasks`
- **Signature**: `def tasks_get_associated_tasks_from_contact_416_bb7_a5(contact_id: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsActivitiesActivityOccurrence]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetAssociatedTasksFromContact416Bb7A5ErrorBody]`
- **Error**: `TasksGetAssociatedTasksFromContact416Bb7A5ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsActivitiesActivityOccurrence` | `act/models/act_web_api_models_activities_activity_occurrence.py` |
| `TasksGetAssociatedTasksFromContact416Bb7A5ErrorBody` | `act/errors/tasks_get_associated_tasks_from_contact416_bb7_a5_error.py` |

### client.tasks.tasks_get_associated_tasks_from_group_dcedde6_d

- **Route**: `GET /api/groups/{groupId}/associated-tasks`
- **Signature**: `def tasks_get_associated_tasks_from_group_dcedde6_d(group_id: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupId` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsActivitiesActivityOccurrence]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetAssociatedTasksFromGroupDcedde6DErrorBody]`
- **Error**: `TasksGetAssociatedTasksFromGroupDcedde6DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsActivitiesActivityOccurrence` | `act/models/act_web_api_models_activities_activity_occurrence.py` |
| `TasksGetAssociatedTasksFromGroupDcedde6DErrorBody` | `act/errors/tasks_get_associated_tasks_from_group_dcedde6_d_error.py` |

### client.tasks.tasks_get_associated_tasks_from_opportunity_a2697_d87

- **Route**: `GET /api/opportunities/{opportunityId}/associated-tasks`
- **Signature**: `def tasks_get_associated_tasks_from_opportunity_a2697_d87(opportunity_id: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsActivitiesActivityOccurrence]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetAssociatedTasksFromOpportunityA2697D87ErrorBody]`
- **Error**: `TasksGetAssociatedTasksFromOpportunityA2697D87ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsActivitiesActivityOccurrence` | `act/models/act_web_api_models_activities_activity_occurrence.py` |
| `TasksGetAssociatedTasksFromOpportunityA2697D87ErrorBody` | `act/errors/tasks_get_associated_tasks_from_opportunity_a2697_d87_error.py` |

### client.tasks.tasks_get_recurring_tasks_662_bb41_b

- **Route**: `GET /api/recurring-tasks`
- **Signature**: `def tasks_get_recurring_tasks_662_bb41_b(*, format_: FormatOrStr | None = None, restriction: RestrictionOrStr | None = None, filter_by: FilterByOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — query `format` · `restriction` — query · `filter_by` — query `filterBy`
- **Returns (parsed)**: `list[ActWebApiModelsActivitiesActivitySeries]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsActivitiesActivitySeries], TasksGetRecurringTasks662Bb41BErrorBody]`
- **Error**: `TasksGetRecurringTasks662Bb41BErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `RestrictionOrStr` | `act/models/enums/restriction.py` |
| `FilterByOrStr` | `act/models/enums/filter_by.py` |
| `ActWebApiModelsActivitiesActivitySeries` | `act/models/act_web_api_models_activities_activity_series.py` |
| `TasksGetRecurringTasks662Bb41BErrorBody` | `act/errors/tasks_get_recurring_tasks662_bb41_b_error.py` |

### client.tasks.tasks_get_recurring_tasks_6_d8_fb44_e

- **Route**: `GET /api/recurring-tasks/{recurringId}`
- **Signature**: `def tasks_get_recurring_tasks_6_d8_fb44_e(recurring_id: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `recurring_id`
- **Params**: `recurring_id` — path `recurringId` · `format_` — query `format`
- **Returns (parsed)**: `ActWebApiModelsActivitiesActivitySeries`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesActivitySeries, TasksGetRecurringTasks6D8Fb44EErrorBody]`
- **Error**: `TasksGetRecurringTasks6D8Fb44EErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsActivitiesActivitySeries` | `act/models/act_web_api_models_activities_activity_series.py` |
| `TasksGetRecurringTasks6D8Fb44EErrorBody` | `act/errors/tasks_get_recurring_tasks6_d8_fb44_e_error.py` |

### client.tasks.tasks_get_task_alarm_updates_31784_c81

- **Route**: `GET /api/tasks/alarms/updates`
- **Signature**: `def tasks_get_task_alarm_updates_31784_c81(activity_ids: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `activity_ids`
- **Params**: `activity_ids` — query `activityIds`
- **Returns (parsed)**: `ActWebApiModelsActivitiesAlarmedActivityChanges`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesAlarmedActivityChanges, TasksGetTaskAlarmUpdates31784C81ErrorBody]`
- **Error**: `TasksGetTaskAlarmUpdates31784C81ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsActivitiesAlarmedActivityChanges` | `act/models/act_web_api_models_activities_alarmed_activity_changes.py` |
| `TasksGetTaskAlarmUpdates31784C81ErrorBody` | `act/errors/tasks_get_task_alarm_updates31784_c81_error.py` |

### client.tasks.tasks_get_task_alarms_e7125_a25

- **Route**: `GET /api/tasks/alarms`
- **Signature**: `def tasks_get_task_alarms_e7125_a25(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsActivitiesAlarmedActivity]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsActivitiesAlarmedActivity], TasksGetTaskAlarmsE7125A25ErrorBody]`
- **Error**: `TasksGetTaskAlarmsE7125A25ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsActivitiesAlarmedActivity` | `act/models/act_web_api_models_activities_alarmed_activity.py` |
| `TasksGetTaskAlarmsE7125A25ErrorBody` | `act/errors/tasks_get_task_alarms_e7125_a25_error.py` |

### client.tasks.tasks_get_task_priorities_7082_f9_ff

- **Route**: `GET /api/tasks/priorities`
- **Signature**: `def tasks_get_task_priorities_7082_f9_ff(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsActivitiesActivityPriority`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesActivityPriority, TasksGetTaskPriorities7082F9FfErrorBody]`
- **Error**: `TasksGetTaskPriorities7082F9FfErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsActivitiesActivityPriority` | `act/models/act_web_api_models_activities_activity_priority.py` |
| `TasksGetTaskPriorities7082F9FfErrorBody` | `act/errors/tasks_get_task_priorities7082_f9_ff_error.py` |

### client.tasks.tasks_get_tasks_82532732

- **Route**: `GET /api/tasks`
- **Signature**: `def tasks_get_tasks_82532732(*, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsActivitiesActivityOccurrence]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetTasks82532732ErrorBody]`
- **Error**: `TasksGetTasks82532732ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsActivitiesActivityOccurrence` | `act/models/act_web_api_models_activities_activity_occurrence.py` |
| `TasksGetTasks82532732ErrorBody` | `act/errors/tasks_get_tasks82532732_error.py` |

### client.tasks.tasks_get_tasks_95690_a14

- **Route**: `GET /api/tasks-lists`
- **Signature**: `def tasks_get_tasks_95690_a14(task_ids: list[str], *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_ids`
- **Params**: `task_ids` — query `taskIds` · `format_` — query `format`
- **Returns (parsed)**: `list[ActWebApiModelsActivitiesActivityOccurrence]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsActivitiesActivityOccurrence], TasksGetTasks95690A14ErrorBody]`
- **Error**: `TasksGetTasks95690A14ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsActivitiesActivityOccurrence` | `act/models/act_web_api_models_activities_activity_occurrence.py` |
| `TasksGetTasks95690A14ErrorBody` | `act/errors/tasks_get_tasks95690_a14_error.py` |

### client.tasks.tasks_get_tasks_a7_ae9362

- **Route**: `GET /api/tasks/{taskId}`
- **Signature**: `def tasks_get_tasks_a7_ae9362(task_id: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId` · `format_` — query `format`
- **Returns (parsed)**: `ActWebApiModelsActivitiesActivityOccurrence`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksGetTasksA7Ae9362ErrorBody]`
- **Error**: `TasksGetTasksA7Ae9362ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsActivitiesActivityOccurrence` | `act/models/act_web_api_models_activities_activity_occurrence.py` |
| `TasksGetTasksA7Ae9362ErrorBody` | `act/errors/tasks_get_tasks_a7_ae9362_error.py` |

### client.tasks.tasks_patch_recurring_tasks_ae95_dd6_c

- **Route**: `PATCH /api/recurring-tasks/{recurringId}`
- **Signature**: `def tasks_patch_recurring_tasks_ae95_dd6_c(recurring_id: str, *, format_: FormatOrStr | None = None, id_: str | None = None, is_cleared: bool | None = None, is_alarm_cleared: bool | None = None, is_alarmed: bool | None = None, lead_minutes: int | None = None, alarm_due: str | None = None, original_time: RFC3339DateTime | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, external_id: str | None = None, calendar_uid: str | None = None, duration: str | None = None, duration_display: str | None = None, location: str | None = None, is_timeless: bool | None = None, is_all_day: bool | None = None, is_private: bool | None = None, is_recurring: bool | None = None, activity_priority_id: int | None = None, activity_priority_name: str | None = None, activity_type_id: int | None = None, activity_type_name: str | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantEvjgva | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict | None = None, banner_color: str | None = None, details: str | None = None, subject: str | None = None, recur_spec: ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, scheduled_by_id: str | None = None, scheduled_by: str | None = None, scheduled_for_id: str | None = None, scheduled_for: str | None = None, scheduled_with_company: str | None = None, scheduled_with_email: str | None = None, scheduled_with_phone: str | None = None, scheduled_with_phone_ext: str | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `recurring_id`
- **Params**: `recurring_id` — path `recurringId` · `format_` — query `format` · `id_` — form field `id` · `is_cleared` — form field `isCleared` · `is_alarm_cleared` — form field `isAlarmCleared` · `is_alarmed` — form field `isAlarmed` · `lead_minutes` — form field `leadMinutes` · `alarm_due` — form field `alarmDue` · `original_time` — form field `originalTime` · `start_time` — form field `startTime` · `end_time` — form field `endTime` · `external_id` — form field `externalId` · `calendar_uid` — form field `calendarUid` · `duration` — form field · `duration_display` — form field `durationDisplay` · `location` — form field · `is_timeless` — form field `isTimeless` · `is_all_day` — form field `isAllDay` · `is_private` — form field `isPrivate` · `is_recurring` — form field `isRecurring` · `activity_priority_id` — form field `activityPriorityId` · `activity_priority_name` — form field `activityPriorityName` · `activity_type_id` — form field `activityTypeId` · `activity_type_name` — form field `activityTypeName` · `attachment` — form field · `banner_color` — form field `bannerColor` · `details` — form field · `subject` — form field · `recur_spec` — form field `recurSpec` · `created` — form field · `edited` — form field · `scheduled_by_id` — form field `scheduledById` · `scheduled_by` — form field `scheduledBy` · `scheduled_for_id` — form field `scheduledForId` · `scheduled_for` — form field `scheduledFor` · `scheduled_with_company` — form field `scheduledWithCompany` · `scheduled_with_email` — form field `scheduledWithEmail` · `scheduled_with_phone` — form field `scheduledWithPhone` · `scheduled_with_phone_ext` — form field `scheduledWithPhoneExt` · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field
- **Returns (parsed)**: `ActWebApiModelsActivitiesActivitySeries`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesActivitySeries, TasksPatchRecurringTasksAe95Dd6CErrorBody]`
- **Error**: `TasksPatchRecurringTasksAe95Dd6CErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgva` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsActivitiesRecurSpecVariantVdwzqe` | `act/models/act_web_api_models_activities_recur_spec_variant_vdwzqe.py` |
| `ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict` | `act/models/act_web_api_models_activities_recur_spec_variant_vdwzqe.py` |
| `ActWebApiModelsCompaniesEmbeddedCompany` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsCompaniesEmbeddedCompanyDict` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsActivitiesEmbededActivityContact` | `act/models/act_web_api_models_activities_embeded_activity_contact.py` |
| `ActWebApiModelsActivitiesEmbededActivityContactDict` | `act/models/act_web_api_models_activities_embeded_activity_contact.py` |
| `ActWebApiModelsGroupsEmbeddedGroup` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsGroupsEmbeddedGroupDict` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunity` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunityDict` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsActivitiesActivitySeries` | `act/models/act_web_api_models_activities_activity_series.py` |
| `TasksPatchRecurringTasksAe95Dd6CErrorBody` | `act/errors/tasks_patch_recurring_tasks_ae95_dd6_c_error.py` |

### client.tasks.tasks_patch_tasks_419_eca90

- **Route**: `PATCH /api/tasks/{taskId}`
- **Signature**: `def tasks_patch_tasks_419_eca90(task_id: str, *, format_: FormatOrStr | None = None, id_: str | None = None, is_cleared: bool | None = None, is_alarm_cleared: bool | None = None, is_alarmed: bool | None = None, lead_minutes: int | None = None, alarm_due: str | None = None, series_id: str | None = None, original_time: RFC3339DateTime | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, duration: str | None = None, external_id: str | None = None, calendar_uid: str | None = None, accessor_id: str | None = None, location: str | None = None, is_timeless: bool | None = None, is_all_day: bool | None = None, is_private: bool | None = None, is_recurring: bool | None = None, activity_priority_id: int | None = None, activity_priority_name: str | None = None, activity_type_id: int | None = None, activity_type_name: str | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantEvjgva | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict | None = None, banner_color: str | None = None, details: str | None = None, subject: str | None = None, recur_spec: ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, scheduled_by_id: str | None = None, scheduled_by: str | None = None, scheduled_for_id: str | None = None, scheduled_for: str | None = None, scheduled_with_company: str | None = None, scheduled_with_email: str | None = None, scheduled_with_phone: str | None = None, scheduled_with_phone_ext: str | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId` · `format_` — query `format` · `id_` — form field `id` · `is_cleared` — form field `isCleared` · `is_alarm_cleared` — form field `isAlarmCleared` · `is_alarmed` — form field `isAlarmed` · `lead_minutes` — form field `leadMinutes` · `alarm_due` — form field `alarmDue` · `series_id` — form field `seriesID` · `original_time` — form field `originalTime` · `start_time` — form field `startTime` · `end_time` — form field `endTime` · `duration` — form field · `external_id` — form field `externalId` · `calendar_uid` — form field `calendarUid` · `accessor_id` — form field `accessorId` · `location` — form field · `is_timeless` — form field `isTimeless` · `is_all_day` — form field `isAllDay` · `is_private` — form field `isPrivate` · `is_recurring` — form field `isRecurring` · `activity_priority_id` — form field `activityPriorityId` · `activity_priority_name` — form field `activityPriorityName` · `activity_type_id` — form field `activityTypeId` · `activity_type_name` — form field `activityTypeName` · `attachment` — form field · `banner_color` — form field `bannerColor` · `details` — form field · `subject` — form field · `recur_spec` — form field `recurSpec` · `created` — form field · `edited` — form field · `scheduled_by_id` — form field `scheduledById` · `scheduled_by` — form field `scheduledBy` · `scheduled_for_id` — form field `scheduledForId` · `scheduled_for` — form field `scheduledFor` · `scheduled_with_company` — form field `scheduledWithCompany` · `scheduled_with_email` — form field `scheduledWithEmail` · `scheduled_with_phone` — form field `scheduledWithPhone` · `scheduled_with_phone_ext` — form field `scheduledWithPhoneExt` · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field
- **Returns (parsed)**: `ActWebApiModelsActivitiesActivityOccurrence`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksPatchTasks419Eca90ErrorBody]`
- **Error**: `TasksPatchTasks419Eca90ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgva` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsActivitiesRecurSpecVariantVdwzqe` | `act/models/act_web_api_models_activities_recur_spec_variant_vdwzqe.py` |
| `ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict` | `act/models/act_web_api_models_activities_recur_spec_variant_vdwzqe.py` |
| `ActWebApiModelsCompaniesEmbeddedCompany` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsCompaniesEmbeddedCompanyDict` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsActivitiesEmbededActivityContact` | `act/models/act_web_api_models_activities_embeded_activity_contact.py` |
| `ActWebApiModelsActivitiesEmbededActivityContactDict` | `act/models/act_web_api_models_activities_embeded_activity_contact.py` |
| `ActWebApiModelsGroupsEmbeddedGroup` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsGroupsEmbeddedGroupDict` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunity` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunityDict` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsActivitiesActivityOccurrence` | `act/models/act_web_api_models_activities_activity_occurrence.py` |
| `TasksPatchTasks419Eca90ErrorBody` | `act/errors/tasks_patch_tasks419_eca90_error.py` |

### client.tasks.tasks_post_recurring_task_6_d08_c5_a4

- **Route**: `POST /api/recurring-tasks`
- **Signature**: `def tasks_post_recurring_task_6_d08_c5_a4(*, format_: FormatOrStr | None = None, id_: str | None = None, is_cleared: bool | None = None, is_alarm_cleared: bool | None = None, is_alarmed: bool | None = None, lead_minutes: int | None = None, alarm_due: str | None = None, original_time: RFC3339DateTime | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, external_id: str | None = None, calendar_uid: str | None = None, duration: str | None = None, duration_display: str | None = None, location: str | None = None, is_timeless: bool | None = None, is_all_day: bool | None = None, is_private: bool | None = None, is_recurring: bool | None = None, activity_priority_id: int | None = None, activity_priority_name: str | None = None, activity_type_id: int | None = None, activity_type_name: str | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantEvjgva | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict | None = None, banner_color: str | None = None, details: str | None = None, subject: str | None = None, recur_spec: ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, scheduled_by_id: str | None = None, scheduled_by: str | None = None, scheduled_for_id: str | None = None, scheduled_for: str | None = None, scheduled_with_company: str | None = None, scheduled_with_email: str | None = None, scheduled_with_phone: str | None = None, scheduled_with_phone_ext: str | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — query `format` · `id_` — form field `id` · `is_cleared` — form field `isCleared` · `is_alarm_cleared` — form field `isAlarmCleared` · `is_alarmed` — form field `isAlarmed` · `lead_minutes` — form field `leadMinutes` · `alarm_due` — form field `alarmDue` · `original_time` — form field `originalTime` · `start_time` — form field `startTime` · `end_time` — form field `endTime` · `external_id` — form field `externalId` · `calendar_uid` — form field `calendarUid` · `duration` — form field · `duration_display` — form field `durationDisplay` · `location` — form field · `is_timeless` — form field `isTimeless` · `is_all_day` — form field `isAllDay` · `is_private` — form field `isPrivate` · `is_recurring` — form field `isRecurring` · `activity_priority_id` — form field `activityPriorityId` · `activity_priority_name` — form field `activityPriorityName` · `activity_type_id` — form field `activityTypeId` · `activity_type_name` — form field `activityTypeName` · `attachment` — form field · `banner_color` — form field `bannerColor` · `details` — form field · `subject` — form field · `recur_spec` — form field `recurSpec` · `created` — form field · `edited` — form field · `scheduled_by_id` — form field `scheduledById` · `scheduled_by` — form field `scheduledBy` · `scheduled_for_id` — form field `scheduledForId` · `scheduled_for` — form field `scheduledFor` · `scheduled_with_company` — form field `scheduledWithCompany` · `scheduled_with_email` — form field `scheduledWithEmail` · `scheduled_with_phone` — form field `scheduledWithPhone` · `scheduled_with_phone_ext` — form field `scheduledWithPhoneExt` · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field
- **Returns (parsed)**: `ActWebApiModelsActivitiesActivitySeries`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesActivitySeries, TasksPostRecurringTask6D08C5A4ErrorBody]`
- **Error**: `TasksPostRecurringTask6D08C5A4ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgva` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsActivitiesRecurSpecVariantVdwzqe` | `act/models/act_web_api_models_activities_recur_spec_variant_vdwzqe.py` |
| `ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict` | `act/models/act_web_api_models_activities_recur_spec_variant_vdwzqe.py` |
| `ActWebApiModelsCompaniesEmbeddedCompany` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsCompaniesEmbeddedCompanyDict` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsActivitiesEmbededActivityContact` | `act/models/act_web_api_models_activities_embeded_activity_contact.py` |
| `ActWebApiModelsActivitiesEmbededActivityContactDict` | `act/models/act_web_api_models_activities_embeded_activity_contact.py` |
| `ActWebApiModelsGroupsEmbeddedGroup` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsGroupsEmbeddedGroupDict` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunity` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunityDict` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsActivitiesActivitySeries` | `act/models/act_web_api_models_activities_activity_series.py` |
| `TasksPostRecurringTask6D08C5A4ErrorBody` | `act/errors/tasks_post_recurring_task6_d08_c5_a4_error.py` |

### client.tasks.tasks_post_scheduled_for_activity_8_c8_b84_e3

- **Route**: `POST /api/organizers/{userId}/tasks`
- **Signature**: `def tasks_post_scheduled_for_activity_8_c8_b84_e3(user_id: str, *, format_: FormatOrStr | None = None, id_: str | None = None, is_cleared: bool | None = None, is_alarm_cleared: bool | None = None, is_alarmed: bool | None = None, lead_minutes: int | None = None, alarm_due: str | None = None, series_id: str | None = None, original_time: RFC3339DateTime | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, duration: str | None = None, external_id: str | None = None, calendar_uid: str | None = None, accessor_id: str | None = None, location: str | None = None, is_timeless: bool | None = None, is_all_day: bool | None = None, is_private: bool | None = None, is_recurring: bool | None = None, activity_priority_id: int | None = None, activity_priority_name: str | None = None, activity_type_id: int | None = None, activity_type_name: str | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantEvjgva | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict | None = None, banner_color: str | None = None, details: str | None = None, subject: str | None = None, recur_spec: ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, scheduled_by_id: str | None = None, scheduled_by: str | None = None, scheduled_for_id: str | None = None, scheduled_for: str | None = None, scheduled_with_company: str | None = None, scheduled_with_email: str | None = None, scheduled_with_phone: str | None = None, scheduled_with_phone_ext: str | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `user_id`
- **Params**: `user_id` — path `userId` · `format_` — query `format` · `id_` — form field `id` · `is_cleared` — form field `isCleared` · `is_alarm_cleared` — form field `isAlarmCleared` · `is_alarmed` — form field `isAlarmed` · `lead_minutes` — form field `leadMinutes` · `alarm_due` — form field `alarmDue` · `series_id` — form field `seriesID` · `original_time` — form field `originalTime` · `start_time` — form field `startTime` · `end_time` — form field `endTime` · `duration` — form field · `external_id` — form field `externalId` · `calendar_uid` — form field `calendarUid` · `accessor_id` — form field `accessorId` · `location` — form field · `is_timeless` — form field `isTimeless` · `is_all_day` — form field `isAllDay` · `is_private` — form field `isPrivate` · `is_recurring` — form field `isRecurring` · `activity_priority_id` — form field `activityPriorityId` · `activity_priority_name` — form field `activityPriorityName` · `activity_type_id` — form field `activityTypeId` · `activity_type_name` — form field `activityTypeName` · `attachment` — form field · `banner_color` — form field `bannerColor` · `details` — form field · `subject` — form field · `recur_spec` — form field `recurSpec` · `created` — form field · `edited` — form field · `scheduled_by_id` — form field `scheduledById` · `scheduled_by` — form field `scheduledBy` · `scheduled_for_id` — form field `scheduledForId` · `scheduled_for` — form field `scheduledFor` · `scheduled_with_company` — form field `scheduledWithCompany` · `scheduled_with_email` — form field `scheduledWithEmail` · `scheduled_with_phone` — form field `scheduledWithPhone` · `scheduled_with_phone_ext` — form field `scheduledWithPhoneExt` · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field
- **Returns (parsed)**: `ActWebApiModelsActivitiesActivityOccurrence`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksPostScheduledForActivity8C8B84E3ErrorBody]`
- **Error**: `TasksPostScheduledForActivity8C8B84E3ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgva` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsActivitiesRecurSpecVariantVdwzqe` | `act/models/act_web_api_models_activities_recur_spec_variant_vdwzqe.py` |
| `ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict` | `act/models/act_web_api_models_activities_recur_spec_variant_vdwzqe.py` |
| `ActWebApiModelsCompaniesEmbeddedCompany` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsCompaniesEmbeddedCompanyDict` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsActivitiesEmbededActivityContact` | `act/models/act_web_api_models_activities_embeded_activity_contact.py` |
| `ActWebApiModelsActivitiesEmbededActivityContactDict` | `act/models/act_web_api_models_activities_embeded_activity_contact.py` |
| `ActWebApiModelsGroupsEmbeddedGroup` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsGroupsEmbeddedGroupDict` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunity` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunityDict` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsActivitiesActivityOccurrence` | `act/models/act_web_api_models_activities_activity_occurrence.py` |
| `TasksPostScheduledForActivity8C8B84E3ErrorBody` | `act/errors/tasks_post_scheduled_for_activity8_c8_b84_e3_error.py` |

### client.tasks.tasks_post_tasks_87_e31868

- **Route**: `POST /api/tasks`
- **Signature**: `def tasks_post_tasks_87_e31868(*, format_: FormatOrStr | None = None, id_: str | None = None, is_cleared: bool | None = None, is_alarm_cleared: bool | None = None, is_alarmed: bool | None = None, lead_minutes: int | None = None, alarm_due: str | None = None, series_id: str | None = None, original_time: RFC3339DateTime | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, duration: str | None = None, external_id: str | None = None, calendar_uid: str | None = None, accessor_id: str | None = None, location: str | None = None, is_timeless: bool | None = None, is_all_day: bool | None = None, is_private: bool | None = None, is_recurring: bool | None = None, activity_priority_id: int | None = None, activity_priority_name: str | None = None, activity_type_id: int | None = None, activity_type_name: str | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantEvjgva | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict | None = None, banner_color: str | None = None, details: str | None = None, subject: str | None = None, recur_spec: ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, scheduled_by_id: str | None = None, scheduled_by: str | None = None, scheduled_for_id: str | None = None, scheduled_for: str | None = None, scheduled_with_company: str | None = None, scheduled_with_email: str | None = None, scheduled_with_phone: str | None = None, scheduled_with_phone_ext: str | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — query `format` · `id_` — form field `id` · `is_cleared` — form field `isCleared` · `is_alarm_cleared` — form field `isAlarmCleared` · `is_alarmed` — form field `isAlarmed` · `lead_minutes` — form field `leadMinutes` · `alarm_due` — form field `alarmDue` · `series_id` — form field `seriesID` · `original_time` — form field `originalTime` · `start_time` — form field `startTime` · `end_time` — form field `endTime` · `duration` — form field · `external_id` — form field `externalId` · `calendar_uid` — form field `calendarUid` · `accessor_id` — form field `accessorId` · `location` — form field · `is_timeless` — form field `isTimeless` · `is_all_day` — form field `isAllDay` · `is_private` — form field `isPrivate` · `is_recurring` — form field `isRecurring` · `activity_priority_id` — form field `activityPriorityId` · `activity_priority_name` — form field `activityPriorityName` · `activity_type_id` — form field `activityTypeId` · `activity_type_name` — form field `activityTypeName` · `attachment` — form field · `banner_color` — form field `bannerColor` · `details` — form field · `subject` — form field · `recur_spec` — form field `recurSpec` · `created` — form field · `edited` — form field · `scheduled_by_id` — form field `scheduledById` · `scheduled_by` — form field `scheduledBy` · `scheduled_for_id` — form field `scheduledForId` · `scheduled_for` — form field `scheduledFor` · `scheduled_with_company` — form field `scheduledWithCompany` · `scheduled_with_email` — form field `scheduledWithEmail` · `scheduled_with_phone` — form field `scheduledWithPhone` · `scheduled_with_phone_ext` — form field `scheduledWithPhoneExt` · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field
- **Returns (parsed)**: `ActWebApiModelsActivitiesActivityOccurrence`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksPostTasks87E31868ErrorBody]`
- **Error**: `TasksPostTasks87E31868ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgva` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsActivitiesRecurSpecVariantVdwzqe` | `act/models/act_web_api_models_activities_recur_spec_variant_vdwzqe.py` |
| `ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict` | `act/models/act_web_api_models_activities_recur_spec_variant_vdwzqe.py` |
| `ActWebApiModelsCompaniesEmbeddedCompany` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsCompaniesEmbeddedCompanyDict` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsActivitiesEmbededActivityContact` | `act/models/act_web_api_models_activities_embeded_activity_contact.py` |
| `ActWebApiModelsActivitiesEmbededActivityContactDict` | `act/models/act_web_api_models_activities_embeded_activity_contact.py` |
| `ActWebApiModelsGroupsEmbeddedGroup` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsGroupsEmbeddedGroupDict` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunity` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunityDict` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsActivitiesActivityOccurrence` | `act/models/act_web_api_models_activities_activity_occurrence.py` |
| `TasksPostTasks87E31868ErrorBody` | `act/errors/tasks_post_tasks87_e31868_error.py` |

### client.tasks.tasks_put_associated_tasks_from_contact_70092312

- **Route**: `PUT /api/contacts/{contactId}/associated-tasks/{taskId}`
- **Signature**: `def tasks_put_associated_tasks_from_contact_70092312(contact_id: str, task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`, `task_id`
- **Params**: `contact_id` — path `contactId` · `task_id` — path `taskId`
- **Returns (parsed)**: `ActWebApiModelsActivitiesActivityOccurrence`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksPutAssociatedTasksFromContact70092312ErrorBody]`
- **Error**: `TasksPutAssociatedTasksFromContact70092312ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsActivitiesActivityOccurrence` | `act/models/act_web_api_models_activities_activity_occurrence.py` |
| `TasksPutAssociatedTasksFromContact70092312ErrorBody` | `act/errors/tasks_put_associated_tasks_from_contact70092312_error.py` |

### client.tasks.tasks_put_clear_all_task_alarms_bfab9_d20

- **Route**: `PUT /api/tasks/clear-all-alarms`
- **Signature**: `def tasks_put_clear_all_task_alarms_bfab9_d20(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TasksPutClearAllTaskAlarmsBfab9D20ErrorBody]`
- **Error**: `TasksPutClearAllTaskAlarmsBfab9D20ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TasksPutClearAllTaskAlarmsBfab9D20ErrorBody` | `act/errors/tasks_put_clear_all_task_alarms_bfab9_d20_error.py` |

### client.tasks.tasks_put_clear_task_alarms_multi_6_d1600_dd

- **Route**: `PUT /api/tasks/clear-alarms`
- **Signature**: `def tasks_put_clear_task_alarms_multi_6_d1600_dd(*, ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `ids` — form field
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TasksPutClearTaskAlarmsMulti6D1600DdErrorBody]`
- **Error**: `TasksPutClearTaskAlarmsMulti6D1600DdErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TasksPutClearTaskAlarmsMulti6D1600DdErrorBody` | `act/errors/tasks_put_clear_task_alarms_multi6_d1600_dd_error.py` |

### client.tasks.tasks_put_clear_task_alarms_a1_bc070_f

- **Route**: `PUT /api/tasks/{id}/clear-alarms`
- **Signature**: `def tasks_put_clear_task_alarms_a1_bc070_f(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `ActWebApiModelsActivitiesClearActivity`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesClearActivity, TasksPutClearTaskAlarmsA1Bc070FErrorBody]`
- **Error**: `TasksPutClearTaskAlarmsA1Bc070FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsActivitiesClearActivity` | `act/models/act_web_api_models_activities_clear_activity.py` |
| `TasksPutClearTaskAlarmsA1Bc070FErrorBody` | `act/errors/tasks_put_clear_task_alarms_a1_bc070_f_error.py` |

### client.tasks.tasks_put_clear_task_0212212_a

- **Route**: `PUT /api/tasks/clear`
- **Signature**: `def tasks_put_clear_task_0212212_a(*, result: ActWebApiModelsTasksClearResultType | ActWebApiModelsTasksClearResultTypeDict | None = None, history: ActWebApiModelsTasksClearTaskHistory | ActWebApiModelsTasksClearTaskHistoryDict | None = None, tasks: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `result` — form field · `history` — form field · `tasks` — form field
- **Returns (parsed)**: `ActWebApiModelsActivitiesClearActivity`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesClearActivity, TasksPutClearTask0212212AErrorBody]`
- **Error**: `TasksPutClearTask0212212AErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsTasksClearResultType` | `act/models/act_web_api_models_tasks_clear_result_type.py` |
| `ActWebApiModelsTasksClearResultTypeDict` | `act/models/act_web_api_models_tasks_clear_result_type.py` |
| `ActWebApiModelsTasksClearTaskHistory` | `act/models/act_web_api_models_tasks_clear_task_history.py` |
| `ActWebApiModelsTasksClearTaskHistoryDict` | `act/models/act_web_api_models_tasks_clear_task_history.py` |
| `ActWebApiModelsActivitiesClearActivity` | `act/models/act_web_api_models_activities_clear_activity.py` |
| `TasksPutClearTask0212212AErrorBody` | `act/errors/tasks_put_clear_task0212212_a_error.py` |

### client.tasks.tasks_put_clear_task_4_bc27298

- **Route**: `PUT /api/tasks/{taskId}/clear`
- **Signature**: `def tasks_put_clear_task_4_bc27298(task_id: str, *, result: ActWebApiModelsTasksClearResultType | ActWebApiModelsTasksClearResultTypeDict | None = None, history: ActWebApiModelsTasksClearTaskHistory | ActWebApiModelsTasksClearTaskHistoryDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId` · `result` — form field · `history` — form field
- **Returns (parsed)**: `ActWebApiModelsActivitiesClearActivity`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesClearActivity, TasksPutClearTask4Bc27298ErrorBody]`
- **Error**: `TasksPutClearTask4Bc27298ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsTasksClearResultType` | `act/models/act_web_api_models_tasks_clear_result_type.py` |
| `ActWebApiModelsTasksClearResultTypeDict` | `act/models/act_web_api_models_tasks_clear_result_type.py` |
| `ActWebApiModelsTasksClearTaskHistory` | `act/models/act_web_api_models_tasks_clear_task_history.py` |
| `ActWebApiModelsTasksClearTaskHistoryDict` | `act/models/act_web_api_models_tasks_clear_task_history.py` |
| `ActWebApiModelsActivitiesClearActivity` | `act/models/act_web_api_models_activities_clear_activity.py` |
| `TasksPutClearTask4Bc27298ErrorBody` | `act/errors/tasks_put_clear_task4_bc27298_error.py` |

### client.tasks.tasks_put_duplicate_tasks_207483_be

- **Route**: `PUT /api/tasks/duplicate`
- **Signature**: `def tasks_put_duplicate_tasks_207483_be(*, tasks: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `tasks` — form field
- **Returns (parsed)**: `list[ActWebApiModelsActivitiesActivityOccurrence]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsActivitiesActivityOccurrence], TasksPutDuplicateTasks207483BeErrorBody]`
- **Error**: `TasksPutDuplicateTasks207483BeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsActivitiesActivityOccurrence` | `act/models/act_web_api_models_activities_activity_occurrence.py` |
| `TasksPutDuplicateTasks207483BeErrorBody` | `act/errors/tasks_put_duplicate_tasks207483_be_error.py` |

### client.tasks.tasks_put_duplicate_tasks_315_f2_fb1

- **Route**: `PUT /api/tasks/{taskId}/duplicate`
- **Signature**: `def tasks_put_duplicate_tasks_315_f2_fb1(task_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId`
- **Returns (parsed)**: `list[ActWebApiModelsActivitiesActivityOccurrence]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsActivitiesActivityOccurrence], TasksPutDuplicateTasks315F2Fb1ErrorBody]`
- **Error**: `TasksPutDuplicateTasks315F2Fb1ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsActivitiesActivityOccurrence` | `act/models/act_web_api_models_activities_activity_occurrence.py` |
| `TasksPutDuplicateTasks315F2Fb1ErrorBody` | `act/errors/tasks_put_duplicate_tasks315_f2_fb1_error.py` |

### client.tasks.tasks_put_mark_all_task_snooze_alarms_read_25_db106_b

- **Route**: `PUT /api/tasks/alarms/mark-all-snooze-read`
- **Signature**: `def tasks_put_mark_all_task_snooze_alarms_read_25_db106_b(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TasksPutMarkAllTaskSnoozeAlarmsRead25Db106BErrorBody]`
- **Error**: `TasksPutMarkAllTaskSnoozeAlarmsRead25Db106BErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TasksPutMarkAllTaskSnoozeAlarmsRead25Db106BErrorBody` | `act/errors/tasks_put_mark_all_task_snooze_alarms_read25_db106_b_error.py` |

### client.tasks.tasks_put_mark_task_snooze_alarms_read_3_a2_bcc86

- **Route**: `PUT /api/tasks/alarms/mark-snooze-read`
- **Signature**: `def tasks_put_mark_task_snooze_alarms_read_3_a2_bcc86(*, activity_ids: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `activity_ids` — form field `activityIds`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TasksPutMarkTaskSnoozeAlarmsRead3A2Bcc86ErrorBody]`
- **Error**: `TasksPutMarkTaskSnoozeAlarmsRead3A2Bcc86ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TasksPutMarkTaskSnoozeAlarmsRead3A2Bcc86ErrorBody` | `act/errors/tasks_put_mark_task_snooze_alarms_read3_a2_bcc86_error.py` |

### client.tasks.tasks_put_recurring_task_0777_aa11

- **Route**: `PUT /api/recurring-tasks/{recurringId}`
- **Signature**: `def tasks_put_recurring_task_0777_aa11(recurring_id: str, *, format_: FormatOrStr | None = None, id_: str | None = None, is_cleared: bool | None = None, is_alarm_cleared: bool | None = None, is_alarmed: bool | None = None, lead_minutes: int | None = None, alarm_due: str | None = None, original_time: RFC3339DateTime | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, external_id: str | None = None, calendar_uid: str | None = None, duration: str | None = None, duration_display: str | None = None, location: str | None = None, is_timeless: bool | None = None, is_all_day: bool | None = None, is_private: bool | None = None, is_recurring: bool | None = None, activity_priority_id: int | None = None, activity_priority_name: str | None = None, activity_type_id: int | None = None, activity_type_name: str | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantEvjgva | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict | None = None, banner_color: str | None = None, details: str | None = None, subject: str | None = None, recur_spec: ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, scheduled_by_id: str | None = None, scheduled_by: str | None = None, scheduled_for_id: str | None = None, scheduled_for: str | None = None, scheduled_with_company: str | None = None, scheduled_with_email: str | None = None, scheduled_with_phone: str | None = None, scheduled_with_phone_ext: str | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `recurring_id`
- **Params**: `recurring_id` — path `recurringId` · `format_` — query `format` · `id_` — form field `id` · `is_cleared` — form field `isCleared` · `is_alarm_cleared` — form field `isAlarmCleared` · `is_alarmed` — form field `isAlarmed` · `lead_minutes` — form field `leadMinutes` · `alarm_due` — form field `alarmDue` · `original_time` — form field `originalTime` · `start_time` — form field `startTime` · `end_time` — form field `endTime` · `external_id` — form field `externalId` · `calendar_uid` — form field `calendarUid` · `duration` — form field · `duration_display` — form field `durationDisplay` · `location` — form field · `is_timeless` — form field `isTimeless` · `is_all_day` — form field `isAllDay` · `is_private` — form field `isPrivate` · `is_recurring` — form field `isRecurring` · `activity_priority_id` — form field `activityPriorityId` · `activity_priority_name` — form field `activityPriorityName` · `activity_type_id` — form field `activityTypeId` · `activity_type_name` — form field `activityTypeName` · `attachment` — form field · `banner_color` — form field `bannerColor` · `details` — form field · `subject` — form field · `recur_spec` — form field `recurSpec` · `created` — form field · `edited` — form field · `scheduled_by_id` — form field `scheduledById` · `scheduled_by` — form field `scheduledBy` · `scheduled_for_id` — form field `scheduledForId` · `scheduled_for` — form field `scheduledFor` · `scheduled_with_company` — form field `scheduledWithCompany` · `scheduled_with_email` — form field `scheduledWithEmail` · `scheduled_with_phone` — form field `scheduledWithPhone` · `scheduled_with_phone_ext` — form field `scheduledWithPhoneExt` · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field
- **Returns (parsed)**: `ActWebApiModelsActivitiesActivitySeries`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesActivitySeries, TasksPutRecurringTask0777Aa11ErrorBody]`
- **Error**: `TasksPutRecurringTask0777Aa11ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgva` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsActivitiesRecurSpecVariantVdwzqe` | `act/models/act_web_api_models_activities_recur_spec_variant_vdwzqe.py` |
| `ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict` | `act/models/act_web_api_models_activities_recur_spec_variant_vdwzqe.py` |
| `ActWebApiModelsCompaniesEmbeddedCompany` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsCompaniesEmbeddedCompanyDict` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsActivitiesEmbededActivityContact` | `act/models/act_web_api_models_activities_embeded_activity_contact.py` |
| `ActWebApiModelsActivitiesEmbededActivityContactDict` | `act/models/act_web_api_models_activities_embeded_activity_contact.py` |
| `ActWebApiModelsGroupsEmbeddedGroup` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsGroupsEmbeddedGroupDict` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunity` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunityDict` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsActivitiesActivitySeries` | `act/models/act_web_api_models_activities_activity_series.py` |
| `TasksPutRecurringTask0777Aa11ErrorBody` | `act/errors/tasks_put_recurring_task0777_aa11_error.py` |

### client.tasks.tasks_put_scheduled_for_activity_625_fbbdc

- **Route**: `PUT /api/organizers/{userId}/tasks/{taskId}`
- **Signature**: `def tasks_put_scheduled_for_activity_625_fbbdc(task_id: str, user_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`, `user_id`
- **Params**: `task_id` — path `taskId` · `user_id` — path `userId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TasksPutScheduledForActivity625FbbdcErrorBody]`
- **Error**: `TasksPutScheduledForActivity625FbbdcErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TasksPutScheduledForActivity625FbbdcErrorBody` | `act/errors/tasks_put_scheduled_for_activity625_fbbdc_error.py` |

### client.tasks.tasks_put_snooze_task_alarms_0_badf053

- **Route**: `PUT /api/tasks/alarms/snooze`
- **Signature**: `def tasks_put_snooze_task_alarms_0_badf053(*, activity_ids: list[str] | None = None, snooze_minutes: int | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `activity_ids` — form field `activityIds` · `snooze_minutes` — form field `snoozeMinutes`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], TasksPutSnoozeTaskAlarms0Badf053ErrorBody]`
- **Error**: `TasksPutSnoozeTaskAlarms0Badf053ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TasksPutSnoozeTaskAlarms0Badf053ErrorBody` | `act/errors/tasks_put_snooze_task_alarms0_badf053_error.py` |

### client.tasks.tasks_put_tasks_f1_b2_c288

- **Route**: `PUT /api/tasks/{taskId}`
- **Signature**: `def tasks_put_tasks_f1_b2_c288(task_id: str, *, format_: FormatOrStr | None = None, id_: str | None = None, is_cleared: bool | None = None, is_alarm_cleared: bool | None = None, is_alarmed: bool | None = None, lead_minutes: int | None = None, alarm_due: str | None = None, series_id: str | None = None, original_time: RFC3339DateTime | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, duration: str | None = None, external_id: str | None = None, calendar_uid: str | None = None, accessor_id: str | None = None, location: str | None = None, is_timeless: bool | None = None, is_all_day: bool | None = None, is_private: bool | None = None, is_recurring: bool | None = None, activity_priority_id: int | None = None, activity_priority_name: str | None = None, activity_type_id: int | None = None, activity_type_name: str | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantEvjgva | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict | None = None, banner_color: str | None = None, details: str | None = None, subject: str | None = None, recur_spec: ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, scheduled_by_id: str | None = None, scheduled_by: str | None = None, scheduled_for_id: str | None = None, scheduled_for: str | None = None, scheduled_with_company: str | None = None, scheduled_with_email: str | None = None, scheduled_with_phone: str | None = None, scheduled_with_phone_ext: str | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `task_id`
- **Params**: `task_id` — path `taskId` · `format_` — query `format` · `id_` — form field `id` · `is_cleared` — form field `isCleared` · `is_alarm_cleared` — form field `isAlarmCleared` · `is_alarmed` — form field `isAlarmed` · `lead_minutes` — form field `leadMinutes` · `alarm_due` — form field `alarmDue` · `series_id` — form field `seriesID` · `original_time` — form field `originalTime` · `start_time` — form field `startTime` · `end_time` — form field `endTime` · `duration` — form field · `external_id` — form field `externalId` · `calendar_uid` — form field `calendarUid` · `accessor_id` — form field `accessorId` · `location` — form field · `is_timeless` — form field `isTimeless` · `is_all_day` — form field `isAllDay` · `is_private` — form field `isPrivate` · `is_recurring` — form field `isRecurring` · `activity_priority_id` — form field `activityPriorityId` · `activity_priority_name` — form field `activityPriorityName` · `activity_type_id` — form field `activityTypeId` · `activity_type_name` — form field `activityTypeName` · `attachment` — form field · `banner_color` — form field `bannerColor` · `details` — form field · `subject` — form field · `recur_spec` — form field `recurSpec` · `created` — form field · `edited` — form field · `scheduled_by_id` — form field `scheduledById` · `scheduled_by` — form field `scheduledBy` · `scheduled_for_id` — form field `scheduledForId` · `scheduled_for` — form field `scheduledFor` · `scheduled_with_company` — form field `scheduledWithCompany` · `scheduled_with_email` — form field `scheduledWithEmail` · `scheduled_with_phone` — form field `scheduledWithPhone` · `scheduled_with_phone_ext` — form field `scheduledWithPhoneExt` · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field
- **Returns (parsed)**: `ActWebApiModelsActivitiesActivityOccurrence`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesActivityOccurrence, TasksPutTasksF1B2C288ErrorBody]`
- **Error**: `TasksPutTasksF1B2C288ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgva` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict` | `act/models/act_web_api_models_attachments_attachment_variant_evjgva.py` |
| `ActWebApiModelsActivitiesRecurSpecVariantVdwzqe` | `act/models/act_web_api_models_activities_recur_spec_variant_vdwzqe.py` |
| `ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict` | `act/models/act_web_api_models_activities_recur_spec_variant_vdwzqe.py` |
| `ActWebApiModelsCompaniesEmbeddedCompany` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsCompaniesEmbeddedCompanyDict` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsActivitiesEmbededActivityContact` | `act/models/act_web_api_models_activities_embeded_activity_contact.py` |
| `ActWebApiModelsActivitiesEmbededActivityContactDict` | `act/models/act_web_api_models_activities_embeded_activity_contact.py` |
| `ActWebApiModelsGroupsEmbeddedGroup` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsGroupsEmbeddedGroupDict` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunity` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsOpportunitiesEmbeddedOpportunityDict` | `act/models/act_web_api_models_opportunities_embedded_opportunity.py` |
| `ActWebApiModelsActivitiesActivityOccurrence` | `act/models/act_web_api_models_activities_activity_occurrence.py` |
| `TasksPutTasksF1B2C288ErrorBody` | `act/errors/tasks_put_tasks_f1_b2_c288_error.py` |

