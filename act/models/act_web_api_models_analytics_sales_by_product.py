from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsAnalyticsSalesByProduct(SdkBaseModel):
    product_id: Optional[str] = Field(default=UNSET, alias="productId")
    product_name: Optional[str] = Field(default=UNSET, alias="productName")
    revenue: Optional[float] = UNSET
    percent: Optional[int] = UNSET


class ActWebApiModelsAnalyticsSalesByProductDict(TypedDict):
    product_id: NotRequired[str]
    product_name: NotRequired[str]
    revenue: NotRequired[float]
    percent: NotRequired[int]
