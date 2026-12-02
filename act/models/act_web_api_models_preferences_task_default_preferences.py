from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_preferences_task_type_drop_down_field_preferences import (
    ActWebApiModelsPreferencesTaskTypeDropDownFieldPreferences,
    ActWebApiModelsPreferencesTaskTypeDropDownFieldPreferencesDict,
)


class ActWebApiModelsPreferencesTaskDefaultPreferences(SdkBaseModel):
    priority: Optional[int] = UNSET
    """Tasks type priority."""

    reminder: Optional[int] = UNSET
    """The number of minutes before the tasks starts."""

    duration: Optional[int] = UNSET
    """The number of minutes which the task with exists or lasts."""

    is_all_day_event: Optional[bool] = Field(default=UNSET, alias="isAllDayEvent")
    """All day event."""

    auto_rollover: Optional[bool] = Field(default=UNSET, alias="autoRollover")
    """Allow auto roll over to today."""

    color: Optional[str] = UNSET
    """Calendar hex color for a given task type [Green = #00b19e, Orange = #fe5000, Purple = #566bee, Plum = #9d04b8,
    Blue = #03b3ff, Yellow = #e5cd48, Raspberry = #be2951, Emerald = #26906f, DarkBlue = #008cc5, Grape = #263690] |
    <b>GET: api/preferences/task-types/color-palette</b>."""

    task_drop_down_fields: Optional[list[ActWebApiModelsPreferencesTaskTypeDropDownFieldPreferences]] = Field(
        default=UNSET, alias="taskDropDownFields"
    )


class ActWebApiModelsPreferencesTaskDefaultPreferencesDict(TypedDict):
    priority: NotRequired[int]
    reminder: NotRequired[int]
    duration: NotRequired[int]
    is_all_day_event: NotRequired[bool]
    auto_rollover: NotRequired[bool]
    color: NotRequired[str]
    task_drop_down_fields: NotRequired[list[ActWebApiModelsPreferencesTaskTypeDropDownFieldPreferencesDict]]
