from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_lists_xml_value import ActWebApiModelsListsXmlValue, ActWebApiModelsListsXmlValueDict
from .enums.domain import DomainOrStr
from .enums.logical_operator import LogicalOperatorOrStr
from .enums.operator import OperatorOrStr


class ActWebApiModelsListsCriteria(SdkBaseModel):
    """Represents a single criteria item for filtering opportunities"""

    column_id: Optional[str] = Field(default=UNSET, alias="columnId")
    table_name: Optional[str] = Field(default=UNSET, alias="tableName")
    column_name: Optional[str] = Field(default=UNSET, alias="columnName")
    table_display_name: Optional[str] = Field(default=UNSET, alias="tableDisplayName")
    column_display_name: Optional[str] = Field(default=UNSET, alias="columnDisplayName")
    domain: Optional[DomainOrStr] = UNSET
    operator: Optional[OperatorOrStr] = UNSET
    left_parentheses: Optional[int] = Field(default=UNSET, alias="leftParentheses")
    right_parentheses: Optional[int] = Field(default=UNSET, alias="rightParentheses")
    values: Optional[list[ActWebApiModelsListsXmlValue]] = UNSET
    logical_operator: Optional[LogicalOperatorOrStr] = Field(default=UNSET, alias="logicalOperator")


class ActWebApiModelsListsCriteriaDict(TypedDict):
    column_id: NotRequired[str]
    table_name: NotRequired[str]
    column_name: NotRequired[str]
    table_display_name: NotRequired[str]
    column_display_name: NotRequired[str]
    domain: NotRequired[DomainOrStr]
    operator: NotRequired[OperatorOrStr]
    left_parentheses: NotRequired[int]
    right_parentheses: NotRequired[int]
    values: NotRequired[list[ActWebApiModelsListsXmlValueDict]]
    logical_operator: NotRequired[LogicalOperatorOrStr]
