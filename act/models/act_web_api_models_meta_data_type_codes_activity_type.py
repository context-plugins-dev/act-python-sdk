from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsMetaDataTypeCodesActivityType(SdkBaseModel):
    id: Optional[int] = UNSET
    name: Optional[str] = UNSET
    description: Optional[str] = UNSET
    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    is_custom: Optional[bool] = Field(default=UNSET, alias="isCustom")
    activity_type_guid: Optional[str] = Field(default=UNSET, alias="activityTypeGuid")


class ActWebApiModelsMetaDataTypeCodesActivityTypeDict(TypedDict):
    id: NotRequired[int]
    name: NotRequired[str]
    description: NotRequired[str]
    is_active: NotRequired[bool]
    is_custom: NotRequired[bool]
    activity_type_guid: NotRequired[str]
