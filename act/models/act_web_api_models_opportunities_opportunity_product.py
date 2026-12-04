from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ActWebApiModelsOpportunitiesOpportunityProduct(SdkBaseModel):
    """This class describes a particular product that is associated with an opportunity."""

    id: Optional[str] = UNSET
    """A unique identifier (id) for a given opportunity product."""

    name: Optional[str] = UNSET
    """The name of the opportunity product."""

    cost: Optional[float] = UNSET
    """The cost of the opportunity product."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createDate")
    """The date that the opportunity product was created."""

    discount: Optional[float] = UNSET
    """The opportunity product's discounted percentage (ignore on updates)."""

    discount_price: Optional[float] = Field(default=UNSET, alias="discountPrice")
    """The discounted price of the opportunity product."""

    edit_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="editDate")
    """The date that the opportunity product was lasted modified."""

    item_number: Optional[str] = Field(default=UNSET, alias="itemNumber")
    """A item number assigned to this opportunity product."""

    opportunity_id: Optional[str] = Field(default=UNSET, alias="opportunityID")
    """A unique identifier (id) for a given opportunity."""

    price: Optional[float] = UNSET
    """The price of the opportunity product."""

    product_id: Optional[str] = Field(default=UNSET, alias="productID")
    """A unique identifier (id) for a given product."""

    quantity: Optional[float] = UNSET
    """The quantity of opportunity products."""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """The quantity of opportunity products."""

    total: Optional[float] = UNSET
    """The total pricie of the opportunity product (adjusted price * quantity)."""

    is_quickbooks_product: Optional[bool] = Field(default=UNSET, alias="isQuickbooksProduct")
    """Define is product linked with Quickbooks Product"""

    custom_fields: Optional[dict[str, dict[str, Any]]] = Field(default=UNSET, alias="customFields")
    created: Optional[RFC3339DateTime] = UNSET
    edited: Optional[RFC3339DateTime] = UNSET
    edited_by: Optional[str] = Field(default=UNSET, alias="editedBy")
    record_manager: Optional[str] = Field(default=UNSET, alias="recordManager")


class ActWebApiModelsOpportunitiesOpportunityProductDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    cost: NotRequired[float]
    create_date: NotRequired[RFC3339DateTime]
    discount: NotRequired[float]
    discount_price: NotRequired[float]
    edit_date: NotRequired[RFC3339DateTime]
    item_number: NotRequired[str]
    opportunity_id: NotRequired[str]
    price: NotRequired[float]
    product_id: NotRequired[str]
    quantity: NotRequired[float]
    type_: NotRequired[str]
    total: NotRequired[float]
    is_quickbooks_product: NotRequired[bool]
    custom_fields: NotRequired[dict[str, dict[str, Any]]]
    created: NotRequired[RFC3339DateTime]
    edited: NotRequired[RFC3339DateTime]
    edited_by: NotRequired[str]
    record_manager: NotRequired[str]
