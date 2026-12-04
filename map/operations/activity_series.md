<!-- Generated file — do not edit; regenerated with the SDK. -->

# ActivitySeries — operations

Accessor: `client.activity_series` · Source: `act/apis/activity_series.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.activity_series.activity_series_delete_deprecated_fbe2_ffcb

- **Route**: `DELETE /api/ActivitySeries/{id}`
- **Signature**: `def activity_series_delete_deprecated_fbe2_ffcb(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], ActivitySeriesDeleteDeprecatedFbe2FfcbErrorBody]`
- **Error**: `ActivitySeriesDeleteDeprecatedFbe2FfcbErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActivitySeriesDeleteDeprecatedFbe2FfcbErrorBody` | `act/errors/activity_series_delete_deprecated_fbe2_ffcb_error.py` |

### client.activity_series.activity_series_get_deprecated_1026_bb09

- **Route**: `GET /api/ActivitySeries/{id}`
- **Signature**: `def activity_series_get_deprecated_1026_bb09(id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `format_` — query `format`
- **Returns (parsed)**: `ActWebApiModelsActivitiesActivitySeries`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesActivitySeries, ActivitySeriesGetDeprecated1026Bb09ErrorBody]`
- **Error**: `ActivitySeriesGetDeprecated1026Bb09ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `ActWebApiModelsActivitiesActivitySeries` | `act/models/act_web_api_models_activities_activity_series.py` |
| `ActivitySeriesGetDeprecated1026Bb09ErrorBody` | `act/errors/activity_series_get_deprecated1026_bb09_error.py` |

### client.activity_series.activity_series_get_deprecated_fe2_f02_d8

