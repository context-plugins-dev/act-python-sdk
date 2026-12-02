from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_import_resolved_mapping import (
    ActWebApiModelsImportResolvedMapping,
    ActWebApiModelsImportResolvedMappingDict,
)
from .act_web_api_models_import_web_import_field import (
    ActWebApiModelsImportWebImportField,
    ActWebApiModelsImportWebImportFieldDict,
)


class ActWebApiModelsImportMappingData(SdkBaseModel):
    target_fields: Optional[list[ActWebApiModelsImportWebImportField]] = Field(default=UNSET, alias="targetFields")
    """List of fields valid for mapping"""

    mappings: Optional[list[ActWebApiModelsImportResolvedMapping]] = UNSET
    """Fields mappings"""

    unique_headers: Optional[bool] = Field(default=UNSET, alias="uniqueHeaders")
    """Define if all headers are unique"""


class ActWebApiModelsImportMappingDataDict(TypedDict):
    target_fields: NotRequired[list[ActWebApiModelsImportWebImportFieldDict]]
    mappings: NotRequired[list[ActWebApiModelsImportResolvedMappingDict]]
    unique_headers: NotRequired[bool]
