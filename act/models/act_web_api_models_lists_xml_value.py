from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsListsXmlValue(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    data_item: Optional[str] = Field(default=UNSET, alias="dataItem")


class ActWebApiModelsListsXmlValueDict(TypedDict):
    type_: NotRequired[str]
    data_item: NotRequired[str]
