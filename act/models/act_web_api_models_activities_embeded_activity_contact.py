from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsActivitiesEmbededActivityContact(SdkBaseModel):
    id: Optional[str] = UNSET
    """A unique identifier that represents the attendee."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """The name of the attendee."""

    email_address: Optional[str] = Field(default=UNSET, alias="emailAddress")
    """The name of the attendee."""

    is_invited: Optional[bool] = Field(default=UNSET, alias="isInvited")
    """The name of the attendee."""


class ActWebApiModelsActivitiesEmbededActivityContactDict(TypedDict):
    id: NotRequired[str]
    display_name: NotRequired[str]
    email_address: NotRequired[str]
    is_invited: NotRequired[bool]
