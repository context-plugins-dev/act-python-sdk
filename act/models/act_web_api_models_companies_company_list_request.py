from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsCompaniesCompanyListRequest(SdkBaseModel):
    """Assign contacts request model."""

    companies: Optional[list[str]] = UNSET
    """List of contact identifiers."""


class ActWebApiModelsCompaniesCompanyListRequestDict(TypedDict):
    companies: NotRequired[list[str]]
