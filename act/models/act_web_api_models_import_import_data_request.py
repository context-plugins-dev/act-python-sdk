from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_import_resolved_mapping import (
    ActWebApiModelsImportResolvedMapping,
    ActWebApiModelsImportResolvedMappingDict,
)
from .enums.entity_type import EntityTypeOrStr


class ActWebApiModelsImportImportDataRequest(SdkBaseModel):
    mappings: Optional[list[ActWebApiModelsImportResolvedMapping]] = UNSET
    has_headers: Optional[bool] = Field(default=UNSET, alias="hasHeaders")
    content_type: Optional[str] = Field(default=UNSET, alias="contentType")
    entity_type: Optional[EntityTypeOrStr] = Field(default=UNSET, alias="entityType")
    temp_file_path: Optional[str] = Field(default=UNSET, alias="tempFilePath")


class ActWebApiModelsImportImportDataRequestDict(TypedDict):
    mappings: NotRequired[list[ActWebApiModelsImportResolvedMappingDict]]
    has_headers: NotRequired[bool]
    content_type: NotRequired[str]
    entity_type: NotRequired[EntityTypeOrStr]
    temp_file_path: NotRequired[str]
