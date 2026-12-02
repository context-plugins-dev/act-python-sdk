from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsMetaDataSchemaNewCustomTable(SdkBaseModel):
    """Definition for creating a new custom table (custom entity)."""

    name: str
    """The technical name of the custom table. Becomes the physical table CUST_&lt;NAME&gt; and primary key
    &lt;NAME&gt;ID
                (normalized to upper case). Letters, digits, and underscores only; must begin with a letter or
                underscore.
                Maximum 27 characters (the framework prepends a 5-character "CUST_" prefix)."""

    display_name: str = Field(alias="displayName")
    """The user-facing display name of the custom table (the APC tab label). Stored verbatim. Maximum 32 characters."""

    description: Optional[str] = UNSET
    """An optional description of the custom table. Maximum 128 characters."""

    is_define_field: Optional[bool] = Field(default=UNSET, alias="isDefineField")
    """Indicates whether the custom table is visible in the Define Fields UI."""

    parent_entities: Optional[list[str]] = Field(default=UNSET, alias="parentEntities")
    """Optional parent entities to link this custom table to: Contacts, Groups, Companies, Opportunities.
                When empty, a standalone top-level custom table is created; otherwise a sub-entity is created with a
                many-to-many junction table to each named parent."""


class ActWebApiModelsMetaDataSchemaNewCustomTableDict(TypedDict):
    name: str
    display_name: str
    description: NotRequired[str]
    is_define_field: NotRequired[bool]
    parent_entities: NotRequired[list[str]]
