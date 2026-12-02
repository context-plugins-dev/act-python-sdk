from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsMetaDataTypeCodesEnumTypes(SdkBaseModel):
    name: Optional[str] = UNSET
    value: Optional[int] = UNSET


class ActWebApiModelsMetaDataTypeCodesEnumTypesDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[int]
