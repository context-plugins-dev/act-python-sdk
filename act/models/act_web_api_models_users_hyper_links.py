from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsUsersHyperLinks(SdkBaseModel):
    """Anchor tags associated with an entity."""

    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    """Name of the anchor link tag"""

    href: Optional[str] = UNSET
    """Specifies the URL of the page the link will redirect to."""


class ActWebApiModelsUsersHyperLinksDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    href: NotRequired[str]
