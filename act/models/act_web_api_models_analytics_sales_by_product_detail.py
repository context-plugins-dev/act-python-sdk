from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsAnalyticsSalesByProductDetail(SdkBaseModel):
    opp_name: Optional[str] = Field(default=UNSET, alias="oppName")
    product_name: Optional[str] = Field(default=UNSET, alias="productName")
    product_value: Optional[float] = Field(default=UNSET, alias="productValue")
    closed_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="closedDate")


class ActWebApiModelsAnalyticsSalesByProductDetailDict(TypedDict):
    opp_name: NotRequired[str]
    product_name: NotRequired[str]
    product_value: NotRequired[float]
    closed_date: NotRequired[RFC3339DateTime]
