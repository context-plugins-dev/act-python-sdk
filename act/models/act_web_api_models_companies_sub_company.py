from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsCompaniesSubCompany(SdkBaseModel):
    """A company is any entity that engages in business."""

    id: Optional[str] = UNSET
    """The unique identifier (id) for this company."""

    name: Optional[str] = UNSET
    """The company's given name."""

    root_parent_id: Optional[str] = Field(default=UNSET, alias="rootParentID")
    """The unique identifier (id) of the parent company."""

    parent_id: Optional[str] = Field(default=UNSET, alias="parentID")
    """The unique identifier (id) of the parent company."""

    has_divisions: Optional[bool] = Field(default=UNSET, alias="hasDivisions")
    """This readonly property indicates that this company has divisions."""

    hierarchy_level: Optional[int] = Field(default=UNSET, alias="hierarchyLevel")
    """The positional level of where this company lays within a company hierarchy."""

    divisions: Optional[list[ActWebApiModelsCompaniesSubCompany]] = UNSET
    """List of divisions (sub-companies) that are associated to this opportunity entity."""


class ActWebApiModelsCompaniesSubCompanyDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    root_parent_id: NotRequired[str]
    parent_id: NotRequired[str]
    has_divisions: NotRequired[bool]
    hierarchy_level: NotRequired[int]
    divisions: NotRequired[list[ActWebApiModelsCompaniesSubCompanyDict]]
