from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiControllersAnalyticsPipeline(SdkBaseModel):
    start: Optional[RFC3339DateTime] = UNSET
    end: Optional[RFC3339DateTime] = UNSET
    date_type: Optional[int] = Field(default=UNSET, alias="dateType")
    value_type: Optional[int] = Field(default=UNSET, alias="valueType")
    probability_value: Optional[int] = Field(default=UNSET, alias="probabilityValue")
    probability_operation: Optional[str] = Field(default=UNSET, alias="probabilityOperation")
    amount_value: Optional[float] = Field(default=UNSET, alias="amountValue")
    amount_operation: Optional[str] = Field(default=UNSET, alias="amountOperation")
    omit_private: Optional[bool] = Field(default=UNSET, alias="omitPrivate")
    type_ids: Optional[list[str]] = Field(default=UNSET, alias="typeIds")
    user_ids: Optional[list[str]] = Field(default=UNSET, alias="userIds")
    stage_ids: Optional[list[str]] = Field(default=UNSET, alias="stageIds")
    pick_list_item_ids: Optional[list[str]] = Field(default=UNSET, alias="pickListItemIds")
    statuses: Optional[list[str]] = UNSET


class ActWebApiControllersAnalyticsPipelineDict(TypedDict):
    start: NotRequired[RFC3339DateTime]
    end: NotRequired[RFC3339DateTime]
    date_type: NotRequired[int]
    value_type: NotRequired[int]
    probability_value: NotRequired[int]
    probability_operation: NotRequired[str]
    amount_value: NotRequired[float]
    amount_operation: NotRequired[str]
    omit_private: NotRequired[bool]
    type_ids: NotRequired[list[str]]
    user_ids: NotRequired[list[str]]
    stage_ids: NotRequired[list[str]]
    pick_list_item_ids: NotRequired[list[str]]
    statuses: NotRequired[list[str]]
