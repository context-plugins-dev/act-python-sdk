from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .act_web_api_models_meta_data_schema_pick_list_info import (
    ActWebApiModelsMetaDataSchemaPickListInfo,
    ActWebApiModelsMetaDataSchemaPickListInfoDict,
)


class ActWebApiModelsMetaDataSchemaColumn(SdkBaseModel):
    id: Optional[str] = UNSET
    name: Optional[str] = UNSET
    column_name: Optional[str] = Field(default=UNSET, alias="columnName")
    record_type: Optional[str] = Field(default=UNSET, alias="recordType")
    alias_name: Optional[str] = Field(default=UNSET, alias="aliasName")
    column_type: Optional[str] = Field(default=UNSET, alias="columnType")
    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    table_name: Optional[str] = Field(default=UNSET, alias="tableName")
    type_: Optional[str] = Field(default=UNSET, alias="type")
    data_type: Optional[str] = Field(default=UNSET, alias="dataType")
    virtual_id: Optional[str] = Field(default=UNSET, alias="virtualId")
    virtual_type: Optional[str] = Field(default=UNSET, alias="virtualType")
    virtual_object: Optional[str] = Field(default=UNSET, alias="virtualObject")
    virtual_field: Optional[str] = Field(default=UNSET, alias="virtualField")
    length: Optional[int] = UNSET
    minimum_length: Optional[int] = Field(default=UNSET, alias="minimumLength")
    precision: Optional[int] = UNSET
    scale: Optional[int] = UNSET
    min_value: Optional[str] = Field(default=UNSET, alias="minValue")
    max_value: Optional[str] = Field(default=UNSET, alias="maxValue")
    default_value: Optional[str] = Field(default=UNSET, alias="defaultValue")
    field_format: Optional[str] = Field(default=UNSET, alias="fieldFormat")
    formula: Optional[str] = UNSET
    """Gets the database calculated field expression for the column."""

    calc_display: Optional[str] = Field(default=UNSET, alias="calcDisplay")
    """Gets the database calculated field expression for the column."""

    is_allow_blank: Optional[bool] = Field(default=UNSET, alias="isAllowBlank")
    is_custom: Optional[bool] = Field(default=UNSET, alias="isCustom")
    is_defined_field: Optional[bool] = Field(default=UNSET, alias="isDefinedField")
    is_displayed: Optional[bool] = Field(default=UNSET, alias="isDisplayed")
    is_nullable: Optional[bool] = Field(default=UNSET, alias="isNullable")
    is_primary: Optional[bool] = Field(default=UNSET, alias="isPrimary")
    is_protected: Optional[bool] = Field(default=UNSET, alias="isProtected")
    is_read_only: Optional[bool] = Field(default=UNSET, alias="isReadOnly")
    """Indicates this field to be readonly"""

    is_tracked: Optional[bool] = Field(default=UNSET, alias="isTracked")
    is_virtual: Optional[bool] = Field(default=UNSET, alias="isVirtual")
    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createDate")
    edit_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="editDate")
    change_event: Optional[str] = Field(default=UNSET, alias="changeEvent")
    enter_event: Optional[str] = Field(default=UNSET, alias="enterEvent")
    leave_event: Optional[str] = Field(default=UNSET, alias="leaveEvent")
    picklist: Optional[ActWebApiModelsMetaDataSchemaPickListInfo] = UNSET


class ActWebApiModelsMetaDataSchemaColumnDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    column_name: NotRequired[str]
    record_type: NotRequired[str]
    alias_name: NotRequired[str]
    column_type: NotRequired[str]
    display_name: NotRequired[str]
    table_name: NotRequired[str]
    type_: NotRequired[str]
    data_type: NotRequired[str]
    virtual_id: NotRequired[str]
    virtual_type: NotRequired[str]
    virtual_object: NotRequired[str]
    virtual_field: NotRequired[str]
    length: NotRequired[int]
    minimum_length: NotRequired[int]
    precision: NotRequired[int]
    scale: NotRequired[int]
    min_value: NotRequired[str]
    max_value: NotRequired[str]
    default_value: NotRequired[str]
    field_format: NotRequired[str]
    formula: NotRequired[str]
    calc_display: NotRequired[str]
    is_allow_blank: NotRequired[bool]
    is_custom: NotRequired[bool]
    is_defined_field: NotRequired[bool]
    is_displayed: NotRequired[bool]
    is_nullable: NotRequired[bool]
    is_primary: NotRequired[bool]
    is_protected: NotRequired[bool]
    is_read_only: NotRequired[bool]
    is_tracked: NotRequired[bool]
    is_virtual: NotRequired[bool]
    create_date: NotRequired[RFC3339DateTime]
    edit_date: NotRequired[RFC3339DateTime]
    change_event: NotRequired[str]
    enter_event: NotRequired[str]
    leave_event: NotRequired[str]
    picklist: NotRequired[ActWebApiModelsMetaDataSchemaPickListInfoDict]
