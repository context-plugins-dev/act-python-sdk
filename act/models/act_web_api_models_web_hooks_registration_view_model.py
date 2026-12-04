from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.monitor_act_web_api_models_web_hooks_registration_view_model import (
    MonitorActWebApiModelsWebHooksRegistrationViewModelOrStr,
)
from .enums.trigger_event_act_web_api_models_web_hooks_registration_view_model import (
    TriggerEventActWebApiModelsWebHooksRegistrationViewModelOrStr,
)


class ActWebApiModelsWebHooksRegistrationViewModel(SdkBaseModel):
    """Provides information about the registered webhook."""

    id: Optional[str] = UNSET
    """The unique identifier (id) for this webhook."""

    name: Optional[str] = UNSET
    """Gets the name of the webhook."""

    monitor: Optional[MonitorActWebApiModelsWebHooksRegistrationViewModelOrStr] = UNSET
    """The entity that the webhook will monitor and raise events for."""

    trigger_event: Optional[TriggerEventActWebApiModelsWebHooksRegistrationViewModelOrStr] = Field(
        default=UNSET, alias="triggerEvent"
    )
    """The action that will trigger the webhook."""

    monitor_name: Optional[str] = Field(default=UNSET, alias="monitorName")
    """The entity name that the webhook will monitor and raise events for."""

    query_option: Optional[str] = Field(default=UNSET, alias="queryOption")
    """This defines a composite OData query options that can be used to perform query composition. Currently this only
    supports $filter, $orderby, $top, $skip, and $count"""

    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    """The unique identifier (id) for the user that this webhooks is registered."""

    username: Optional[str] = UNSET
    """The username that this webhook will broadcast triggered events."""

    database: Optional[str] = UNSET
    """The database name where the webhook is monitoring for activity."""

    server: Optional[str] = UNSET
    """The database server name where the webhook is monitoring for activity."""

    authority: Optional[str] = UNSET
    """The address of the authentication server issuing the token."""

    resource_url: Optional[str] = Field(default=UNSET, alias="resourceUrl")
    """The resource URL that the webhook will monitor."""

    callback_url: Optional[str] = Field(default=UNSET, alias="callbackUrl")
    """The callback url that the webhook will send the response."""

    callback_id: Optional[str] = Field(default=UNSET, alias="callbackId")
    """Client defined unique identifier (id) for this webhook."""

    created: Optional[RFC3339DateTime] = UNSET
    """The date that the webhook was created."""

    edited: Optional[RFC3339DateTime] = UNSET
    """The date that the webhook was modified."""

    suspended: Optional[RFC3339DateTime] = UNSET
    """The date that the webhook was suspended."""

    failed_attempts: Optional[int] = Field(default=UNSET, alias="failedAttempts")
    """The number of failed attempts that has occured."""

    failed_restarts: Optional[int] = Field(default=UNSET, alias="failedRestarts")
    """The number of failed restarts that have occured after registration has been suspended."""

    last_notification_sent: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastNotificationSent")
    """The date of the last notification sent."""

    description: Optional[str] = UNSET
    """A brief description of why this webhook is being created."""


class ActWebApiModelsWebHooksRegistrationViewModelDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    monitor: NotRequired[MonitorActWebApiModelsWebHooksRegistrationViewModelOrStr]
    trigger_event: NotRequired[TriggerEventActWebApiModelsWebHooksRegistrationViewModelOrStr]
    monitor_name: NotRequired[str]
    query_option: NotRequired[str]
    user_id: NotRequired[str]
    username: NotRequired[str]
    database: NotRequired[str]
    server: NotRequired[str]
    authority: NotRequired[str]
    resource_url: NotRequired[str]
    callback_url: NotRequired[str]
    callback_id: NotRequired[str]
    created: NotRequired[RFC3339DateTime]
    edited: NotRequired[RFC3339DateTime]
    suspended: NotRequired[RFC3339DateTime]
    failed_attempts: NotRequired[int]
    failed_restarts: NotRequired[int]
    last_notification_sent: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
