from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .act_web_api_models_meta_data_picklists_column_bindings import (
    ActWebApiModelsMetaDataPicklistsColumnBindings,
    ActWebApiModelsMetaDataPicklistsColumnBindingsDict,
)


class ActWebApiModelsMetaDataPicklistsPickList(SdkBaseModel):
    """Represents a typed list of custom values in the application database."""

    id: Optional[str] = UNSET
    """Gets the unique identifier of the PickList object."""

    name: Optional[str] = UNSET
    """Gets or sets the name of the PickList."""

    record_type: Optional[str] = Field(default=UNSET, alias="recordType")
    description: Optional[str] = UNSET
    """Gets or sets the description of the PickList."""

    created: Optional[RFC3339DateTime] = UNSET
    """Gets the creation date of the PickList object."""

    edited: Optional[RFC3339DateTime] = UNSET
    """Gets the edit date of the PickList object."""

    fields: Optional[list[ActWebApiModelsMetaDataPicklistsColumnBindings]] = UNSET


class ActWebApiModelsMetaDataPicklistsPickListDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    record_type: NotRequired[str]
    description: NotRequired[str]
    created: NotRequired[RFC3339DateTime]
    edited: NotRequired[RFC3339DateTime]
    fields: NotRequired[list[ActWebApiModelsMetaDataPicklistsColumnBindingsDict]]
