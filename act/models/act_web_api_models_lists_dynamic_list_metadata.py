from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_lists_dynamic_list_metadata_fields import (
    ActWebApiModelsListsDynamicListMetadataFields,
    ActWebApiModelsListsDynamicListMetadataFieldsDict,
)


class ActWebApiModelsListsDynamicListMetadata(SdkBaseModel):
    name: Optional[str] = UNSET
    type_: Optional[str] = Field(default=UNSET, alias="type")
    fields: Optional[list[ActWebApiModelsListsDynamicListMetadataFields]] = UNSET
    """The defines all the fields that can be used to build a dynamic list."""


class ActWebApiModelsListsDynamicListMetadataDict(TypedDict):
    name: NotRequired[str]
    type_: NotRequired[str]
    fields: NotRequired[list[ActWebApiModelsListsDynamicListMetadataFieldsDict]]
