from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_tasks_clear_result_type import (
    ActWebApiModelsTasksClearResultType,
    ActWebApiModelsTasksClearResultTypeDict,
)
from .act_web_api_models_tasks_clear_task_history import (
    ActWebApiModelsTasksClearTaskHistory,
    ActWebApiModelsTasksClearTaskHistoryDict,
)


class ActWebApiModelsTasksTaskClearRequest(SdkBaseModel):
    """Creates a history when clearing an activity"""

    result: Optional[ActWebApiModelsTasksClearResultType] = UNSET
    history: Optional[ActWebApiModelsTasksClearTaskHistory] = UNSET
    """Creates a history when clearing an activity"""


class ActWebApiModelsTasksTaskClearRequestDict(TypedDict):
    result: NotRequired[ActWebApiModelsTasksClearResultTypeDict]
    history: NotRequired[ActWebApiModelsTasksClearTaskHistoryDict]
