from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_meta_data_picklists_drop_down_pick_list_item import (
    ActWebApiModelsMetaDataPicklistsDropDownPickListItem,
    ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict,
)
from .enums.type_act_web_api_metadata_info_api import TypeActWebApiMetadataInfoApiOrStr


class ActWebApiModelsMetaDataPicklistsCreateDropDownList(SdkBaseModel):
    """Represents a typed list of custom values in the application database."""

    name: str
    """Gets or sets the name of the PickList."""

    type_: TypeActWebApiMetadataInfoApiOrStr = Field(alias="type")
    """The picklist data type."""

    description: Optional[str] = UNSET
    """Gets or sets the description of the PickList."""

    is_editable: Optional[bool] = Field(default=UNSET, alias="isEditable")
    """Defines if the picklist is editable."""

    is_auto_insert: Optional[bool] = Field(default=UNSET, alias="isAutoInsert")
    """Defines if the picklist can create new items."""

    items: Optional[list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem]] = UNSET
    """Picklist Items"""


class ActWebApiModelsMetaDataPicklistsCreateDropDownListDict(TypedDict):
    name: str
    type_: TypeActWebApiMetadataInfoApiOrStr
    description: NotRequired[str]
    is_editable: NotRequired[bool]
    is_auto_insert: NotRequired[bool]
    items: NotRequired[list[ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict]]
