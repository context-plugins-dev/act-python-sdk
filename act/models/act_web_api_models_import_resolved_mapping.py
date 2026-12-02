from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_import_web_import_field import (
    ActWebApiModelsImportWebImportField,
    ActWebApiModelsImportWebImportFieldDict,
)


class ActWebApiModelsImportResolvedMapping(SdkBaseModel):
    source_field: Optional[ActWebApiModelsImportWebImportField] = Field(default=UNSET, alias="sourceField")
    target_field: Optional[ActWebApiModelsImportWebImportField] = Field(default=UNSET, alias="targetField")


class ActWebApiModelsImportResolvedMappingDict(TypedDict):
    source_field: NotRequired[ActWebApiModelsImportWebImportFieldDict]
    target_field: NotRequired[ActWebApiModelsImportWebImportFieldDict]
