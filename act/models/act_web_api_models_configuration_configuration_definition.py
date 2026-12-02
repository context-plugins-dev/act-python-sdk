from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsConfigurationConfigurationDefinition(SdkBaseModel):
    """This class defines a generic view definitions."""

    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """The unique identifier (id) for the user."""

    definition: Optional[str] = UNSET
    """The configuration schema definitions file (XML|Json)"""


class ActWebApiModelsConfigurationConfigurationDefinitionDict(TypedDict):
    user_id: NotRequired[str]
    definition: NotRequired[str]
