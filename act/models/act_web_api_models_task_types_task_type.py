from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_preferences_task_default_preferences import (
    ActWebApiModelsPreferencesTaskDefaultPreferences,
    ActWebApiModelsPreferencesTaskDefaultPreferencesDict,
)
from .act_web_api_models_task_types_task_types_history_type import (
    ActWebApiModelsTaskTypesTaskTypesHistoryType,
    ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict,
)


class ActWebApiModelsTaskTypesTaskType(SdkBaseModel):
    id: Optional[int] = UNSET
    name: Optional[str] = UNSET
    description: Optional[str] = UNSET
    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    is_custom: Optional[bool] = Field(default=UNSET, alias="isCustom")
    is_deletable: Optional[bool] = Field(default=UNSET, alias="isDeletable")
    """Indicate that the task type can be deleted."""

    task_type_guid: Optional[str] = Field(default=UNSET, alias="taskTypeGuid")
    history_types: Optional[list[ActWebApiModelsTaskTypesTaskTypesHistoryType]] = Field(
        default=UNSET, alias="historyTypes"
    )
    default_preferences: Optional[ActWebApiModelsPreferencesTaskDefaultPreferences] = Field(
        default=UNSET, alias="defaultPreferences"
    )


class ActWebApiModelsTaskTypesTaskTypeDict(TypedDict):
    id: NotRequired[int]
    name: NotRequired[str]
    description: NotRequired[str]
    is_active: NotRequired[bool]
    is_custom: NotRequired[bool]
    is_deletable: NotRequired[bool]
    task_type_guid: NotRequired[str]
    history_types: NotRequired[list[ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict]]
    default_preferences: NotRequired[ActWebApiModelsPreferencesTaskDefaultPreferencesDict]
