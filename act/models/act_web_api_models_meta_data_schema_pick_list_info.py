from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsMetaDataSchemaPickListInfo(SdkBaseModel):
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    description: Optional[str] = UNSET
    is_limit_to_list: Optional[bool] = Field(default=UNSET, alias="isLimitToList")
    is_multi_select: Optional[bool] = Field(default=UNSET, alias="isMultiSelect")
    is_type_ahead: Optional[bool] = Field(default=UNSET, alias="isTypeAhead")
    show_description: Optional[bool] = Field(default=UNSET, alias="showDescription")


class ActWebApiModelsMetaDataSchemaPickListInfoDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    is_limit_to_list: NotRequired[bool]
    is_multi_select: NotRequired[bool]
    is_type_ahead: NotRequired[bool]
    show_description: NotRequired[bool]
