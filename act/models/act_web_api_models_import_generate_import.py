from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsImportGenerateImport(SdkBaseModel):
    id: Optional[str] = UNSET
    pre_signed_url: Optional[str] = Field(default=UNSET, alias="preSignedUrl")


class ActWebApiModelsImportGenerateImportDict(TypedDict):
    id: NotRequired[str]
    pre_signed_url: NotRequired[str]
