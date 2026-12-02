from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsUsersPermission(SdkBaseModel):
    id: Optional[str] = UNSET
    """The unique identitifer for a permission"""

    alias: Optional[str] = UNSET
    """The display name of a feature."""


class ActWebApiModelsUsersPermissionDict(TypedDict):
    id: NotRequired[str]
    alias: NotRequired[str]
