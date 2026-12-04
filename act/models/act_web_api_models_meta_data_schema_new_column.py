from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_meta_data_schema_assign_picklist_variant_atrbdf import (
    ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdf,
    ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdfDict,
)
from .act_web_api_models_meta_data_schema_field_behavior_variant_qglvkw import (
    ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkw,
    ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkwDict,
)
from .enums.type_yes_no import TypeYesNoOrStr


class ActWebApiModelsMetaDataSchemaNewColumn(SdkBaseModel):
    name: str
    """The database column alias or display name."""

    type_: TypeYesNoOrStr = Field(alias="type")
    """The Act! field data type."""

    length: Optional[int] = UNSET
    """The size of the data type"""

    precision: Optional[int] = UNSET
    """Precision is the number of digits in a number"""

    scale: Optional[int] = UNSET
    """Scale is the number of digits to the right of the decimal point in a number"""

    default_value: Optional[str] = Field(default=UNSET, alias="defaultValue")
    """The default value of the field if nothing is provided."""

    field_format: Optional[str] = Field(default=UNSET, alias="fieldFormat")
    """Defines a specific format for this field."""

    is_primary: Optional[bool] = Field(default=UNSET, alias="isPrimary")
    """Primary fields are copied when duplicating the record."""

    is_allow_blank: Optional[bool] = Field(default=UNSET, alias="isAllowBlank")
    """Indicates that this field will be a required field or not"""

    is_tracked: Optional[bool] = Field(default=UNSET, alias="isTracked")
    """Indicates that this field will track changes"""

    change_event: Optional[str] = Field(default=UNSET, alias="changeEvent")
    """Sets up a change event trigger."""

    enter_event: Optional[str] = Field(default=UNSET, alias="enterEvent")
    """Sets up a change event trigger."""

    leave_event: Optional[str] = Field(default=UNSET, alias="leaveEvent")
    """Sets up a change event trigger."""

    picklist: Optional[ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdf] = UNSET
    """Provides a drop-down list of the items avaiable for this column"""

    calculated: Optional[ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkw] = UNSET
    """Calculated Field"""


class ActWebApiModelsMetaDataSchemaNewColumnDict(TypedDict):
    name: str
    type_: TypeYesNoOrStr
    length: NotRequired[int]
    precision: NotRequired[int]
    scale: NotRequired[int]
    default_value: NotRequired[str]
    field_format: NotRequired[str]
    is_primary: NotRequired[bool]
    is_allow_blank: NotRequired[bool]
    is_tracked: NotRequired[bool]
    change_event: NotRequired[str]
    enter_event: NotRequired[str]
    leave_event: NotRequired[str]
    picklist: NotRequired[ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdfDict]
    calculated: NotRequired[ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkwDict]
