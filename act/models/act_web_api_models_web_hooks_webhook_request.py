from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.monitor import MonitorOrStr
from .enums.trigger_event import TriggerEventOrStr


class ActWebApiModelsWebHooksWebhookRequest(SdkBaseModel):
    """WebhookRequest URL parameters"""

    monitor: Optional[MonitorOrStr] = UNSET
    """The entity the webhook will monitor."""

    trigger_event: Optional[TriggerEventOrStr] = Field(default=UNSET, alias="triggerEvent")
    """WebhookRequest action on the monitored table."""

    monitor_name: Optional[str] = Field(default=UNSET, alias="monitorName")
    """The entity name the webhook will monitor (only need to set for custom tables."""

    query_option: Optional[str] = Field(default=UNSET, alias="queryOption")
    """This defines a composite OData query options that can be used to perform query composition. Currently this only
    supports $filter, $orderby, $top, $skip, and $count"""

    callback_url: Optional[str] = Field(default=UNSET, alias="callbackUrl")
    """The callback url that the webhook will send the response."""

    callback_id: Optional[str] = Field(default=UNSET, alias="callbackId")
    """Client defined unique identifier (id) for this webhook."""

    callback_token: Optional[str] = Field(default=UNSET, alias="callbackToken")
    """The callback client secret."""

    cert_hash_string: Optional[str] = Field(default=UNSET, alias="certHashString")
    """The SHA1 hash value for the X.509v3 certificate as a hexadecimal string to verify https calls to callback URL."""

    description: Optional[str] = UNSET
    """A brief description of why this webhook is being created."""


class ActWebApiModelsWebHooksWebhookRequestDict(TypedDict):
    monitor: NotRequired[MonitorOrStr]
    trigger_event: NotRequired[TriggerEventOrStr]
    monitor_name: NotRequired[str]
    query_option: NotRequired[str]
    callback_url: NotRequired[str]
    callback_id: NotRequired[str]
    callback_token: NotRequired[str]
    cert_hash_string: NotRequired[str]
    description: NotRequired[str]
