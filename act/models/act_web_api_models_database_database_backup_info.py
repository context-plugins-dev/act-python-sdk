from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsDatabaseDatabaseBackupInfo(SdkBaseModel):
    file_name: Optional[str] = Field(default=UNSET, alias="fileName")
    submitted: Optional[str] = UNSET
    created: Optional[str] = UNSET
    is_uploaded: Optional[bool] = Field(default=UNSET, alias="isUploaded")
    message: Optional[str] = UNSET


class ActWebApiModelsDatabaseDatabaseBackupInfoDict(TypedDict):
    file_name: NotRequired[str]
    submitted: NotRequired[str]
    created: NotRequired[str]
    is_uploaded: NotRequired[bool]
    message: NotRequired[str]
