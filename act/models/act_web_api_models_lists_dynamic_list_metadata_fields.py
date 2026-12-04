from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_lists_dynamic_list_dropdown_act_web_api_models_lists_dynamic_list_metadata_fields import (
    ActWebApiModelsListsDynamicListDropdownActWebApiModelsListsDynamicListMetadataFields,
    ActWebApiModelsListsDynamicListDropdownActWebApiModelsListsDynamicListMetadataFieldsDict,
)
from .enums.data_type import DataTypeOrStr


class ActWebApiModelsListsDynamicListMetadataFields(SdkBaseModel):
    name: Optional[str] = UNSET
    """Readable name of the field."""

    table: Optional[str] = UNSET
    """The table/view where the data was found."""

    column: Optional[str] = UNSET
    """The name of the column"""

    data_type: Optional[DataTypeOrStr] = Field(default=UNSET, alias="dataType")
    """The criteria value will be represented by this datatype."""

    list_: Optional[ActWebApiModelsListsDynamicListDropdownActWebApiModelsListsDynamicListMetadataFields] = Field(
        default=UNSET, alias="list"
    )
    """The dropdown list that is assigned to the column."""


class ActWebApiModelsListsDynamicListMetadataFieldsDict(TypedDict):
    name: NotRequired[str]
    table: NotRequired[str]
    column: NotRequired[str]
    data_type: NotRequired[DataTypeOrStr]
    list_: NotRequired[ActWebApiModelsListsDynamicListDropdownActWebApiModelsListsDynamicListMetadataFieldsDict]
