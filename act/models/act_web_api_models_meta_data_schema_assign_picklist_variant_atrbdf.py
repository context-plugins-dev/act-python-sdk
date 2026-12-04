from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdf(SdkBaseModel):
    """Provides a drop-down list of the items avaiable for this column"""

    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    is_limit_to_list: bool = Field(alias="isLimitToList")
    is_multi_select: bool = Field(alias="isMultiSelect")
    is_type_ahead: bool = Field(alias="isTypeAhead")
    show_description: bool = Field(alias="showDescription")


class ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdfDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    is_limit_to_list: bool
    is_multi_select: bool
    is_type_ahead: bool
    show_description: bool
