from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.entity import EntityOrStr


class ActWebApiModelsSupplementalFilesLayout(SdkBaseModel):
    entity: Optional[EntityOrStr] = UNSET
    """The record type is the entity (Company, Contact, Group, Opportunity) that the layout definition represents."""

    file_name: Optional[str] = Field(default=UNSET, alias="fileName")
    """The name of the layout file."""

    is_default: Optional[bool] = Field(default=UNSET, alias="isDefault")
    """The default layout."""

    last_edit: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastEdit")
    """The date and time of the last modification."""


class ActWebApiModelsSupplementalFilesLayoutDict(TypedDict):
    entity: NotRequired[EntityOrStr]
    file_name: NotRequired[str]
    is_default: NotRequired[bool]
    last_edit: NotRequired[RFC3339DateTime]
