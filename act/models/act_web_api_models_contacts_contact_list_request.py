from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsContactsContactListRequest(SdkBaseModel):
    """Assign contacts request model."""

    contacts: Optional[list[str]] = UNSET
    """List of contact identifiers."""


class ActWebApiModelsContactsContactListRequestDict(TypedDict):
    contacts: NotRequired[list[str]]
