from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsTasksClearAlarmsRequest(SdkBaseModel):
    """Request model for the bulk clear-alarms operation."""

    ids: Optional[list[str]] = UNSET
    """IDs of the alarms to clear. Accepts either the 44-character composite format
                (activityId + MMddyyyy, as returned by the alarms endpoint) or a plain 36-character
                GUID (activityId only). When a GUID-only ID is provided, all occurrences of that
                activity within the configured search range are cleared."""


class ActWebApiModelsTasksClearAlarmsRequestDict(TypedDict):
    ids: NotRequired[list[str]]
