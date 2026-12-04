from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsListsDynamicListDropdownActWebApiModelsListsDynamicListMetadataFields(SdkBaseModel):
    """The dropdown list that is assigned to the column."""

    name: Optional[str] = UNSET
    """The name of the dropdown list."""

    is_editable: Optional[bool] = Field(default=UNSET, alias="isEditable")
    """If values can be added outside of what is defined in the list."""

    items: Optional[list[str]] = UNSET
    """The value items of the dropdown list."""


class ActWebApiModelsListsDynamicListDropdownActWebApiModelsListsDynamicListMetadataFieldsDict(TypedDict):
    name: NotRequired[str]
    is_editable: NotRequired[bool]
    items: NotRequired[list[str]]
