from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.clear_type import ClearTypeOrStr


class ActWebApiModelsTaskTypesTaskTypesHistoryType(SdkBaseModel):
    id: Optional[int] = UNSET
    name: Optional[str] = UNSET
    """Gets the name of this history type."""

    description: Optional[str] = UNSET
    """Gets brief description of this history type."""

    clear_type: Optional[ClearTypeOrStr] = Field(default=UNSET, alias="clearType")
    is_default: Optional[bool] = Field(default=UNSET, alias="isDefault")
    """Indicates that this history type is default."""


class ActWebApiModelsTaskTypesTaskTypesHistoryTypeDict(TypedDict):
    id: NotRequired[int]
    name: NotRequired[str]
    description: NotRequired[str]
    clear_type: NotRequired[ClearTypeOrStr]
    is_default: NotRequired[bool]
