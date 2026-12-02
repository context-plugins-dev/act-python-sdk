from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsProductsProduct(SdkBaseModel):
    """This class describes a particular product."""

    id: Optional[str] = UNSET
    """A unique identifier (id) for a given product."""

    name: Optional[str] = UNSET
    """The name of the product."""

    cost: Optional[float] = UNSET
    """The cost of the product."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createDate")
    """The date that the product was created."""

    edit_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="editDate")
    """The date that the opportunity product was lasted modified."""

    item_number: Optional[str] = Field(default=UNSET, alias="itemNumber")
    """A item number assigned to this opportunity product."""

    price: Optional[float] = UNSET
    """The price of the opportunity product."""


class ActWebApiModelsProductsProductDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    cost: NotRequired[float]
    create_date: NotRequired[RFC3339DateTime]
    edit_date: NotRequired[RFC3339DateTime]
    item_number: NotRequired[str]
    price: NotRequired[float]
