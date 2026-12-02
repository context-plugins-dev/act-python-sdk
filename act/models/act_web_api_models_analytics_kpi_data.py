from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAnalyticsKpiData(SdkBaseModel):
    label: Optional[str] = UNSET
    value: Optional[float] = UNSET


class ActWebApiModelsAnalyticsKpiDataDict(TypedDict):
    label: NotRequired[str]
    value: NotRequired[float]
