from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .act_web_api_models_meta_data_picklists_drop_down_pick_list_item import (
    ActWebApiModelsMetaDataPicklistsDropDownPickListItem,
    ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict,
)


class ActWebApiModelsMetaDataPicklistsDropDownList(SdkBaseModel):
    """Represents a typed list of custom values in the application database."""

    id: Optional[str] = UNSET
    """Gets the unique identifier of the PickList object."""

    name: Optional[str] = UNSET
    """Gets or sets the name of the PickList."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Gets or sets the name of the PickList."""

    is_editable: Optional[bool] = Field(default=UNSET, alias="isEditable")
    """Indicates that the drop-down will allow editing."""

    is_auto_insert: Optional[bool] = Field(default=UNSET, alias="isAutoInsert")
    """Indicates that the drop-down will allow multiple item selection."""

    description: Optional[str] = UNSET
    """Gets or sets the description of the PickList."""

    created: Optional[RFC3339DateTime] = UNSET
    """Gets the creation date of the PickList object."""

    edited: Optional[RFC3339DateTime] = UNSET
    """Gets the edit date of the PickList object."""

    items: Optional[list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem]] = UNSET
    """List of drop-down list items that are associated to this drop-down list."""


class ActWebApiModelsMetaDataPicklistsDropDownListDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[str]
    is_editable: NotRequired[bool]
    is_auto_insert: NotRequired[bool]
    description: NotRequired[str]
    created: NotRequired[RFC3339DateTime]
    edited: NotRequired[RFC3339DateTime]
    items: NotRequired[list[ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict]]
