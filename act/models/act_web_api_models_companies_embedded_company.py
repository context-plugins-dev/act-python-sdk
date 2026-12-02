from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsCompaniesEmbeddedCompany(SdkBaseModel):
    """A company entity that displayed as a sub-child to a parent entity."""

    id: Optional[str] = UNSET
    """Gets a unique identifier (id) for a given company."""

    name: Optional[str] = UNSET
    """Gets the name of the company."""


class ActWebApiModelsCompaniesEmbeddedCompanyDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
