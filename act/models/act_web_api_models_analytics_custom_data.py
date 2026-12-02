from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAnalyticsCustomData(SdkBaseModel):
    label: Optional[str] = UNSET
    value: Optional[float] = UNSET
    numberic_format: Optional[str] = Field(default=UNSET, alias="numbericFormat")


class ActWebApiModelsAnalyticsCustomDataDict(TypedDict):
    label: NotRequired[str]
    value: NotRequired[float]
    numberic_format: NotRequired[str]
