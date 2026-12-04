from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.field_type import FieldTypeOrStr


class ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkw(SdkBaseModel):
    """Calculated Field"""

    field_type: Optional[FieldTypeOrStr] = Field(default=UNSET, alias="fieldType")
    """The datatype of the fields being used in the calculated field (Currency, Decimal, Number)."""

    fields: Optional[str] = UNSET
    """Comma delimited list of the entity column names being used in the formula."""

    formula: Optional[str] = UNSET
    """Specify formats or rules for entering data in the field."""


class ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkwDict(TypedDict):
    field_type: NotRequired[FieldTypeOrStr]
    fields: NotRequired[str]
    formula: NotRequired[str]
