from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    async_json_decoder,
    form_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.products_delete8_eb4_a086_error import (
    ProductsDelete8Eb4A086ErrorBody,
    products_delete8_eb4_a086_error_mapper,
)
from ..errors.products_get00075_a29_error import ProductsGet00075A29ErrorBody, products_get00075_a29_error_mapper
from ..errors.products_get_c9_a89283_error import ProductsGetC9A89283ErrorBody, products_get_c9_a89283_error_mapper
from ..errors.products_patch779_e4_af5_error import (
    ProductsPatch779E4Af5ErrorBody,
    products_patch779_e4_af5_error_mapper,
)
from ..errors.products_post37_ad3_de4_error import ProductsPost37Ad3De4ErrorBody, products_post37_ad3_de4_error_mapper
from ..errors.products_put90182304_error import ProductsPut90182304ErrorBody, products_put90182304_error_mapper
from ..models.act_web_api_models_products_product import ActWebApiModelsProductsProduct
from ..server.server import Server


class Products:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = ProductsWithRawResponse(client, server)

    def products_delete_8_eb4_a086(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.products_delete_8_eb4_a086(id_, request_options=request_options))

    def products_get_00075_a29(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsProductsProduct:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.products_get_00075_a29(id_, request_options=request_options))

    def products_get_c9_a89283(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsProductsProduct]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.products_get_c9_a89283(request_options=request_options))

    def products_patch_779_e4_af5(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        price: float | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsProductsProduct:
        """Send a ``PATCH`` request.

        Args:
            id_template: The unique identifier (id) for a given product.
            id_: A unique identifier (id) for a given product.
            name: The name of the product.
            cost: The cost of the product.
            create_date: The date that the product was created.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            price: The price of the opportunity product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.products_patch_779_e4_af5(
                id_template,
                id_=id_,
                name=name,
                cost=cost,
                create_date=create_date,
                edit_date=edit_date,
                item_number=item_number,
                price=price,
                request_options=request_options,
            ),
        )

    def products_post_37_ad3_de4(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        price: float | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsProductsProduct:
        """Send a ``POST`` request.

        Args:
            id_: A unique identifier (id) for a given product.
            name: The name of the product.
            cost: The cost of the product.
            create_date: The date that the product was created.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            price: The price of the opportunity product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created indicates that the request resulted in a new resource created before the response was sent.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.products_post_37_ad3_de4(
                id_=id_,
                name=name,
                cost=cost,
                create_date=create_date,
                edit_date=edit_date,
                item_number=item_number,
                price=price,
                request_options=request_options,
            ),
        )

    def products_put_90182304(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        price: float | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsProductsProduct:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given product.
            id_: A unique identifier (id) for a given product.
            name: The name of the product.
            cost: The cost of the product.
            create_date: The date that the product was created.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            price: The price of the opportunity product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.products_put_90182304(
                id_template,
                id_=id_,
                name=name,
                cost=cost,
                create_date=create_date,
                edit_date=edit_date,
                item_number=item_number,
                price=price,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> ProductsWithRawResponse:
        return self._with_raw_response


class AsyncProducts:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncProductsWithRawResponse(client, server)

    async def products_delete_8_eb4_a086(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            NoContent indicates that the request has been successfully processed and that the response is intentionally
            blank.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.products_delete_8_eb4_a086(id_, request_options=request_options))

    async def products_get_00075_a29(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsProductsProduct:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.products_get_00075_a29(id_, request_options=request_options))

    async def products_get_c9_a89283(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsProductsProduct]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(await self._with_raw_response.products_get_c9_a89283(request_options=request_options))

    async def products_patch_779_e4_af5(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        price: float | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsProductsProduct:
        """Send a ``PATCH`` request.

        Args:
            id_template: The unique identifier (id) for a given product.
            id_: A unique identifier (id) for a given product.
            name: The name of the product.
            cost: The cost of the product.
            create_date: The date that the product was created.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            price: The price of the opportunity product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.products_patch_779_e4_af5(
                id_template,
                id_=id_,
                name=name,
                cost=cost,
                create_date=create_date,
                edit_date=edit_date,
                item_number=item_number,
                price=price,
                request_options=request_options,
            ),
        )

    async def products_post_37_ad3_de4(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        price: float | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsProductsProduct:
        """Send a ``POST`` request.

        Args:
            id_: A unique identifier (id) for a given product.
            name: The name of the product.
            cost: The cost of the product.
            create_date: The date that the product was created.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            price: The price of the opportunity product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created indicates that the request resulted in a new resource created before the response was sent.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.products_post_37_ad3_de4(
                id_=id_,
                name=name,
                cost=cost,
                create_date=create_date,
                edit_date=edit_date,
                item_number=item_number,
                price=price,
                request_options=request_options,
            ),
        )

    async def products_put_90182304(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        price: float | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsProductsProduct:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given product.
            id_: A unique identifier (id) for a given product.
            name: The name of the product.
            cost: The cost of the product.
            create_date: The date that the product was created.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            price: The price of the opportunity product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.products_put_90182304(
                id_template,
                id_=id_,
                name=name,
                cost=cost,
                create_date=create_date,
                edit_date=edit_date,
                item_number=item_number,
                price=price,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncProductsWithRawResponse:
        return self._with_raw_response


class ProductsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def products_delete_8_eb4_a086(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ProductsDelete8Eb4A086ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/Products/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=products_delete8_eb4_a086_error_mapper,
            request_options=request_options,
        )

    def products_get_00075_a29(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsProductsProduct, ProductsGet00075A29ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/Products/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[ActWebApiModelsProductsProduct],
            error_mapper=products_get00075_a29_error_mapper,
            request_options=request_options,
        )

    def products_get_c9_a89283(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsProductsProduct], ProductsGetC9A89283ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/Products"),
            decoder=json_decoder[list[ActWebApiModelsProductsProduct]],
            error_mapper=products_get_c9_a89283_error_mapper,
            request_options=request_options,
        )

    def products_patch_779_e4_af5(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        price: float | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsProductsProduct, ProductsPatch779E4Af5ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_template: The unique identifier (id) for a given product.
            id_: A unique identifier (id) for a given product.
            name: The name of the product.
            cost: The cost of the product.
            create_date: The date that the product was created.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            price: The price of the opportunity product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/Products/{id}"),
            path_params=[param[str]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[float | None]("cost", cost),
                param[RFC3339DateTime | None]("createDate", create_date),
                param[RFC3339DateTime | None]("editDate", edit_date),
                param[str | None]("itemNumber", item_number),
                param[float | None]("price", price),
            ),
            decoder=json_decoder[ActWebApiModelsProductsProduct],
            error_mapper=products_patch779_e4_af5_error_mapper,
            request_options=request_options,
        )

    def products_post_37_ad3_de4(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        price: float | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsProductsProduct, ProductsPost37Ad3De4ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: A unique identifier (id) for a given product.
            name: The name of the product.
            cost: The cost of the product.
            create_date: The date that the product was created.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            price: The price of the opportunity product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/Products"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[float | None]("cost", cost),
                param[RFC3339DateTime | None]("createDate", create_date),
                param[RFC3339DateTime | None]("editDate", edit_date),
                param[str | None]("itemNumber", item_number),
                param[float | None]("price", price),
            ),
            decoder=json_decoder[ActWebApiModelsProductsProduct],
            error_mapper=products_post37_ad3_de4_error_mapper,
            request_options=request_options,
        )

    def products_put_90182304(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        price: float | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsProductsProduct, ProductsPut90182304ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given product.
            id_: A unique identifier (id) for a given product.
            name: The name of the product.
            cost: The cost of the product.
            create_date: The date that the product was created.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            price: The price of the opportunity product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/Products/{id}"),
            path_params=[param[str]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[float | None]("cost", cost),
                param[RFC3339DateTime | None]("createDate", create_date),
                param[RFC3339DateTime | None]("editDate", edit_date),
                param[str | None]("itemNumber", item_number),
                param[float | None]("price", price),
            ),
            decoder=json_decoder[ActWebApiModelsProductsProduct],
            error_mapper=products_put90182304_error_mapper,
            request_options=request_options,
        )


class AsyncProductsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def products_delete_8_eb4_a086(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ProductsDelete8Eb4A086ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/Products/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=products_delete8_eb4_a086_error_mapper,
            request_options=request_options,
        )

    async def products_get_00075_a29(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsProductsProduct, ProductsGet00075A29ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/Products/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[ActWebApiModelsProductsProduct],
            error_mapper=products_get00075_a29_error_mapper,
            request_options=request_options,
        )

    async def products_get_c9_a89283(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsProductsProduct], ProductsGetC9A89283ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/Products"),
            decoder=async_json_decoder[list[ActWebApiModelsProductsProduct]],
            error_mapper=products_get_c9_a89283_error_mapper,
            request_options=request_options,
        )

    async def products_patch_779_e4_af5(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        price: float | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsProductsProduct, ProductsPatch779E4Af5ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            id_template: The unique identifier (id) for a given product.
            id_: A unique identifier (id) for a given product.
            name: The name of the product.
            cost: The cost of the product.
            create_date: The date that the product was created.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            price: The price of the opportunity product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/Products/{id}"),
            path_params=[param[str]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[float | None]("cost", cost),
                param[RFC3339DateTime | None]("createDate", create_date),
                param[RFC3339DateTime | None]("editDate", edit_date),
                param[str | None]("itemNumber", item_number),
                param[float | None]("price", price),
            ),
            decoder=async_json_decoder[ActWebApiModelsProductsProduct],
            error_mapper=products_patch779_e4_af5_error_mapper,
            request_options=request_options,
        )

    async def products_post_37_ad3_de4(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        price: float | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsProductsProduct, ProductsPost37Ad3De4ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: A unique identifier (id) for a given product.
            name: The name of the product.
            cost: The cost of the product.
            create_date: The date that the product was created.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            price: The price of the opportunity product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/Products"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[float | None]("cost", cost),
                param[RFC3339DateTime | None]("createDate", create_date),
                param[RFC3339DateTime | None]("editDate", edit_date),
                param[str | None]("itemNumber", item_number),
                param[float | None]("price", price),
            ),
            decoder=async_json_decoder[ActWebApiModelsProductsProduct],
            error_mapper=products_post37_ad3_de4_error_mapper,
            request_options=request_options,
        )

    async def products_put_90182304(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        price: float | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsProductsProduct, ProductsPut90182304ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given product.
            id_: A unique identifier (id) for a given product.
            name: The name of the product.
            cost: The cost of the product.
            create_date: The date that the product was created.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            price: The price of the opportunity product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/Products/{id}"),
            path_params=[param[str]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[float | None]("cost", cost),
                param[RFC3339DateTime | None]("createDate", create_date),
                param[RFC3339DateTime | None]("editDate", edit_date),
                param[str | None]("itemNumber", item_number),
                param[float | None]("price", price),
            ),
            decoder=async_json_decoder[ActWebApiModelsProductsProduct],
            error_mapper=products_put90182304_error_mapper,
            request_options=request_options,
        )
