from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsImportMappingDataRequest(SdkBaseModel):
    headers: Optional[list[str]] = UNSET
    """Array of headers to map with fields"""


class ActWebApiModelsImportMappingDataRequestDict(TypedDict):
    headers: NotRequired[list[str]]
