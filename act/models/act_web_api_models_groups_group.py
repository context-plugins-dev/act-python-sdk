from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .act_web_api_models_address1_act_web_api_groups_api import (
    ActWebApiModelsAddress1ActWebApiGroupsApi,
    ActWebApiModelsAddress1ActWebApiGroupsApiDict,
)


class ActWebApiModelsGroupsGroup(SdkBaseModel):
    """Represents a group of ACT! entities."""

    id: Optional[str] = UNSET
    """The unique identifier (id) for a group."""

    name: Optional[str] = UNSET
    """The name of the group."""

    description: Optional[str] = UNSET
    """A brief written respresentation of a group."""

    contacts: Optional[int] = UNSET
    """Get the total number of contacts within the group.
                Contacts is nullable and hide it if the value is null"""

    parent_id: Optional[str] = Field(default=UNSET, alias="parentID")
    """The group's parent entity."""

    has_subgroups: Optional[bool] = Field(default=UNSET, alias="hasSubgroups")
    """This readonly property indicates that this group has sub groups."""

    hierarchy_level: Optional[int] = Field(default=UNSET, alias="hierarchyLevel")
    """The level this group appears in its hierarchy."""

    is_private: Optional[bool] = Field(default=UNSET, alias="isPrivate")
    """Indicates elevated security that only the creator/owner has access to this company."""

    acl: Optional[str] = UNSET
    """Access Levels"""

    import_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="importDate")
    """This readonly property displays the date that the opportunity was imported into the system."""

    address: Optional[ActWebApiModelsAddress1ActWebApiGroupsApi] = UNSET
    """The group address."""

    record_manager_id: Optional[str] = Field(default=UNSET, alias="recordManagerID")
    """The record manager."""

    custom_fields: Optional[dict[str, Any]] = Field(default=UNSET, alias="customFields")
    created: Optional[RFC3339DateTime] = UNSET
    edited: Optional[RFC3339DateTime] = UNSET
    edited_by: Optional[str] = Field(default=UNSET, alias="editedBy")
    record_manager: Optional[str] = Field(default=UNSET, alias="recordManager")


class ActWebApiModelsGroupsGroupDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    description: NotRequired[str]
    contacts: NotRequired[int]
    parent_id: NotRequired[str]
    has_subgroups: NotRequired[bool]
    hierarchy_level: NotRequired[int]
    is_private: NotRequired[bool]
    acl: NotRequired[str]
    import_date: NotRequired[RFC3339DateTime]
    address: NotRequired[ActWebApiModelsAddress1ActWebApiGroupsApiDict]
    record_manager_id: NotRequired[str]
    custom_fields: NotRequired[dict[str, Any]]
    created: NotRequired[RFC3339DateTime]
    edited: NotRequired[RFC3339DateTime]
    edited_by: NotRequired[str]
    record_manager: NotRequired[str]
