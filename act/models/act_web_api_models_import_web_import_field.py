from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsImportWebImportField(SdkBaseModel):
    name: Optional[str] = UNSET
    """Field name"""

    display: Optional[str] = UNSET
    """Display name"""


class ActWebApiModelsImportWebImportFieldDict(TypedDict):
    name: NotRequired[str]
    display: NotRequired[str]
