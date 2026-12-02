from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsUtilitiesLicenseInfo(SdkBaseModel):
    """Registered license information"""

    serial_number: Optional[str] = Field(default=UNSET, alias="serialNumber")
    """The registered Act! license serial number"""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The licensing option selected for this serial number (Subscription or Perpetual)"""

    user_licenses: Optional[int] = Field(default=UNSET, alias="userLicenses")
    """The number of user seats available for this serial number"""


class ActWebApiModelsUtilitiesLicenseInfoDict(TypedDict):
    serial_number: NotRequired[str]
    type_: NotRequired[str]
    user_licenses: NotRequired[int]
