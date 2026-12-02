from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsAnalyticsCloseReasonDetails(SdkBaseModel):
    opp_id: Optional[str] = Field(default=UNSET, alias="oppId")
    opp_name: Optional[str] = Field(default=UNSET, alias="oppName")
    status: Optional[str] = UNSET
    close_reason: Optional[str] = Field(default=UNSET, alias="closeReason")
    actual_value: Optional[float] = Field(default=UNSET, alias="actualValue")
    actual_close_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="actualCloseDate")


class ActWebApiModelsAnalyticsCloseReasonDetailsDict(TypedDict):
    opp_id: NotRequired[str]
    opp_name: NotRequired[str]
    status: NotRequired[str]
    close_reason: NotRequired[str]
    actual_value: NotRequired[float]
    actual_close_date: NotRequired[RFC3339DateTime]
