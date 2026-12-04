from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsUsersPreference(SdkBaseModel):
    """User preferences."""

    id: Optional[str] = UNSET
    """A base64 representation of the unique identifier (name)."""

    name: Optional[str] = UNSET
    """A unique identifier (key) for this preference."""

    value: Optional[dict[str, Any]] = UNSET
    """The preference setting."""

    is_admin: Optional[bool] = Field(default=UNSET, alias="isAdmin")


class ActWebApiModelsUsersPreferenceDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    value: NotRequired[dict[str, Any]]
    is_admin: NotRequired[bool]
