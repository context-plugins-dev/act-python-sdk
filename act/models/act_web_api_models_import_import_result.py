from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActWebApiModelsImportImportResult(SdkBaseModel):
    """Result of contacts import"""

    is_ready: Optional[bool] = Field(default=UNSET, alias="isReady")
    """Define if import completed"""

    success: Optional[bool] = UNSET
    """Define if import was successful"""

    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    """Error message if import went wrong"""

    success_count: Optional[int] = Field(default=UNSET, alias="successCount")
    """Count of successfully added/merged records"""

    failed_count: Optional[int] = Field(default=UNSET, alias="failedCount")
    """Count of failed records"""

    failed_errors: Optional[list[str]] = Field(default=UNSET, alias="failedErrors")


class ActWebApiModelsImportImportResultDict(TypedDict):
    is_ready: NotRequired[bool]
    success: NotRequired[bool]
    error_message: NotRequired[str]
    success_count: NotRequired[int]
    failed_count: NotRequired[int]
    failed_errors: NotRequired[list[str]]
