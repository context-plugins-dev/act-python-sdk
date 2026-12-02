from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsMetaDataPicklistsDropDownPickListItem(SdkBaseModel):
    """Represents a value item for a PickList object."""

    id: Optional[str] = UNSET
    """Gets the unique identifier of the PickListItem object."""

    value: Optional[str] = UNSET
    """Gets or sets the value of the PickListItem object."""

    description: Optional[str] = UNSET
    """Gets the description of the picklist item."""


class ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict(TypedDict):
    id: NotRequired[str]
    value: NotRequired[str]
    description: NotRequired[str]