- **Route**: `GET /api/ActivitySeries`
- **Signature**: `def activity_series_get_deprecated_fe2_f02_d8(*, format_: FormatOrStr | None = None, filter_by: FilterByOrStr | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — query `format` · `filter_by` — query `filterBy`
- **Returns (parsed)**: `list[ActWebApiModelsActivitiesActivitySeries]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsActivitiesActivitySeries], ActivitySeriesGetDeprecatedFe2F02D8ErrorBody]`
- **Error**: `ActivitySeriesGetDeprecatedFe2F02D8ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FormatOrStr` | `act/models/enums/format.py` |
| `FilterByOrStr` | `act/models/enums/filter_by.py` |
| `ActWebApiModelsActivitiesActivitySeries` | `act/models/act_web_api_models_activities_activity_series.py` |
| `ActivitySeriesGetDeprecatedFe2F02D8ErrorBody` | `act/errors/activity_series_get_deprecated_fe2_f02_d8_error.py` |

### client.activity_series.activity_series_patch_deprecated_70_f1_ee46

- **Route**: `PATCH /api/ActivitySeries/{id}`
- **Signature**: `def activity_series_patch_deprecated_70_f1_ee46(id_template: str, *, format_: FormatOrStr | None = None, id_: str | None = None, is_cleared: bool | None = None, is_alarm_cleared: bool | None = None, is_alarmed: bool | None = None, lead_minutes: int | None = None, alarm_due: str | None = None, original_time: RFC3339DateTime | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, external_id: str | None = None, calendar_uid: str | None = None, duration: str | None = None, duration_display: str | None = None, location: str | None = None, is_timeless: bool | None = None, is_all_day: bool | None = None, is_private: bool | None = None, is_recurring: bool | None = None, activity_priority_id: int | None = None, activity_priority_name: str | None = None, activity_type_id: int | None = None, activity_type_name: str | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantEvjgva | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict | None = None, banner_color: str | None = None, details: str | None = None, subject: str | None = None, recur_spec: ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, scheduled_by_id: str | None = None, scheduled_by: str | None = None, scheduled_for_id: str | None = None, scheduled_for: str | None = None, scheduled_with_company: str | None = None, scheduled_with_email: str | None = None, scheduled_with_phone: str | None = None, scheduled_with_phone_ext: str | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`
- **Params**: `id_template` — path `id` · `format_` — query `format` · `id_` — form field `id` · `is_cleared` — form field `isCleared` · `is_alarm_cleared` — form field `isAlarmCleared` · `is_alarmed` — form field `isAlarmed` · `lead_minutes` — form field `leadMinutes` · `alarm_due` — form field `alarmDue` · `original_time` — form field `originalTime` · `start_time` — form field `startTime` · `end_time` — form field `endTime` · `external_id` — form field `externalId` · `calendar_uid` — form field `calendarUid` · `duration` — form field · `duration_display` — form field `durationDisplay` · `location` — form field · `is_timeless` — form field `isTimeless` · `is_all_day` — form field `isAllDay` · `is_private` — form field `isPrivate` · `is_recurring` — form field `isRecurring` · `activity_priority_id` — form field `activityPriorityId` · `activity_priority_name` — form field `activityPriorityName` · `activity_type_id` — form field `activityTypeId` · `activity_type_name` — form field `activityTypeName` · `attachment` — form field · `banner_color` — form field `bannerColor` · `details` — form field · `subject` — form field · `recur_spec` — form field `recurSpec` · `created` — form field · `edited` — form field · `scheduled_by_id` — form field `scheduledById` · `scheduled_by` — form field `scheduledBy` · `scheduled_for_id` — form field `scheduledForId` · `scheduled_for` — form field `scheduledFor` · `scheduled_with_company` — form field `scheduledWithCompany` · `scheduled_with_email` — form field `scheduledWithEmail` · `scheduled_with_phone` — form field `scheduledWithPhone` · `scheduled_with_phone_ext` — form field `scheduledWithPhoneExt` · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field
- **Returns (parsed)**: `ActWebApiModelsActivitiesActivitySeries`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesActivitySeries, ActivitySeriesPatchDeprecated70F1Ee46ErrorBody]`
- **Error**: `ActivitySeriesPatchDeprecated70F1Ee46ErrorBody` — **Case A (typed)**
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
| `ActivitySeriesPatchDeprecated70F1Ee46ErrorBody` | `act/errors/activity_series_patch_deprecated70_f1_ee46_error.py` |

### client.activity_series.activity_series_post_deprecated_3028_aef2

- **Route**: `POST /api/ActivitySeries`
- **Signature**: `def activity_series_post_deprecated_3028_aef2(*, format_: FormatOrStr | None = None, id_: str | None = None, is_cleared: bool | None = None, is_alarm_cleared: bool | None = None, is_alarmed: bool | None = None, lead_minutes: int | None = None, alarm_due: str | None = None, original_time: RFC3339DateTime | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, external_id: str | None = None, calendar_uid: str | None = None, duration: str | None = None, duration_display: str | None = None, location: str | None = None, is_timeless: bool | None = None, is_all_day: bool | None = None, is_private: bool | None = None, is_recurring: bool | None = None, activity_priority_id: int | None = None, activity_priority_name: str | None = None, activity_type_id: int | None = None, activity_type_name: str | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantEvjgva | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict | None = None, banner_color: str | None = None, details: str | None = None, subject: str | None = None, recur_spec: ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, scheduled_by_id: str | None = None, scheduled_by: str | None = None, scheduled_for_id: str | None = None, scheduled_for: str | None = None, scheduled_with_company: str | None = None, scheduled_with_email: str | None = None, scheduled_with_phone: str | None = None, scheduled_with_phone_ext: str | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `format_` — query `format` · `id_` — form field `id` · `is_cleared` — form field `isCleared` · `is_alarm_cleared` — form field `isAlarmCleared` · `is_alarmed` — form field `isAlarmed` · `lead_minutes` — form field `leadMinutes` · `alarm_due` — form field `alarmDue` · `original_time` — form field `originalTime` · `start_time` — form field `startTime` · `end_time` — form field `endTime` · `external_id` — form field `externalId` · `calendar_uid` — form field `calendarUid` · `duration` — form field · `duration_display` — form field `durationDisplay` · `location` — form field · `is_timeless` — form field `isTimeless` · `is_all_day` — form field `isAllDay` · `is_private` — form field `isPrivate` · `is_recurring` — form field `isRecurring` · `activity_priority_id` — form field `activityPriorityId` · `activity_priority_name` — form field `activityPriorityName` · `activity_type_id` — form field `activityTypeId` · `activity_type_name` — form field `activityTypeName` · `attachment` — form field · `banner_color` — form field `bannerColor` · `details` — form field · `subject` — form field · `recur_spec` — form field `recurSpec` · `created` — form field · `edited` — form field · `scheduled_by_id` — form field `scheduledById` · `scheduled_by` — form field `scheduledBy` · `scheduled_for_id` — form field `scheduledForId` · `scheduled_for` — form field `scheduledFor` · `scheduled_with_company` — form field `scheduledWithCompany` · `scheduled_with_email` — form field `scheduledWithEmail` · `scheduled_with_phone` — form field `scheduledWithPhone` · `scheduled_with_phone_ext` — form field `scheduledWithPhoneExt` · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field
- **Returns (parsed)**: `ActWebApiModelsActivitiesActivitySeries`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesActivitySeries, ActivitySeriesPostDeprecated3028Aef2ErrorBody]`
- **Error**: `ActivitySeriesPostDeprecated3028Aef2ErrorBody` — **Case A (typed)**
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
| `ActivitySeriesPostDeprecated3028Aef2ErrorBody` | `act/errors/activity_series_post_deprecated3028_aef2_error.py` |

### client.activity_series.activity_series_put_deprecated_cda0_e3_cc

- **Route**: `PUT /api/ActivitySeries/{id}`
- **Signature**: `def activity_series_put_deprecated_cda0_e3_cc(id_template: str, *, format_: FormatOrStr | None = None, id_: str | None = None, is_cleared: bool | None = None, is_alarm_cleared: bool | None = None, is_alarmed: bool | None = None, lead_minutes: int | None = None, alarm_due: str | None = None, original_time: RFC3339DateTime | None = None, start_time: RFC3339DateTime | None = None, end_time: RFC3339DateTime | None = None, external_id: str | None = None, calendar_uid: str | None = None, duration: str | None = None, duration_display: str | None = None, location: str | None = None, is_timeless: bool | None = None, is_all_day: bool | None = None, is_private: bool | None = None, is_recurring: bool | None = None, activity_priority_id: int | None = None, activity_priority_name: str | None = None, activity_type_id: int | None = None, activity_type_name: str | None = None, attachment: ActWebApiModelsAttachmentsAttachmentVariantEvjgva | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict | None = None, banner_color: str | None = None, details: str | None = None, subject: str | None = None, recur_spec: ActWebApiModelsActivitiesRecurSpecVariantVdwzqe | ActWebApiModelsActivitiesRecurSpecVariantVdwzqeDict | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, scheduled_by_id: str | None = None, scheduled_by: str | None = None, scheduled_for_id: str | None = None, scheduled_for: str | None = None, scheduled_with_company: str | None = None, scheduled_with_email: str | None = None, scheduled_with_phone: str | None = None, scheduled_with_phone_ext: str | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, contacts: list[ActWebApiModelsActivitiesEmbededActivityContact | ActWebApiModelsActivitiesEmbededActivityContactDict] | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, opportunities: list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_template`
- **Params**: `id_template` — path `id` · `format_` — query `format` · `id_` — form field `id` · `is_cleared` — form field `isCleared` · `is_alarm_cleared` — form field `isAlarmCleared` · `is_alarmed` — form field `isAlarmed` · `lead_minutes` — form field `leadMinutes` · `alarm_due` — form field `alarmDue` · `original_time` — form field `originalTime` · `start_time` — form field `startTime` · `end_time` — form field `endTime` · `external_id` — form field `externalId` · `calendar_uid` — form field `calendarUid` · `duration` — form field · `duration_display` — form field `durationDisplay` · `location` — form field · `is_timeless` — form field `isTimeless` · `is_all_day` — form field `isAllDay` · `is_private` — form field `isPrivate` · `is_recurring` — form field `isRecurring` · `activity_priority_id` — form field `activityPriorityId` · `activity_priority_name` — form field `activityPriorityName` · `activity_type_id` — form field `activityTypeId` · `activity_type_name` — form field `activityTypeName` · `attachment` — form field · `banner_color` — form field `bannerColor` · `details` — form field · `subject` — form field · `recur_spec` — form field `recurSpec` · `created` — form field · `edited` — form field · `scheduled_by_id` — form field `scheduledById` · `scheduled_by` — form field `scheduledBy` · `scheduled_for_id` — form field `scheduledForId` · `scheduled_for` — form field `scheduledFor` · `scheduled_with_company` — form field `scheduledWithCompany` · `scheduled_with_email` — form field `scheduledWithEmail` · `scheduled_with_phone` — form field `scheduledWithPhone` · `scheduled_with_phone_ext` — form field `scheduledWithPhoneExt` · `companies` — form field · `contacts` — form field · `groups` — form field · `opportunities` — form field
- **Returns (parsed)**: `ActWebApiModelsActivitiesActivitySeries`
- **Returns (raw)**: `ApiResult[ActWebApiModelsActivitiesActivitySeries, ActivitySeriesPutDeprecatedCda0E3CcErrorBody]`
- **Error**: `ActivitySeriesPutDeprecatedCda0E3CcErrorBody` — **Case A (typed)**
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
| `ActivitySeriesPutDeprecatedCda0E3CcErrorBody` | `act/errors/activity_series_put_deprecated_cda0_e3_cc_error.py` |

