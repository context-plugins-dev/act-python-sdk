from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsContactsEmbeddedContact(SdkBaseModel):
    id: Optional[str] = UNSET
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    company: Optional[str] = UNSET
    """AS-1763 - API: Expose Opportunity Company name for use in Companion, removed [JsonIgnore]"""

    is_invited: Optional[bool] = Field(default=UNSET, alias="isInvited")
    """Invited contact flag"""


class ActWebApiModelsContactsEmbeddedContactDict(TypedDict):
    id: NotRequired[str]
    display_name: NotRequired[str]
    company: NotRequired[str]
    is_invited: NotRequired[bool]
