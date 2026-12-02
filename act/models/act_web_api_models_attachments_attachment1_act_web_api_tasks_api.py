from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsAttachmentsAttachment1ActWebApiTasksApi(SdkBaseModel):
    """Gets the attachment referenced by this note."""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """Gets presentation name of the attachment."""

    file_extension: Optional[str] = Field(default=UNSET, alias="fileExtension")
    """Gets the extension of the Attachment"""

    file_name: Optional[str] = Field(default=UNSET, alias="fileName")
    """Gets a string representing the directory's full path."""

    file_size: Optional[int] = Field(default=UNSET, alias="fileSize")
    """Gets the size (bytes) of the attachments."""

    file_size_display: Optional[str] = Field(default=UNSET, alias="fileSizeDisplay")
    """Gets the displayable text representation of the attachment"""

    file_type: Optional[str] = Field(default=UNSET, alias="fileType")
    """Gets the registered system file type name of the attachment"""

    last_modified: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastModified")
    """Gets the last modified date of the attachment"""

    personal: Optional[bool] = UNSET
    """Indicates whether the attachment is bound for the personal suppplemental files or the workgroup supplemental
    files."""


class ActWebApiModelsAttachmentsAttachment1ActWebApiTasksApiDict(TypedDict):
    display_name: NotRequired[str]
    file_extension: NotRequired[str]
    file_name: NotRequired[str]
    file_size: NotRequired[int]
    file_size_display: NotRequired[str]
    file_type: NotRequired[str]
    last_modified: NotRequired[RFC3339DateTime]
    personal: NotRequired[bool]
