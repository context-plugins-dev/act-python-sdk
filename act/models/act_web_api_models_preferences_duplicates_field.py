from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsPreferencesDuplicatesField(SdkBaseModel):
    """Allowed for index field info."""

    column_name: Optional[str] = Field(default=UNSET, alias="columnName")
    """Field column name"""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """Field display name"""


class ActWebApiModelsPreferencesDuplicatesFieldDict(TypedDict):
    column_name: NotRequired[str]
    display_name: NotRequired[str]
