from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.clearing_tasks import ClearingTasksOrStr


class ActWebApiModelsPreferencesTaskPreferences(SdkBaseModel):
    """Activity preferences model."""

    clearing_tasks: Optional[ClearingTasksOrStr] = Field(default=UNSET, alias="clearingTasks")
    """When clearing tasks."""

    task_conflict_checking: Optional[bool] = Field(default=UNSET, alias="taskConflictChecking")
    """Activity conflict checking."""

    make_new_task_public: Optional[bool] = Field(default=UNSET, alias="makeNewTaskPublic")
    """Make new activity public."""

    scheduling_separate_tasks: Optional[bool] = Field(default=UNSET, alias="schedulingSeparateTasks")
    """Schedule separate activities."""

    schedule_task_for_new_contact: Optional[bool] = Field(default=UNSET, alias="scheduleTaskForNewContact")
    """Prompt to schedule an task for new contact."""


class ActWebApiModelsPreferencesTaskPreferencesDict(TypedDict):
    clearing_tasks: NotRequired[ClearingTasksOrStr]
    task_conflict_checking: NotRequired[bool]
    make_new_task_public: NotRequired[bool]
    scheduling_separate_tasks: NotRequired[bool]
    schedule_task_for_new_contact: NotRequired[bool]
