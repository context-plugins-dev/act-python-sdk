<!-- Generated file — do not edit; regenerated with the SDK. -->

# Calendar — operations

Accessor: `client.calendar` · Source: `act/apis/calendar.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.calendar.calendar_get_preferences_ad38_d5_be

- **Route**: `GET /api/calendar/preferences`
- **Signature**: `def calendar_get_preferences_ad38_d5_be(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsCalendarCalendarPreferences`
- **Returns (raw)**: `ApiResult[ActWebApiModelsCalendarCalendarPreferences, CalendarGetPreferencesAd38D5BeErrorBody]`
- **Error**: `CalendarGetPreferencesAd38D5BeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCalendarCalendarPreferences` | `act/models/act_web_api_models_calendar_calendar_preferences.py` |
| `CalendarGetPreferencesAd38D5BeErrorBody` | `act/errors/calendar_get_preferences_ad38_d5_be_error.py` |

### client.calendar.calendar_get_4342_d274

- **Route**: `GET /api/calendar`
- **Signature**: `def calendar_get_4342_d274(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `ActWebApiModelsCalendarSchedule`
- **Returns (raw)**: `ApiResult[ActWebApiModelsCalendarSchedule, CalendarGet4342D274ErrorBody]`
- **Error**: `CalendarGet4342D274ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCalendarSchedule` | `act/models/act_web_api_models_calendar_schedule.py` |
| `CalendarGet4342D274ErrorBody` | `act/errors/calendar_get4342_d274_error.py` |

### client.calendar.calendar_post_preference_4_e44150_a

- **Route**: `POST /api/calendar/preferences`
- **Signature**: `def calendar_post_preference_4_e44150_a(*, firs_day_of_work_week: FirsDayOfWorkWeekOrStr | None = None, number_of_work_week_days: int | None = None, start_time: RFC3339DateTime | None = None, end_tme: RFC3339DateTime | None = None, daily_calendar_increment: int | None = None, work_week_calendar_increment: int | None = None, firs_day_of_week: FirsDayOfWeekOrStr | None = None, first_week_of_year_month: int | None = None, first_week_of_year_day: int | None = None, calendar_show_on: str | None = None, enable_popups_for: str | None = None, activity_duration_banner: int | None = None, display_events: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `firs_day_of_work_week` — form field `firsDayOfWorkWeek` · `number_of_work_week_days` — form field `numberOfWorkWeekDays` · `start_time` — form field `startTime` · `end_tme` — form field `endTme` · `daily_calendar_increment` — form field `dailyCalendarIncrement` · `work_week_calendar_increment` — form field `workWeekCalendarIncrement` · `firs_day_of_week` — form field `firsDayOfWeek` · `first_week_of_year_month` — form field `firstWeekOfYearMonth` · `first_week_of_year_day` — form field `firstWeekOfYearDay` · `calendar_show_on` — form field `calendarShowOn` · `enable_popups_for` — form field `enablePopupsFor` · `activity_duration_banner` — form field `activityDurationBanner` · `display_events` — form field `displayEvents`
- **Returns (parsed)**: `ActWebApiModelsCalendarCalendarPreferences`
- **Returns (raw)**: `ApiResult[ActWebApiModelsCalendarCalendarPreferences, CalendarPostPreference4E44150AErrorBody]`
- **Error**: `CalendarPostPreference4E44150AErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FirsDayOfWorkWeekOrStr` | `act/models/enums/firs_day_of_work_week.py` |
| `FirsDayOfWeekOrStr` | `act/models/enums/firs_day_of_week.py` |
| `ActWebApiModelsCalendarCalendarPreferences` | `act/models/act_web_api_models_calendar_calendar_preferences.py` |
| `CalendarPostPreference4E44150AErrorBody` | `act/errors/calendar_post_preference4_e44150_a_error.py` |

### client.calendar.calendar_put_preference_de71004_c

- **Route**: `PUT /api/calendar/preferences`
- **Signature**: `def calendar_put_preference_de71004_c(*, firs_day_of_work_week: FirsDayOfWorkWeekOrStr | None = None, number_of_work_week_days: int | None = None, start_time: RFC3339DateTime | None = None, end_tme: RFC3339DateTime | None = None, daily_calendar_increment: int | None = None, work_week_calendar_increment: int | None = None, firs_day_of_week: FirsDayOfWeekOrStr | None = None, first_week_of_year_month: int | None = None, first_week_of_year_day: int | None = None, calendar_show_on: str | None = None, enable_popups_for: str | None = None, activity_duration_banner: int | None = None, display_events: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `firs_day_of_work_week` — form field `firsDayOfWorkWeek` · `number_of_work_week_days` — form field `numberOfWorkWeekDays` · `start_time` — form field `startTime` · `end_tme` — form field `endTme` · `daily_calendar_increment` — form field `dailyCalendarIncrement` · `work_week_calendar_increment` — form field `workWeekCalendarIncrement` · `firs_day_of_week` — form field `firsDayOfWeek` · `first_week_of_year_month` — form field `firstWeekOfYearMonth` · `first_week_of_year_day` — form field `firstWeekOfYearDay` · `calendar_show_on` — form field `calendarShowOn` · `enable_popups_for` — form field `enablePopupsFor` · `activity_duration_banner` — form field `activityDurationBanner` · `display_events` — form field `displayEvents`
- **Returns (parsed)**: `ActWebApiModelsCalendarCalendarPreferences`
- **Returns (raw)**: `ApiResult[ActWebApiModelsCalendarCalendarPreferences, CalendarPutPreferenceDe71004CErrorBody]`
- **Error**: `CalendarPutPreferenceDe71004CErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `FirsDayOfWorkWeekOrStr` | `act/models/enums/firs_day_of_work_week.py` |
| `FirsDayOfWeekOrStr` | `act/models/enums/firs_day_of_week.py` |
| `ActWebApiModelsCalendarCalendarPreferences` | `act/models/act_web_api_models_calendar_calendar_preferences.py` |
| `CalendarPutPreferenceDe71004CErrorBody` | `act/errors/calendar_put_preference_de71004_c_error.py` |

