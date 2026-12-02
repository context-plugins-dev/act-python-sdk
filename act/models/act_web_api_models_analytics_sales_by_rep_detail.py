from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsAnalyticsSalesByRepDetail(SdkBaseModel):
    opp_name: Optional[str] = Field(default=UNSET, alias="oppName")
    rep_name: Optional[str] = Field(default=UNSET, alias="repName")
    opp_value: Optional[float] = Field(default=UNSET, alias="oppValue")
    closed_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="closedDate")


class ActWebApiModelsAnalyticsSalesByRepDetailDict(TypedDict):
    opp_name: NotRequired[str]
    rep_name: NotRequired[str]
    opp_value: NotRequired[float]
    closed_date: NotRequired[RFC3339DateTime]
