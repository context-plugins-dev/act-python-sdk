from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsMetaDataTypeCodesHistoryType(SdkBaseModel):
    id: Optional[int] = UNSET
    name: Optional[str] = UNSET
    activity_type_id: Optional[str] = Field(default=UNSET, alias="activityTypeId")
    activity_type_name: Optional[str] = Field(default=UNSET, alias="activityTypeName")
    description: Optional[str] = UNSET
    is_active: Optional[bool] = Field(default=UNSET, alias="isActive")
    is_custom: Optional[bool] = Field(default=UNSET, alias="isCustom")
    is_default: Optional[bool] = Field(default=UNSET, alias="isDefault")
    is_user_recordable: Optional[bool] = Field(default=UNSET, alias="isUserRecordable")


class ActWebApiModelsMetaDataTypeCodesHistoryTypeDict(TypedDict):
    id: NotRequired[int]
    name: NotRequired[str]
    activity_type_id: NotRequired[str]
    activity_type_name: NotRequired[str]
    description: NotRequired[str]
    is_active: NotRequired[bool]
    is_custom: NotRequired[bool]
    is_default: NotRequired[bool]
    is_user_recordable: NotRequired[bool]
