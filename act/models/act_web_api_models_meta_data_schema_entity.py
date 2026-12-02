from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsMetaDataSchemaEntity(SdkBaseModel):
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    is_custom: Optional[bool] = Field(default=UNSET, alias="isCustom")
    record_type: Optional[str] = Field(default=UNSET, alias="recordType")
    parents: Optional[str] = UNSET
    create_user_id: Optional[str] = Field(default=UNSET, alias="createUserID")
    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createDate")


class ActWebApiModelsMetaDataSchemaEntityDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    display_name: NotRequired[str]
    is_custom: NotRequired[bool]
    record_type: NotRequired[str]
    parents: NotRequired[str]
    create_user_id: NotRequired[str]
    create_date: NotRequired[RFC3339DateTime]
