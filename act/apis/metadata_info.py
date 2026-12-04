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
    async_empty_response,
    async_json_decoder,
    empty_response,
    form_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.metadata_info_delete_drop_down_list796_d9_b2_d_error import (
    MetadataInfoDeleteDropDownList796D9B2DErrorBody,
    metadata_info_delete_drop_down_list796_d9_b2_d_error_mapper,
)
from ..errors.metadata_info_delete_field96_acdbd0_error import (
    MetadataInfoDeleteField96Acdbd0ErrorBody,
    metadata_info_delete_field96_acdbd0_error_mapper,
)
from ..errors.metadata_info_delete_table98_a5268_e_error import (
    MetadataInfoDeleteTable98A5268EErrorBody,
    metadata_info_delete_table98_a5268_e_error_mapper,
)
from ..errors.metadata_info_get_allowed_data_types_c0_bd5_f64_error import (
    MetadataInfoGetAllowedDataTypesC0Bd5F64ErrorBody,
    metadata_info_get_allowed_data_types_c0_bd5_f64_error_mapper,
)
from ..errors.metadata_info_get_cache_refresh2_b36_a257_error import (
    MetadataInfoGetCacheRefresh2B36A257ErrorBody,
    metadata_info_get_cache_refresh2_b36_a257_error_mapper,
)
from ..errors.metadata_info_get_drop_down_list_e02_b587_d_error import (
    MetadataInfoGetDropDownListE02B587DErrorBody,
    metadata_info_get_drop_down_list_e02_b587_d_error_mapper,
)
from ..errors.metadata_info_get_drop_down_lists1_c3_e17_d1_error import (
    MetadataInfoGetDropDownLists1C3E17D1ErrorBody,
    metadata_info_get_drop_down_lists1_c3_e17_d1_error_mapper,
)
from ..errors.metadata_info_get_drop_down_pick_list_item_c1_e8_e2_a4_error import (
    MetadataInfoGetDropDownPickListItemC1E8E2A4ErrorBody,
    metadata_info_get_drop_down_pick_list_item_c1_e8_e2_a4_error_mapper,
)
from ..errors.metadata_info_get_drop_down_pick_list_items452_a074_f_error import (
    MetadataInfoGetDropDownPickListItems452A074FErrorBody,
    metadata_info_get_drop_down_pick_list_items452_a074_f_error_mapper,
)
from ..errors.metadata_info_get_entities76_edef77_error import (
    MetadataInfoGetEntities76Edef77ErrorBody,
    metadata_info_get_entities76_edef77_error_mapper,
)
from ..errors.metadata_info_get_field43_a47_ef1_error import (
    MetadataInfoGetField43A47Ef1ErrorBody,
    metadata_info_get_field43_a47_ef1_error_mapper,
)
from ..errors.metadata_info_get_field92_e2951_a_error import (
    MetadataInfoGetField92E2951AErrorBody,
    metadata_info_get_field92_e2951_a_error_mapper,
)
from ..errors.metadata_info_get_field76332063_error import (
    MetadataInfoGetField76332063ErrorBody,
    metadata_info_get_field76332063_error_mapper,
)
from ..errors.metadata_info_get_fields387_ca408_error import (
    MetadataInfoGetFields387Ca408ErrorBody,
    metadata_info_get_fields387_ca408_error_mapper,
)
from ..errors.metadata_info_get_picklist0_eaac225_error import (
    MetadataInfoGetPicklist0Eaac225ErrorBody,
    metadata_info_get_picklist0_eaac225_error_mapper,
)
from ..errors.metadata_info_get_picklists8295_bdc6_error import (
    MetadataInfoGetPicklists8295Bdc6ErrorBody,
    metadata_info_get_picklists8295_bdc6_error_mapper,
)
from ..errors.metadata_info_post_cache_refresh_d813_a0_e2_error import (
    MetadataInfoPostCacheRefreshD813A0E2ErrorBody,
    metadata_info_post_cache_refresh_d813_a0_e2_error_mapper,
)
from ..errors.metadata_info_post_drop_down_list15_b36751_error import (
    MetadataInfoPostDropDownList15B36751ErrorBody,
    metadata_info_post_drop_down_list15_b36751_error_mapper,
)
from ..errors.metadata_info_post_field_ad1_fa9_c5_error import (
    MetadataInfoPostFieldAd1Fa9C5ErrorBody,
    metadata_info_post_field_ad1_fa9_c5_error_mapper,
)
from ..errors.metadata_info_post_table6_abdbd3_a_error import (
    MetadataInfoPostTable6Abdbd3AErrorBody,
    metadata_info_post_table6_abdbd3_a_error_mapper,
)
from ..errors.metadata_info_put_drop_down_list235230_b0_error import (
    MetadataInfoPutDropDownList235230B0ErrorBody,
    metadata_info_put_drop_down_list235230_b0_error_mapper,
)
from ..errors.metadata_info_put_field_e8_fc57_ab_error import (
    MetadataInfoPutFieldE8Fc57AbErrorBody,
    metadata_info_put_field_e8_fc57_ab_error_mapper,
)
from ..models.act_web_api_models_meta_data_picklists_drop_down_list import ActWebApiModelsMetaDataPicklistsDropDownList
from ..models.act_web_api_models_meta_data_picklists_drop_down_pick_list_item import (
    ActWebApiModelsMetaDataPicklistsDropDownPickListItem,
    ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict,
)
from ..models.act_web_api_models_meta_data_picklists_pick_list import ActWebApiModelsMetaDataPicklistsPickList
from ..models.act_web_api_models_meta_data_schema_assign_picklist_variant_atrbdf import (
    ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdf,
    ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdfDict,
)
from ..models.act_web_api_models_meta_data_schema_column import ActWebApiModelsMetaDataSchemaColumn
from ..models.act_web_api_models_meta_data_schema_entity import ActWebApiModelsMetaDataSchemaEntity
from ..models.act_web_api_models_meta_data_schema_field_behavior_variant_qglvkw import (
    ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkw,
    ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkwDict,
)
from ..models.act_web_api_models_meta_data_schema_new_column import ActWebApiModelsMetaDataSchemaNewColumn
from ..models.act_web_api_models_meta_data_schema_pick_list_info import (
    ActWebApiModelsMetaDataSchemaPickListInfo,
    ActWebApiModelsMetaDataSchemaPickListInfoDict,
)
from ..models.act_web_api_models_meta_data_type_codes_enum_types import ActWebApiModelsMetaDataTypeCodesEnumTypes
from ..models.enums.type_act_web_api_metadata_info_api import TypeActWebApiMetadataInfoApiOrStr
from ..models.enums.type_yes_no import TypeYesNoOrStr
from ..server.server import Server


class MetadataInfo:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = MetadataInfoWithRawResponse(client, server)

    def metadata_info_delete_drop_down_list_796_d9_b2_d(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given drop-down list.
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
        return unwrap(
            self._with_raw_response.metadata_info_delete_drop_down_list_796_d9_b2_d(
                id_, request_options=request_options
            ),
        )

    def metadata_info_delete_field_96_acdbd0(
        self, record_type: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            id_: The unique identifier (id) for a given drop-down list.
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
        return unwrap(
            self._with_raw_response.metadata_info_delete_field_96_acdbd0(
                record_type, id_, request_options=request_options
            ),
        )

    def metadata_info_delete_table_98_a5268_e(
        self, record_type: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            record_type: The name of the custom entity to delete.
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
        return unwrap(
            self._with_raw_response.metadata_info_delete_table_98_a5268_e(record_type, request_options=request_options)
        )

    def metadata_info_get_allowed_data_types_c0_bd5_f64(
        self, *, record_type: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataTypeCodesEnumTypes]:
        """Send a ``GET`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.metadata_info_get_allowed_data_types_c0_bd5_f64(
                record_type=record_type, request_options=request_options
            ),
        )

    def metadata_info_get_cache_refresh_2_b36_a257(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``GET`` request.

        Args:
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
            self._with_raw_response.metadata_info_get_cache_refresh_2_b36_a257(request_options=request_options)
        )

    def metadata_info_get_drop_down_list_e02_b587_d(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsMetaDataPicklistsDropDownList:
        """Send a ``GET`` request.

        Args:
            id_: A unique identifier for a field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.metadata_info_get_drop_down_list_e02_b587_d(id_, request_options=request_options)
        )

    def metadata_info_get_drop_down_lists_1_c3_e17_d1(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataPicklistsDropDownList]:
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
        return unwrap(
            self._with_raw_response.metadata_info_get_drop_down_lists_1_c3_e17_d1(request_options=request_options)
        )

    def metadata_info_get_drop_down_pick_list_item_c1_e8_e2_a4(
        self, list_: str, item: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsMetaDataPicklistsDropDownPickListItem:
        """Send a ``GET`` request.

        Args:
            list_: The unique identifier (id) for a given PickList.
            item: The unique identifier (id) for a given item within a PickList.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.metadata_info_get_drop_down_pick_list_item_c1_e8_e2_a4(
                list_, item, request_options=request_options
            ),
        )

    def metadata_info_get_drop_down_pick_list_items_452_a074_f(
        self, list_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem]:
        """Send a ``GET`` request.

        Args:
            list_: The unique identifier (id) for a given PickList.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.metadata_info_get_drop_down_pick_list_items_452_a074_f(
                list_, request_options=request_options
            ),
        )

    def metadata_info_get_entities_76_edef77(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataSchemaColumn]:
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
        return unwrap(self._with_raw_response.metadata_info_get_entities_76_edef77(request_options=request_options))

    def metadata_info_get_field_43_a47_ef1(
        self, record_type: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsMetaDataSchemaColumn:
        """Send a ``GET`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            id_: A unique identifier for a field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.metadata_info_get_field_43_a47_ef1(
                record_type, id_, request_options=request_options
            ),
        )

    def metadata_info_get_field_76332063(
        self, *, show_all: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsMetaDataSchemaColumn:
        """Send a ``GET`` request.

        Args:
            show_all: This defines if it only shows customizable (false) metadata or visible (true) metadata
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.metadata_info_get_field_76332063(show_all=show_all, request_options=request_options)
        )

    def metadata_info_get_field_92_e2951_a(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsMetaDataSchemaColumn:
        """Send a ``GET`` request.

        Args:
            id_: A unique identifier for a field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(self._with_raw_response.metadata_info_get_field_92_e2951_a(id_, request_options=request_options))

    def metadata_info_get_fields_387_ca408(
        self, record_type: str, *, show_all: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataSchemaColumn]:
        """Send a ``GET`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            show_all: This defines if it only shows customizable (false) metadata or visible (true) metadata
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.metadata_info_get_fields_387_ca408(
                record_type, show_all=show_all, request_options=request_options
            ),
        )

    def metadata_info_get_picklist_0_eaac225(
        self,
        id_: str,
        record_type: str,
        *,
        show_all: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsMetaDataPicklistsPickList:
        """Send a ``GET`` request.

        Args:
            id_: A unique identifier for a field.
            record_type: Specifies the core mutable types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            show_all: This defines if it only shows customizable (false) metadata or visible (true) metadata
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.metadata_info_get_picklist_0_eaac225(
                id_, record_type, show_all=show_all, request_options=request_options
            ),
        )

    def metadata_info_get_picklists_8295_bdc6(
        self, record_type: str, *, show_all: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataPicklistsPickList]:
        """Send a ``GET`` request.

        Args:
            record_type: Specifies the core mutable types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            show_all: This defines if it only shows customizable (false) metadata or visible (true) metadata
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.metadata_info_get_picklists_8295_bdc6(
                record_type, show_all=show_all, request_options=request_options
            ),
        )

    def metadata_info_post_cache_refresh_d813_a0_e2(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``POST`` request.

        Args:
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
            self._with_raw_response.metadata_info_post_cache_refresh_d813_a0_e2(request_options=request_options)
        )

    def metadata_info_post_drop_down_list_15_b36751(
        self,
        name: str,
        type_: TypeActWebApiMetadataInfoApiOrStr,
        *,
        description: str | None = None,
        is_editable: bool | None = None,
        is_auto_insert: bool | None = None,
        items: (
            list[
                (
                    ActWebApiModelsMetaDataPicklistsDropDownPickListItem
                    | ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict
                )
            ]
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsMetaDataPicklistsDropDownList:
        """Send a ``POST`` request.

        Args:
            name: Gets or sets the name of the PickList.
            type_: The picklist data type.
            description: Gets or sets the description of the PickList.
            is_editable: Defines if the picklist is editable.
            is_auto_insert: Defines if the picklist can create new items.
            items: Picklist Items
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
            self._with_raw_response.metadata_info_post_drop_down_list_15_b36751(
                name,
                type_,
                description=description,
                is_editable=is_editable,
                is_auto_insert=is_auto_insert,
                items=items,
                request_options=request_options,
            ),
        )

    def metadata_info_post_field_ad1_fa9_c5(
        self,
        record_type: str,
        name: str,
        type_: TypeYesNoOrStr,
        *,
        length: int | None = None,
        precision: int | None = None,
        scale: int | None = None,
        default_value: str | None = None,
        field_format: str | None = None,
        is_primary: bool | None = None,
        is_allow_blank: bool | None = None,
        is_tracked: bool | None = None,
        change_event: str | None = None,
        enter_event: str | None = None,
        leave_event: str | None = None,
        picklist: (
            ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdf
            | ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdfDict
            | None
        ) = None,
        calculated: (
            ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkw
            | ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkwDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsMetaDataSchemaNewColumn:
        """Send a ``POST`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            name: The database column alias or display name.
            type_: The Act! field data type.
            length: The size of the data type
            precision: Precision is the number of digits in a number
            scale: Scale is the number of digits to the right of the decimal point in a number
            default_value: The default value of the field if nothing is provided.
            field_format: Defines a specific format for this field.
            is_primary: Primary fields are copied when duplicating the record.
            is_allow_blank: Indicates that this field will be a required field or not
            is_tracked: Indicates that this field will track changes
            change_event: Sets up a change event trigger.
            enter_event: Sets up a change event trigger.
            leave_event: Sets up a change event trigger.
            picklist: Provides a drop-down list of the items avaiable for this column
            calculated: Calculated Field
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
            self._with_raw_response.metadata_info_post_field_ad1_fa9_c5(
                record_type,
                name,
                type_,
                length=length,
                precision=precision,
                scale=scale,
                default_value=default_value,
                field_format=field_format,
                is_primary=is_primary,
                is_allow_blank=is_allow_blank,
                is_tracked=is_tracked,
                change_event=change_event,
                enter_event=enter_event,
                leave_event=leave_event,
                picklist=picklist,
                calculated=calculated,
                request_options=request_options,
            ),
        )

    def metadata_info_post_table_6_abdbd3_a(
        self,
        name: str,
        display_name: str,
        *,
        description: str | None = None,
        is_define_field: bool | None = None,
        parent_entities: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsMetaDataSchemaEntity:
        """Send a ``POST`` request.

        Args:
            name: The technical name of the custom table. Becomes the physical table CUST_&lt;NAME&gt; and primary key
                &lt;NAME&gt;ID (normalized to upper case). Letters, digits, and underscores only; must begin with a
                letter or underscore. Maximum 27 characters (the framework prepends a 5-character "CUST_" prefix).
            display_name: The user-facing display name of the custom table (the APC tab label). Stored verbatim. Maximum
                32 characters.
            description: An optional description of the custom table. Maximum 128 characters.
            is_define_field: Indicates whether the custom table is visible in the Define Fields UI.
            parent_entities: Optional parent entities to link this custom table to: Contacts, Groups, Companies,
                Opportunities. When empty, a standalone top-level custom table is created; otherwise a sub-entity is
                created with a many-to-many junction table to each named parent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created indicates that the request resulted in a new resource created before the response was sent.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Conflict indicates that a custom entity with
                the requested name already exists. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.metadata_info_post_table_6_abdbd3_a(
                name,
                display_name,
                description=description,
                is_define_field=is_define_field,
                parent_entities=parent_entities,
                request_options=request_options,
            ),
        )

    def metadata_info_put_drop_down_list_235230_b0(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        type_: str | None = None,
        is_editable: bool | None = None,
        is_auto_insert: bool | None = None,
        description: str | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        items: (
            list[
                (
                    ActWebApiModelsMetaDataPicklistsDropDownPickListItem
                    | ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict
                )
            ]
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsMetaDataPicklistsDropDownList:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given drop-down list.
            id_: Gets the unique identifier of the PickList object.
            name: Gets or sets the name of the PickList.
            type_: Gets or sets the name of the PickList.
            is_editable: Indicates that the drop-down will allow editing.
            is_auto_insert: Indicates that the drop-down will allow multiple item selection.
            description: Gets or sets the description of the PickList.
            created: Gets the creation date of the PickList object.
            edited: Gets the edit date of the PickList object.
            items: List of drop-down list items that are associated to this drop-down list.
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
            self._with_raw_response.metadata_info_put_drop_down_list_235230_b0(
                id_template,
                id_=id_,
                name=name,
                type_=type_,
                is_editable=is_editable,
                is_auto_insert=is_auto_insert,
                description=description,
                created=created,
                edited=edited,
                items=items,
                request_options=request_options,
            ),
        )

    def metadata_info_put_field_e8_fc57_ab(
        self,
        id_template: str,
        record_type_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        column_name: str | None = None,
        record_type: str | None = None,
        alias_name: str | None = None,
        column_type: str | None = None,
        display_name: str | None = None,
        table_name: str | None = None,
        type_: str | None = None,
        data_type: str | None = None,
        virtual_id: str | None = None,
        virtual_type: str | None = None,
        virtual_object: str | None = None,
        virtual_field: str | None = None,
        length: int | None = None,
        minimum_length: int | None = None,
        precision: int | None = None,
        scale: int | None = None,
        min_value: str | None = None,
        max_value: str | None = None,
        default_value: str | None = None,
        field_format: str | None = None,
        formula: str | None = None,
        calc_display: str | None = None,
        is_allow_blank: bool | None = None,
        is_custom: bool | None = None,
        is_defined_field: bool | None = None,
        is_displayed: bool | None = None,
        is_nullable: bool | None = None,
        is_primary: bool | None = None,
        is_protected: bool | None = None,
        is_read_only: bool | None = None,
        is_tracked: bool | None = None,
        is_virtual: bool | None = None,
        create_date: RFC3339DateTime | None = None,
        edit_date: RFC3339DateTime | None = None,
        change_event: str | None = None,
        enter_event: str | None = None,
        leave_event: str | None = None,
        picklist: (
            ActWebApiModelsMetaDataSchemaPickListInfo | ActWebApiModelsMetaDataSchemaPickListInfoDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsMetaDataSchemaColumn:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given field.
            record_type_template: Value sent with the request.
            id_: Value sent with the request.
            name: Value sent with the request.
            column_name: Value sent with the request.
            record_type: Value sent with the request.
            alias_name: Value sent with the request.
            column_type: Value sent with the request.
            display_name: Value sent with the request.
            table_name: Value sent with the request.
            type_: Value sent with the request.
            data_type: Value sent with the request.
            virtual_id: Value sent with the request.
            virtual_type: Value sent with the request.
            virtual_object: Value sent with the request.
            virtual_field: Value sent with the request.
            length: Value sent with the request.
            minimum_length: Value sent with the request.
            precision: Value sent with the request.
            scale: Value sent with the request.
            min_value: Value sent with the request.
            max_value: Value sent with the request.
            default_value: Value sent with the request.
            field_format: Value sent with the request.
            formula: Gets the database calculated field expression for the column.
            calc_display: Gets the database calculated field expression for the column.
            is_allow_blank: Value sent with the request.
            is_custom: Value sent with the request.
            is_defined_field: Value sent with the request.
            is_displayed: Value sent with the request.
            is_nullable: Value sent with the request.
            is_primary: Value sent with the request.
            is_protected: Value sent with the request.
            is_read_only: Indicates this field to be readonly
            is_tracked: Value sent with the request.
            is_virtual: Value sent with the request.
            create_date: Value sent with the request.
            edit_date: Value sent with the request.
            change_event: Value sent with the request.
            enter_event: Value sent with the request.
            leave_event: Value sent with the request.
            picklist: Value sent with the request.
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
            self._with_raw_response.metadata_info_put_field_e8_fc57_ab(
                id_template,
                record_type_template,
                id_=id_,
                name=name,
                column_name=column_name,
                record_type=record_type,
                alias_name=alias_name,
                column_type=column_type,
                display_name=display_name,
                table_name=table_name,
                type_=type_,
                data_type=data_type,
                virtual_id=virtual_id,
                virtual_type=virtual_type,
                virtual_object=virtual_object,
                virtual_field=virtual_field,
                length=length,
                minimum_length=minimum_length,
                precision=precision,
                scale=scale,
                min_value=min_value,
                max_value=max_value,
                default_value=default_value,
                field_format=field_format,
                formula=formula,
                calc_display=calc_display,
                is_allow_blank=is_allow_blank,
                is_custom=is_custom,
                is_defined_field=is_defined_field,
                is_displayed=is_displayed,
                is_nullable=is_nullable,
                is_primary=is_primary,
                is_protected=is_protected,
                is_read_only=is_read_only,
                is_tracked=is_tracked,
                is_virtual=is_virtual,
                create_date=create_date,
                edit_date=edit_date,
                change_event=change_event,
                enter_event=enter_event,
                leave_event=leave_event,
                picklist=picklist,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> MetadataInfoWithRawResponse:
        return self._with_raw_response


class AsyncMetadataInfo:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncMetadataInfoWithRawResponse(client, server)

    async def metadata_info_delete_drop_down_list_796_d9_b2_d(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given drop-down list.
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
        return unwrap(
            await self._with_raw_response.metadata_info_delete_drop_down_list_796_d9_b2_d(
                id_, request_options=request_options
            ),
        )

    async def metadata_info_delete_field_96_acdbd0(
        self, record_type: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            id_: The unique identifier (id) for a given drop-down list.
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
        return unwrap(
            await self._with_raw_response.metadata_info_delete_field_96_acdbd0(
                record_type, id_, request_options=request_options
            ),
        )

    async def metadata_info_delete_table_98_a5268_e(
        self, record_type: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            record_type: The name of the custom entity to delete.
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
        return unwrap(
            await self._with_raw_response.metadata_info_delete_table_98_a5268_e(
                record_type, request_options=request_options
            ),
        )

    async def metadata_info_get_allowed_data_types_c0_bd5_f64(
        self, *, record_type: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataTypeCodesEnumTypes]:
        """Send a ``GET`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.metadata_info_get_allowed_data_types_c0_bd5_f64(
                record_type=record_type, request_options=request_options
            ),
        )

    async def metadata_info_get_cache_refresh_2_b36_a257(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``GET`` request.

        Args:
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
            await self._with_raw_response.metadata_info_get_cache_refresh_2_b36_a257(request_options=request_options)
        )

    async def metadata_info_get_drop_down_list_e02_b587_d(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsMetaDataPicklistsDropDownList:
        """Send a ``GET`` request.

        Args:
            id_: A unique identifier for a field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.metadata_info_get_drop_down_list_e02_b587_d(
                id_, request_options=request_options
            ),
        )

    async def metadata_info_get_drop_down_lists_1_c3_e17_d1(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataPicklistsDropDownList]:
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
        return unwrap(
            await self._with_raw_response.metadata_info_get_drop_down_lists_1_c3_e17_d1(request_options=request_options)
        )

    async def metadata_info_get_drop_down_pick_list_item_c1_e8_e2_a4(
        self, list_: str, item: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsMetaDataPicklistsDropDownPickListItem:
        """Send a ``GET`` request.

        Args:
            list_: The unique identifier (id) for a given PickList.
            item: The unique identifier (id) for a given item within a PickList.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.metadata_info_get_drop_down_pick_list_item_c1_e8_e2_a4(
                list_, item, request_options=request_options
            ),
        )

    async def metadata_info_get_drop_down_pick_list_items_452_a074_f(
        self, list_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem]:
        """Send a ``GET`` request.

        Args:
            list_: The unique identifier (id) for a given PickList.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.metadata_info_get_drop_down_pick_list_items_452_a074_f(
                list_, request_options=request_options
            ),
        )

    async def metadata_info_get_entities_76_edef77(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsMetaDataSchemaColumn]:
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
        return unwrap(
            await self._with_raw_response.metadata_info_get_entities_76_edef77(request_options=request_options)
        )

    async def metadata_info_get_field_43_a47_ef1(
        self, record_type: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsMetaDataSchemaColumn:
        """Send a ``GET`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            id_: A unique identifier for a field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.metadata_info_get_field_43_a47_ef1(
                record_type, id_, request_options=request_options
            ),
        )

    async def metadata_info_get_field_76332063(
        self, *, show_all: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsMetaDataSchemaColumn:
        """Send a ``GET`` request.

        Args:
            show_all: This defines if it only shows customizable (false) metadata or visible (true) metadata
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.metadata_info_get_field_76332063(
                show_all=show_all, request_options=request_options
            ),
        )

    async def metadata_info_get_field_92_e2951_a(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsMetaDataSchemaColumn:
        """Send a ``GET`` request.

        Args:
            id_: A unique identifier for a field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.metadata_info_get_field_92_e2951_a(id_, request_options=request_options)
        )

    async def metadata_info_get_fields_387_ca408(
        self,
        record_type: str,
        *,
        show_all: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsMetaDataSchemaColumn]:
        """Send a ``GET`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            show_all: This defines if it only shows customizable (false) metadata or visible (true) metadata
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.metadata_info_get_fields_387_ca408(
                record_type, show_all=show_all, request_options=request_options
            ),
        )

    async def metadata_info_get_picklist_0_eaac225(
        self,
        id_: str,
        record_type: str,
        *,
        show_all: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsMetaDataPicklistsPickList:
        """Send a ``GET`` request.

        Args:
            id_: A unique identifier for a field.
            record_type: Specifies the core mutable types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            show_all: This defines if it only shows customizable (false) metadata or visible (true) metadata
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.metadata_info_get_picklist_0_eaac225(
                id_, record_type, show_all=show_all, request_options=request_options
            ),
        )

    async def metadata_info_get_picklists_8295_bdc6(
        self,
        record_type: str,
        *,
        show_all: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsMetaDataPicklistsPickList]:
        """Send a ``GET`` request.

        Args:
            record_type: Specifies the core mutable types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            show_all: This defines if it only shows customizable (false) metadata or visible (true) metadata
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.metadata_info_get_picklists_8295_bdc6(
                record_type, show_all=show_all, request_options=request_options
            ),
        )

    async def metadata_info_post_cache_refresh_d813_a0_e2(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Send a ``POST`` request.

        Args:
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
            await self._with_raw_response.metadata_info_post_cache_refresh_d813_a0_e2(request_options=request_options)
        )

    async def metadata_info_post_drop_down_list_15_b36751(
        self,
        name: str,
        type_: TypeActWebApiMetadataInfoApiOrStr,
        *,
        description: str | None = None,
        is_editable: bool | None = None,
        is_auto_insert: bool | None = None,
        items: (
            list[
                (
                    ActWebApiModelsMetaDataPicklistsDropDownPickListItem
                    | ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict
                )
            ]
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsMetaDataPicklistsDropDownList:
        """Send a ``POST`` request.

        Args:
            name: Gets or sets the name of the PickList.
            type_: The picklist data type.
            description: Gets or sets the description of the PickList.
            is_editable: Defines if the picklist is editable.
            is_auto_insert: Defines if the picklist can create new items.
            items: Picklist Items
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
            await self._with_raw_response.metadata_info_post_drop_down_list_15_b36751(
                name,
                type_,
                description=description,
                is_editable=is_editable,
                is_auto_insert=is_auto_insert,
                items=items,
                request_options=request_options,
            ),
        )

    async def metadata_info_post_field_ad1_fa9_c5(
        self,
        record_type: str,
        name: str,
        type_: TypeYesNoOrStr,
        *,
        length: int | None = None,
        precision: int | None = None,
        scale: int | None = None,
        default_value: str | None = None,
        field_format: str | None = None,
        is_primary: bool | None = None,
        is_allow_blank: bool | None = None,
        is_tracked: bool | None = None,
        change_event: str | None = None,
        enter_event: str | None = None,
        leave_event: str | None = None,
        picklist: (
            ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdf
            | ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdfDict
            | None
        ) = None,
        calculated: (
            ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkw
            | ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkwDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsMetaDataSchemaNewColumn:
        """Send a ``POST`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            name: The database column alias or display name.
            type_: The Act! field data type.
            length: The size of the data type
            precision: Precision is the number of digits in a number
            scale: Scale is the number of digits to the right of the decimal point in a number
            default_value: The default value of the field if nothing is provided.
            field_format: Defines a specific format for this field.
            is_primary: Primary fields are copied when duplicating the record.
            is_allow_blank: Indicates that this field will be a required field or not
            is_tracked: Indicates that this field will track changes
            change_event: Sets up a change event trigger.
            enter_event: Sets up a change event trigger.
            leave_event: Sets up a change event trigger.
            picklist: Provides a drop-down list of the items avaiable for this column
            calculated: Calculated Field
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
            await self._with_raw_response.metadata_info_post_field_ad1_fa9_c5(
                record_type,
                name,
                type_,
                length=length,
                precision=precision,
                scale=scale,
                default_value=default_value,
                field_format=field_format,
                is_primary=is_primary,
                is_allow_blank=is_allow_blank,
                is_tracked=is_tracked,
                change_event=change_event,
                enter_event=enter_event,
                leave_event=leave_event,
                picklist=picklist,
                calculated=calculated,
                request_options=request_options,
            ),
        )

    async def metadata_info_post_table_6_abdbd3_a(
        self,
        name: str,
        display_name: str,
        *,
        description: str | None = None,
        is_define_field: bool | None = None,
        parent_entities: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsMetaDataSchemaEntity:
        """Send a ``POST`` request.

        Args:
            name: The technical name of the custom table. Becomes the physical table CUST_&lt;NAME&gt; and primary key
                &lt;NAME&gt;ID (normalized to upper case). Letters, digits, and underscores only; must begin with a
                letter or underscore. Maximum 27 characters (the framework prepends a 5-character "CUST_" prefix).
            display_name: The user-facing display name of the custom table (the APC tab label). Stored verbatim. Maximum
                32 characters.
            description: An optional description of the custom table. Maximum 128 characters.
            is_define_field: Indicates whether the custom table is visible in the Define Fields UI.
            parent_entities: Optional parent entities to link this custom table to: Contacts, Groups, Companies,
                Opportunities. When empty, a standalone top-level custom table is created; otherwise a sub-entity is
                created with a many-to-many junction table to each named parent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Created indicates that the request resulted in a new resource created before the response was sent.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. Conflict indicates that a custom entity with
                the requested name already exists. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.metadata_info_post_table_6_abdbd3_a(
                name,
                display_name,
                description=description,
                is_define_field=is_define_field,
                parent_entities=parent_entities,
                request_options=request_options,
            ),
        )

    async def metadata_info_put_drop_down_list_235230_b0(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        type_: str | None = None,
        is_editable: bool | None = None,
        is_auto_insert: bool | None = None,
        description: str | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        items: (
            list[
                (
                    ActWebApiModelsMetaDataPicklistsDropDownPickListItem
                    | ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict
                )
            ]
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsMetaDataPicklistsDropDownList:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given drop-down list.
            id_: Gets the unique identifier of the PickList object.
            name: Gets or sets the name of the PickList.
            type_: Gets or sets the name of the PickList.
            is_editable: Indicates that the drop-down will allow editing.
            is_auto_insert: Indicates that the drop-down will allow multiple item selection.
            description: Gets or sets the description of the PickList.
            created: Gets the creation date of the PickList object.
            edited: Gets the edit date of the PickList object.
            items: List of drop-down list items that are associated to this drop-down list.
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
            await self._with_raw_response.metadata_info_put_drop_down_list_235230_b0(
                id_template,
                id_=id_,
                name=name,
                type_=type_,
                is_editable=is_editable,
                is_auto_insert=is_auto_insert,
                description=description,
                created=created,
                edited=edited,
                items=items,
                request_options=request_options,
            ),
        )

    async def metadata_info_put_field_e8_fc57_ab(
        self,
        id_template: str,
        record_type_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        column_name: str | None = None,
        record_type: str | None = None,
        alias_name: str | None = None,
        column_type: str | None = None,
        display_name: str | None = None,
        table_name: str | None = None,
        type_: str | None = None,
        data_type: str | None = None,
        virtual_id: str | None = None,
        virtual_type: str | None = None,
        virtual_object: str | None = None,
        virtual_field: str | None = None,
        length: int | None = None,
        minimum_length: int | None = None,
        precision: int | None = None,
        scale: int | None = None,
        min_value: str | None = None,
        max_value: str | None = None,
        default_value: str | None = None,
        field_format: str | None = None,
        formula: str | None = None,
        calc_display: str | None = None,
        is_allow_blank: bool | None = None,
        is_custom: bool | None = None,
        is_defined_field: bool | None = None,
        is_displayed: bool | None = None,
        is_nullable: bool | None = None,
        is_primary: bool | None = None,
        is_protected: bool | None = None,
        is_read_only: bool | None = None,
        is_tracked: bool | None = None,
        is_virtual: bool | None = None,
        create_date: RFC3339DateTime | None = None,
        edit_date: RFC3339DateTime | None = None,
        change_event: str | None = None,
        enter_event: str | None = None,
        leave_event: str | None = None,
        picklist: (
            ActWebApiModelsMetaDataSchemaPickListInfo | ActWebApiModelsMetaDataSchemaPickListInfoDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsMetaDataSchemaColumn:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given field.
            record_type_template: Value sent with the request.
            id_: Value sent with the request.
            name: Value sent with the request.
            column_name: Value sent with the request.
            record_type: Value sent with the request.
            alias_name: Value sent with the request.
            column_type: Value sent with the request.
            display_name: Value sent with the request.
            table_name: Value sent with the request.
            type_: Value sent with the request.
            data_type: Value sent with the request.
            virtual_id: Value sent with the request.
            virtual_type: Value sent with the request.
            virtual_object: Value sent with the request.
            virtual_field: Value sent with the request.
            length: Value sent with the request.
            minimum_length: Value sent with the request.
            precision: Value sent with the request.
            scale: Value sent with the request.
            min_value: Value sent with the request.
            max_value: Value sent with the request.
            default_value: Value sent with the request.
            field_format: Value sent with the request.
            formula: Gets the database calculated field expression for the column.
            calc_display: Gets the database calculated field expression for the column.
            is_allow_blank: Value sent with the request.
            is_custom: Value sent with the request.
            is_defined_field: Value sent with the request.
            is_displayed: Value sent with the request.
            is_nullable: Value sent with the request.
            is_primary: Value sent with the request.
            is_protected: Value sent with the request.
            is_read_only: Indicates this field to be readonly
            is_tracked: Value sent with the request.
            is_virtual: Value sent with the request.
            create_date: Value sent with the request.
            edit_date: Value sent with the request.
            change_event: Value sent with the request.
            enter_event: Value sent with the request.
            leave_event: Value sent with the request.
            picklist: Value sent with the request.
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
            await self._with_raw_response.metadata_info_put_field_e8_fc57_ab(
                id_template,
                record_type_template,
                id_=id_,
                name=name,
                column_name=column_name,
                record_type=record_type,
                alias_name=alias_name,
                column_type=column_type,
                display_name=display_name,
                table_name=table_name,
                type_=type_,
                data_type=data_type,
                virtual_id=virtual_id,
                virtual_type=virtual_type,
                virtual_object=virtual_object,
                virtual_field=virtual_field,
                length=length,
                minimum_length=minimum_length,
                precision=precision,
                scale=scale,
                min_value=min_value,
                max_value=max_value,
                default_value=default_value,
                field_format=field_format,
                formula=formula,
                calc_display=calc_display,
                is_allow_blank=is_allow_blank,
                is_custom=is_custom,
                is_defined_field=is_defined_field,
                is_displayed=is_displayed,
                is_nullable=is_nullable,
                is_primary=is_primary,
                is_protected=is_protected,
                is_read_only=is_read_only,
                is_tracked=is_tracked,
                is_virtual=is_virtual,
                create_date=create_date,
                edit_date=edit_date,
                change_event=change_event,
                enter_event=enter_event,
                leave_event=leave_event,
                picklist=picklist,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncMetadataInfoWithRawResponse:
        return self._with_raw_response


class MetadataInfoWithRawResponse(BaseRawResponse[RawClient, Server]):
    def metadata_info_delete_drop_down_list_796_d9_b2_d(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], MetadataInfoDeleteDropDownList796D9B2DErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given drop-down list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/metadata/drop-down/lists/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=metadata_info_delete_drop_down_list796_d9_b2_d_error_mapper,
            request_options=request_options,
        )

    def metadata_info_delete_field_96_acdbd0(
        self, record_type: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], MetadataInfoDeleteField96Acdbd0ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            id_: The unique identifier (id) for a given drop-down list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/metadata/{recordType}/fields/{id}"),
            path_params=[param[str]("recordType", record_type), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=metadata_info_delete_field96_acdbd0_error_mapper,
            request_options=request_options,
        )

    def metadata_info_delete_table_98_a5268_e(
        self, record_type: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], MetadataInfoDeleteTable98A5268EErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            record_type: The name of the custom entity to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/metadata/entities/{recordType}"),
            path_params=[param[str]("recordType", record_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=metadata_info_delete_table98_a5268_e_error_mapper,
            request_options=request_options,
        )

    def metadata_info_get_allowed_data_types_c0_bd5_f64(
        self, *, record_type: str | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsMetaDataTypeCodesEnumTypes], MetadataInfoGetAllowedDataTypesC0Bd5F64ErrorBody]:
        """Send a ``GET`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/datatypes"),
            query_params=[param[str | None]("recordType", record_type)],
            decoder=json_decoder[list[ActWebApiModelsMetaDataTypeCodesEnumTypes]],
            error_mapper=metadata_info_get_allowed_data_types_c0_bd5_f64_error_mapper,
            request_options=request_options,
        )

    def metadata_info_get_cache_refresh_2_b36_a257(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, MetadataInfoGetCacheRefresh2B36A257ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/cache-refresh"),
            decoder=empty_response,
            error_mapper=metadata_info_get_cache_refresh2_b36_a257_error_mapper,
            request_options=request_options,
        )

    def metadata_info_get_drop_down_list_e02_b587_d(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsMetaDataPicklistsDropDownList, MetadataInfoGetDropDownListE02B587DErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: A unique identifier for a field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/drop-down/lists/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[ActWebApiModelsMetaDataPicklistsDropDownList],
            error_mapper=metadata_info_get_drop_down_list_e02_b587_d_error_mapper,
            request_options=request_options,
        )

    def metadata_info_get_drop_down_lists_1_c3_e17_d1(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsMetaDataPicklistsDropDownList], MetadataInfoGetDropDownLists1C3E17D1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/drop-down/lists"),
            decoder=json_decoder[list[ActWebApiModelsMetaDataPicklistsDropDownList]],
            error_mapper=metadata_info_get_drop_down_lists1_c3_e17_d1_error_mapper,
            request_options=request_options,
        )

    def metadata_info_get_drop_down_pick_list_item_c1_e8_e2_a4(
        self, list_: str, item: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsMetaDataPicklistsDropDownPickListItem, MetadataInfoGetDropDownPickListItemC1E8E2A4ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            list_: The unique identifier (id) for a given PickList.
            item: The unique identifier (id) for a given item within a PickList.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/drop-down/lists/{list}/items/{item}"),
            path_params=[param[str]("list", list_), param[str]("item", item)],
            decoder=json_decoder[ActWebApiModelsMetaDataPicklistsDropDownPickListItem],
            error_mapper=metadata_info_get_drop_down_pick_list_item_c1_e8_e2_a4_error_mapper,
            request_options=request_options,
        )

    def metadata_info_get_drop_down_pick_list_items_452_a074_f(
        self, list_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem],
        MetadataInfoGetDropDownPickListItems452A074FErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            list_: The unique identifier (id) for a given PickList.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/drop-down/lists/{list}/items"),
            path_params=[param[str]("list", list_)],
            decoder=json_decoder[list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem]],
            error_mapper=metadata_info_get_drop_down_pick_list_items452_a074_f_error_mapper,
            request_options=request_options,
        )

    def metadata_info_get_entities_76_edef77(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsMetaDataSchemaColumn], MetadataInfoGetEntities76Edef77ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/entities"),
            decoder=json_decoder[list[ActWebApiModelsMetaDataSchemaColumn]],
            error_mapper=metadata_info_get_entities76_edef77_error_mapper,
            request_options=request_options,
        )

    def metadata_info_get_field_43_a47_ef1(
        self, record_type: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsMetaDataSchemaColumn, MetadataInfoGetField43A47Ef1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            id_: A unique identifier for a field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/{recordType}/fields/{id}"),
            path_params=[param[str]("recordType", record_type), param[str]("id", id_)],
            decoder=json_decoder[ActWebApiModelsMetaDataSchemaColumn],
            error_mapper=metadata_info_get_field43_a47_ef1_error_mapper,
            request_options=request_options,
        )

    def metadata_info_get_field_76332063(
        self, *, show_all: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsMetaDataSchemaColumn, MetadataInfoGetField76332063ErrorBody]:
        """Send a ``GET`` request.

        Args:
            show_all: This defines if it only shows customizable (false) metadata or visible (true) metadata
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/fields"),
            query_params=[param[bool | None]("showAll", show_all)],
            decoder=json_decoder[ActWebApiModelsMetaDataSchemaColumn],
            error_mapper=metadata_info_get_field76332063_error_mapper,
            request_options=request_options,
        )

    def metadata_info_get_field_92_e2951_a(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsMetaDataSchemaColumn, MetadataInfoGetField92E2951AErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: A unique identifier for a field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/fields/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=json_decoder[ActWebApiModelsMetaDataSchemaColumn],
            error_mapper=metadata_info_get_field92_e2951_a_error_mapper,
            request_options=request_options,
        )

    def metadata_info_get_fields_387_ca408(
        self, record_type: str, *, show_all: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsMetaDataSchemaColumn], MetadataInfoGetFields387Ca408ErrorBody]:
        """Send a ``GET`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            show_all: This defines if it only shows customizable (false) metadata or visible (true) metadata
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/{recordType}/fields"),
            path_params=[param[str]("recordType", record_type)],
            query_params=[param[bool | None]("showAll", show_all)],
            decoder=json_decoder[list[ActWebApiModelsMetaDataSchemaColumn]],
            error_mapper=metadata_info_get_fields387_ca408_error_mapper,
            request_options=request_options,
        )

    def metadata_info_get_picklist_0_eaac225(
        self,
        id_: str,
        record_type: str,
        *,
        show_all: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsMetaDataPicklistsPickList, MetadataInfoGetPicklist0Eaac225ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: A unique identifier for a field.
            record_type: Specifies the core mutable types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            show_all: This defines if it only shows customizable (false) metadata or visible (true) metadata
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/{recordType}/picklists/{id}"),
            path_params=[param[str]("id", id_), param[str]("recordType", record_type)],
            query_params=[param[bool | None]("showAll", show_all)],
            decoder=json_decoder[ActWebApiModelsMetaDataPicklistsPickList],
            error_mapper=metadata_info_get_picklist0_eaac225_error_mapper,
            request_options=request_options,
        )

    def metadata_info_get_picklists_8295_bdc6(
        self, record_type: str, *, show_all: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsMetaDataPicklistsPickList], MetadataInfoGetPicklists8295Bdc6ErrorBody]:
        """Send a ``GET`` request.

        Args:
            record_type: Specifies the core mutable types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            show_all: This defines if it only shows customizable (false) metadata or visible (true) metadata
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/{recordType}/picklists"),
            path_params=[param[str]("recordType", record_type)],
            query_params=[param[bool | None]("showAll", show_all)],
            decoder=json_decoder[list[ActWebApiModelsMetaDataPicklistsPickList]],
            error_mapper=metadata_info_get_picklists8295_bdc6_error_mapper,
            request_options=request_options,
        )

    def metadata_info_post_cache_refresh_d813_a0_e2(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, MetadataInfoPostCacheRefreshD813A0E2ErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/cache-refresh"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=empty_response,
            error_mapper=metadata_info_post_cache_refresh_d813_a0_e2_error_mapper,
            request_options=request_options,
        )

    def metadata_info_post_drop_down_list_15_b36751(
        self,
        name: str,
        type_: TypeActWebApiMetadataInfoApiOrStr,
        *,
        description: str | None = None,
        is_editable: bool | None = None,
        is_auto_insert: bool | None = None,
        items: (
            list[
                (
                    ActWebApiModelsMetaDataPicklistsDropDownPickListItem
                    | ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict
                )
            ]
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsMetaDataPicklistsDropDownList, MetadataInfoPostDropDownList15B36751ErrorBody]:
        """Send a ``POST`` request.

        Args:
            name: Gets or sets the name of the PickList.
            type_: The picklist data type.
            description: Gets or sets the description of the PickList.
            is_editable: Defines if the picklist is editable.
            is_auto_insert: Defines if the picklist can create new items.
            items: Picklist Items
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/metadata/drop-down/lists"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str]("name", name),
                param[TypeActWebApiMetadataInfoApiOrStr]("type", type_),
                param[str | None]("description", description),
                param[bool | None]("isEditable", is_editable),
                param[bool | None]("isAutoInsert", is_auto_insert),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsMetaDataPicklistsDropDownPickListItem
                                | ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict
                            )
                        ]
                        | None
                    )
                ]("items", items),
            ),
            decoder=json_decoder[ActWebApiModelsMetaDataPicklistsDropDownList],
            error_mapper=metadata_info_post_drop_down_list15_b36751_error_mapper,
            request_options=request_options,
        )

    def metadata_info_post_field_ad1_fa9_c5(
        self,
        record_type: str,
        name: str,
        type_: TypeYesNoOrStr,
        *,
        length: int | None = None,
        precision: int | None = None,
        scale: int | None = None,
        default_value: str | None = None,
        field_format: str | None = None,
        is_primary: bool | None = None,
        is_allow_blank: bool | None = None,
        is_tracked: bool | None = None,
        change_event: str | None = None,
        enter_event: str | None = None,
        leave_event: str | None = None,
        picklist: (
            ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdf
            | ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdfDict
            | None
        ) = None,
        calculated: (
            ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkw
            | ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkwDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsMetaDataSchemaNewColumn, MetadataInfoPostFieldAd1Fa9C5ErrorBody]:
        """Send a ``POST`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            name: The database column alias or display name.
            type_: The Act! field data type.
            length: The size of the data type
            precision: Precision is the number of digits in a number
            scale: Scale is the number of digits to the right of the decimal point in a number
            default_value: The default value of the field if nothing is provided.
            field_format: Defines a specific format for this field.
            is_primary: Primary fields are copied when duplicating the record.
            is_allow_blank: Indicates that this field will be a required field or not
            is_tracked: Indicates that this field will track changes
            change_event: Sets up a change event trigger.
            enter_event: Sets up a change event trigger.
            leave_event: Sets up a change event trigger.
            picklist: Provides a drop-down list of the items avaiable for this column
            calculated: Calculated Field
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/metadata/{recordType}/fields"),
            path_params=[param[str]("recordType", record_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str]("name", name),
                param[TypeYesNoOrStr]("type", type_),
                param[int | None]("length", length),
                param[int | None]("precision", precision),
                param[int | None]("scale", scale),
                param[str | None]("defaultValue", default_value),
                param[str | None]("fieldFormat", field_format),
                param[bool | None]("isPrimary", is_primary),
                param[bool | None]("isAllowBlank", is_allow_blank),
                param[bool | None]("isTracked", is_tracked),
                param[str | None]("changeEvent", change_event),
                param[str | None]("enterEvent", enter_event),
                param[str | None]("leaveEvent", leave_event),
                param[
                    (
                        ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdf
                        | ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdfDict
                        | None
                    )
                ]("picklist", picklist),
                param[
                    (
                        ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkw
                        | ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkwDict
                        | None
                    )
                ]("calculated", calculated),
            ),
            decoder=json_decoder[ActWebApiModelsMetaDataSchemaNewColumn],
            error_mapper=metadata_info_post_field_ad1_fa9_c5_error_mapper,
            request_options=request_options,
        )

    def metadata_info_post_table_6_abdbd3_a(
        self,
        name: str,
        display_name: str,
        *,
        description: str | None = None,
        is_define_field: bool | None = None,
        parent_entities: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsMetaDataSchemaEntity, MetadataInfoPostTable6Abdbd3AErrorBody]:
        """Send a ``POST`` request.

        Args:
            name: The technical name of the custom table. Becomes the physical table CUST_&lt;NAME&gt; and primary key
                &lt;NAME&gt;ID (normalized to upper case). Letters, digits, and underscores only; must begin with a
                letter or underscore. Maximum 27 characters (the framework prepends a 5-character "CUST_" prefix).
            display_name: The user-facing display name of the custom table (the APC tab label). Stored verbatim. Maximum
                32 characters.
            description: An optional description of the custom table. Maximum 128 characters.
            is_define_field: Indicates whether the custom table is visible in the Define Fields UI.
            parent_entities: Optional parent entities to link this custom table to: Contacts, Groups, Companies,
                Opportunities. When empty, a standalone top-level custom table is created; otherwise a sub-entity is
                created with a many-to-many junction table to each named parent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/metadata/entities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str]("name", name),
                param[str]("displayName", display_name),
                param[str | None]("description", description),
                param[bool | None]("isDefineField", is_define_field),
                param[list[str] | None]("parentEntities", parent_entities),
            ),
            decoder=json_decoder[ActWebApiModelsMetaDataSchemaEntity],
            error_mapper=metadata_info_post_table6_abdbd3_a_error_mapper,
            request_options=request_options,
        )

    def metadata_info_put_drop_down_list_235230_b0(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        type_: str | None = None,
        is_editable: bool | None = None,
        is_auto_insert: bool | None = None,
        description: str | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        items: (
            list[
                (
                    ActWebApiModelsMetaDataPicklistsDropDownPickListItem
                    | ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict
                )
            ]
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsMetaDataPicklistsDropDownList, MetadataInfoPutDropDownList235230B0ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given drop-down list.
            id_: Gets the unique identifier of the PickList object.
            name: Gets or sets the name of the PickList.
            type_: Gets or sets the name of the PickList.
            is_editable: Indicates that the drop-down will allow editing.
            is_auto_insert: Indicates that the drop-down will allow multiple item selection.
            description: Gets or sets the description of the PickList.
            created: Gets the creation date of the PickList object.
            edited: Gets the edit date of the PickList object.
            items: List of drop-down list items that are associated to this drop-down list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/metadata/drop-down/lists/{id}"),
            path_params=[param[str]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("type", type_),
                param[bool | None]("isEditable", is_editable),
                param[bool | None]("isAutoInsert", is_auto_insert),
                param[str | None]("description", description),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsMetaDataPicklistsDropDownPickListItem
                                | ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict
                            )
                        ]
                        | None
                    )
                ]("items", items),
            ),
            decoder=json_decoder[ActWebApiModelsMetaDataPicklistsDropDownList],
            error_mapper=metadata_info_put_drop_down_list235230_b0_error_mapper,
            request_options=request_options,
        )

    def metadata_info_put_field_e8_fc57_ab(
        self,
        id_template: str,
        record_type_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        column_name: str | None = None,
        record_type: str | None = None,
        alias_name: str | None = None,
        column_type: str | None = None,
        display_name: str | None = None,
        table_name: str | None = None,
        type_: str | None = None,
        data_type: str | None = None,
        virtual_id: str | None = None,
        virtual_type: str | None = None,
        virtual_object: str | None = None,
        virtual_field: str | None = None,
        length: int | None = None,
        minimum_length: int | None = None,
        precision: int | None = None,
        scale: int | None = None,
        min_value: str | None = None,
        max_value: str | None = None,
        default_value: str | None = None,
        field_format: str | None = None,
        formula: str | None = None,
        calc_display: str | None = None,
        is_allow_blank: bool | None = None,
        is_custom: bool | None = None,
        is_defined_field: bool | None = None,
        is_displayed: bool | None = None,
        is_nullable: bool | None = None,
        is_primary: bool | None = None,
        is_protected: bool | None = None,
        is_read_only: bool | None = None,
        is_tracked: bool | None = None,
        is_virtual: bool | None = None,
        create_date: RFC3339DateTime | None = None,
        edit_date: RFC3339DateTime | None = None,
        change_event: str | None = None,
        enter_event: str | None = None,
        leave_event: str | None = None,
        picklist: (
            ActWebApiModelsMetaDataSchemaPickListInfo | ActWebApiModelsMetaDataSchemaPickListInfoDict | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsMetaDataSchemaColumn, MetadataInfoPutFieldE8Fc57AbErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given field.
            record_type_template: Value sent with the request.
            id_: Value sent with the request.
            name: Value sent with the request.
            column_name: Value sent with the request.
            record_type: Value sent with the request.
            alias_name: Value sent with the request.
            column_type: Value sent with the request.
            display_name: Value sent with the request.
            table_name: Value sent with the request.
            type_: Value sent with the request.
            data_type: Value sent with the request.
            virtual_id: Value sent with the request.
            virtual_type: Value sent with the request.
            virtual_object: Value sent with the request.
            virtual_field: Value sent with the request.
            length: Value sent with the request.
            minimum_length: Value sent with the request.
            precision: Value sent with the request.
            scale: Value sent with the request.
            min_value: Value sent with the request.
            max_value: Value sent with the request.
            default_value: Value sent with the request.
            field_format: Value sent with the request.
            formula: Gets the database calculated field expression for the column.
            calc_display: Gets the database calculated field expression for the column.
            is_allow_blank: Value sent with the request.
            is_custom: Value sent with the request.
            is_defined_field: Value sent with the request.
            is_displayed: Value sent with the request.
            is_nullable: Value sent with the request.
            is_primary: Value sent with the request.
            is_protected: Value sent with the request.
            is_read_only: Indicates this field to be readonly
            is_tracked: Value sent with the request.
            is_virtual: Value sent with the request.
            create_date: Value sent with the request.
            edit_date: Value sent with the request.
            change_event: Value sent with the request.
            enter_event: Value sent with the request.
            leave_event: Value sent with the request.
            picklist: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/metadata/{recordType}/fields/{id}"),
            path_params=[param[str]("id", id_template), param[str]("recordType", record_type_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("columnName", column_name),
                param[str | None]("recordType", record_type),
                param[str | None]("aliasName", alias_name),
                param[str | None]("columnType", column_type),
                param[str | None]("displayName", display_name),
                param[str | None]("tableName", table_name),
                param[str | None]("type", type_),
                param[str | None]("dataType", data_type),
                param[str | None]("virtualId", virtual_id),
                param[str | None]("virtualType", virtual_type),
                param[str | None]("virtualObject", virtual_object),
                param[str | None]("virtualField", virtual_field),
                param[int | None]("length", length),
                param[int | None]("minimumLength", minimum_length),
                param[int | None]("precision", precision),
                param[int | None]("scale", scale),
                param[str | None]("minValue", min_value),
                param[str | None]("maxValue", max_value),
                param[str | None]("defaultValue", default_value),
                param[str | None]("fieldFormat", field_format),
                param[str | None]("formula", formula),
                param[str | None]("calcDisplay", calc_display),
                param[bool | None]("isAllowBlank", is_allow_blank),
                param[bool | None]("isCustom", is_custom),
                param[bool | None]("isDefinedField", is_defined_field),
                param[bool | None]("isDisplayed", is_displayed),
                param[bool | None]("isNullable", is_nullable),
                param[bool | None]("isPrimary", is_primary),
                param[bool | None]("isProtected", is_protected),
                param[bool | None]("isReadOnly", is_read_only),
                param[bool | None]("isTracked", is_tracked),
                param[bool | None]("isVirtual", is_virtual),
                param[RFC3339DateTime | None]("createDate", create_date),
                param[RFC3339DateTime | None]("editDate", edit_date),
                param[str | None]("changeEvent", change_event),
                param[str | None]("enterEvent", enter_event),
                param[str | None]("leaveEvent", leave_event),
                param[ActWebApiModelsMetaDataSchemaPickListInfo | ActWebApiModelsMetaDataSchemaPickListInfoDict | None](
                    "picklist", picklist
                ),
            ),
            decoder=json_decoder[ActWebApiModelsMetaDataSchemaColumn],
            error_mapper=metadata_info_put_field_e8_fc57_ab_error_mapper,
            request_options=request_options,
        )


class AsyncMetadataInfoWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def metadata_info_delete_drop_down_list_796_d9_b2_d(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], MetadataInfoDeleteDropDownList796D9B2DErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given drop-down list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/metadata/drop-down/lists/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=metadata_info_delete_drop_down_list796_d9_b2_d_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_delete_field_96_acdbd0(
        self, record_type: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], MetadataInfoDeleteField96Acdbd0ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            id_: The unique identifier (id) for a given drop-down list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/metadata/{recordType}/fields/{id}"),
            path_params=[param[str]("recordType", record_type), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=metadata_info_delete_field96_acdbd0_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_delete_table_98_a5268_e(
        self, record_type: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], MetadataInfoDeleteTable98A5268EErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            record_type: The name of the custom entity to delete.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/metadata/entities/{recordType}"),
            path_params=[param[str]("recordType", record_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=metadata_info_delete_table98_a5268_e_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_get_allowed_data_types_c0_bd5_f64(
        self, *, record_type: str | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsMetaDataTypeCodesEnumTypes], MetadataInfoGetAllowedDataTypesC0Bd5F64ErrorBody]:
        """Send a ``GET`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/datatypes"),
            query_params=[param[str | None]("recordType", record_type)],
            decoder=async_json_decoder[list[ActWebApiModelsMetaDataTypeCodesEnumTypes]],
            error_mapper=metadata_info_get_allowed_data_types_c0_bd5_f64_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_get_cache_refresh_2_b36_a257(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, MetadataInfoGetCacheRefresh2B36A257ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/cache-refresh"),
            decoder=async_empty_response,
            error_mapper=metadata_info_get_cache_refresh2_b36_a257_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_get_drop_down_list_e02_b587_d(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsMetaDataPicklistsDropDownList, MetadataInfoGetDropDownListE02B587DErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: A unique identifier for a field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/drop-down/lists/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[ActWebApiModelsMetaDataPicklistsDropDownList],
            error_mapper=metadata_info_get_drop_down_list_e02_b587_d_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_get_drop_down_lists_1_c3_e17_d1(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsMetaDataPicklistsDropDownList], MetadataInfoGetDropDownLists1C3E17D1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/drop-down/lists"),
            decoder=async_json_decoder[list[ActWebApiModelsMetaDataPicklistsDropDownList]],
            error_mapper=metadata_info_get_drop_down_lists1_c3_e17_d1_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_get_drop_down_pick_list_item_c1_e8_e2_a4(
        self, list_: str, item: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsMetaDataPicklistsDropDownPickListItem, MetadataInfoGetDropDownPickListItemC1E8E2A4ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            list_: The unique identifier (id) for a given PickList.
            item: The unique identifier (id) for a given item within a PickList.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/drop-down/lists/{list}/items/{item}"),
            path_params=[param[str]("list", list_), param[str]("item", item)],
            decoder=async_json_decoder[ActWebApiModelsMetaDataPicklistsDropDownPickListItem],
            error_mapper=metadata_info_get_drop_down_pick_list_item_c1_e8_e2_a4_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_get_drop_down_pick_list_items_452_a074_f(
        self, list_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem],
        MetadataInfoGetDropDownPickListItems452A074FErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            list_: The unique identifier (id) for a given PickList.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/drop-down/lists/{list}/items"),
            path_params=[param[str]("list", list_)],
            decoder=async_json_decoder[list[ActWebApiModelsMetaDataPicklistsDropDownPickListItem]],
            error_mapper=metadata_info_get_drop_down_pick_list_items452_a074_f_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_get_entities_76_edef77(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsMetaDataSchemaColumn], MetadataInfoGetEntities76Edef77ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/entities"),
            decoder=async_json_decoder[list[ActWebApiModelsMetaDataSchemaColumn]],
            error_mapper=metadata_info_get_entities76_edef77_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_get_field_43_a47_ef1(
        self, record_type: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsMetaDataSchemaColumn, MetadataInfoGetField43A47Ef1ErrorBody]:
        """Send a ``GET`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            id_: A unique identifier for a field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/{recordType}/fields/{id}"),
            path_params=[param[str]("recordType", record_type), param[str]("id", id_)],
            decoder=async_json_decoder[ActWebApiModelsMetaDataSchemaColumn],
            error_mapper=metadata_info_get_field43_a47_ef1_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_get_field_76332063(
        self, *, show_all: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsMetaDataSchemaColumn, MetadataInfoGetField76332063ErrorBody]:
        """Send a ``GET`` request.

        Args:
            show_all: This defines if it only shows customizable (false) metadata or visible (true) metadata
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/fields"),
            query_params=[param[bool | None]("showAll", show_all)],
            decoder=async_json_decoder[ActWebApiModelsMetaDataSchemaColumn],
            error_mapper=metadata_info_get_field76332063_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_get_field_92_e2951_a(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsMetaDataSchemaColumn, MetadataInfoGetField92E2951AErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: A unique identifier for a field.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/fields/{id}"),
            path_params=[param[str]("id", id_)],
            decoder=async_json_decoder[ActWebApiModelsMetaDataSchemaColumn],
            error_mapper=metadata_info_get_field92_e2951_a_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_get_fields_387_ca408(
        self,
        record_type: str,
        *,
        show_all: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsMetaDataSchemaColumn], MetadataInfoGetFields387Ca408ErrorBody]:
        """Send a ``GET`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            show_all: This defines if it only shows customizable (false) metadata or visible (true) metadata
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/{recordType}/fields"),
            path_params=[param[str]("recordType", record_type)],
            query_params=[param[bool | None]("showAll", show_all)],
            decoder=async_json_decoder[list[ActWebApiModelsMetaDataSchemaColumn]],
            error_mapper=metadata_info_get_fields387_ca408_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_get_picklist_0_eaac225(
        self,
        id_: str,
        record_type: str,
        *,
        show_all: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsMetaDataPicklistsPickList, MetadataInfoGetPicklist0Eaac225ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: A unique identifier for a field.
            record_type: Specifies the core mutable types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            show_all: This defines if it only shows customizable (false) metadata or visible (true) metadata
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/{recordType}/picklists/{id}"),
            path_params=[param[str]("id", id_), param[str]("recordType", record_type)],
            query_params=[param[bool | None]("showAll", show_all)],
            decoder=async_json_decoder[ActWebApiModelsMetaDataPicklistsPickList],
            error_mapper=metadata_info_get_picklist0_eaac225_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_get_picklists_8295_bdc6(
        self,
        record_type: str,
        *,
        show_all: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsMetaDataPicklistsPickList], MetadataInfoGetPicklists8295Bdc6ErrorBody]:
        """Send a ``GET`` request.

        Args:
            record_type: Specifies the core mutable types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            show_all: This defines if it only shows customizable (false) metadata or visible (true) metadata
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/metadata/{recordType}/picklists"),
            path_params=[param[str]("recordType", record_type)],
            query_params=[param[bool | None]("showAll", show_all)],
            decoder=async_json_decoder[list[ActWebApiModelsMetaDataPicklistsPickList]],
            error_mapper=metadata_info_get_picklists8295_bdc6_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_post_cache_refresh_d813_a0_e2(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, MetadataInfoPostCacheRefreshD813A0E2ErrorBody]:
        """Send a ``POST`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/cache-refresh"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_empty_response,
            error_mapper=metadata_info_post_cache_refresh_d813_a0_e2_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_post_drop_down_list_15_b36751(
        self,
        name: str,
        type_: TypeActWebApiMetadataInfoApiOrStr,
        *,
        description: str | None = None,
        is_editable: bool | None = None,
        is_auto_insert: bool | None = None,
        items: (
            list[
                (
                    ActWebApiModelsMetaDataPicklistsDropDownPickListItem
                    | ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict
                )
            ]
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsMetaDataPicklistsDropDownList, MetadataInfoPostDropDownList15B36751ErrorBody]:
        """Send a ``POST`` request.

        Args:
            name: Gets or sets the name of the PickList.
            type_: The picklist data type.
            description: Gets or sets the description of the PickList.
            is_editable: Defines if the picklist is editable.
            is_auto_insert: Defines if the picklist can create new items.
            items: Picklist Items
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/metadata/drop-down/lists"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str]("name", name),
                param[TypeActWebApiMetadataInfoApiOrStr]("type", type_),
                param[str | None]("description", description),
                param[bool | None]("isEditable", is_editable),
                param[bool | None]("isAutoInsert", is_auto_insert),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsMetaDataPicklistsDropDownPickListItem
                                | ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict
                            )
                        ]
                        | None
                    )
                ]("items", items),
            ),
            decoder=async_json_decoder[ActWebApiModelsMetaDataPicklistsDropDownList],
            error_mapper=metadata_info_post_drop_down_list15_b36751_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_post_field_ad1_fa9_c5(
        self,
        record_type: str,
        name: str,
        type_: TypeYesNoOrStr,
        *,
        length: int | None = None,
        precision: int | None = None,
        scale: int | None = None,
        default_value: str | None = None,
        field_format: str | None = None,
        is_primary: bool | None = None,
        is_allow_blank: bool | None = None,
        is_tracked: bool | None = None,
        change_event: str | None = None,
        enter_event: str | None = None,
        leave_event: str | None = None,
        picklist: (
            ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdf
            | ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdfDict
            | None
        ) = None,
        calculated: (
            ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkw
            | ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkwDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsMetaDataSchemaNewColumn, MetadataInfoPostFieldAd1Fa9C5ErrorBody]:
        """Send a ``POST`` request.

        Args:
            record_type: Specifies the core mutable record types within the ACT! application (Company, Contact, Group,
                Opportunity, Product or any custom entity name).
            name: The database column alias or display name.
            type_: The Act! field data type.
            length: The size of the data type
            precision: Precision is the number of digits in a number
            scale: Scale is the number of digits to the right of the decimal point in a number
            default_value: The default value of the field if nothing is provided.
            field_format: Defines a specific format for this field.
            is_primary: Primary fields are copied when duplicating the record.
            is_allow_blank: Indicates that this field will be a required field or not
            is_tracked: Indicates that this field will track changes
            change_event: Sets up a change event trigger.
            enter_event: Sets up a change event trigger.
            leave_event: Sets up a change event trigger.
            picklist: Provides a drop-down list of the items avaiable for this column
            calculated: Calculated Field
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/metadata/{recordType}/fields"),
            path_params=[param[str]("recordType", record_type)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str]("name", name),
                param[TypeYesNoOrStr]("type", type_),
                param[int | None]("length", length),
                param[int | None]("precision", precision),
                param[int | None]("scale", scale),
                param[str | None]("defaultValue", default_value),
                param[str | None]("fieldFormat", field_format),
                param[bool | None]("isPrimary", is_primary),
                param[bool | None]("isAllowBlank", is_allow_blank),
                param[bool | None]("isTracked", is_tracked),
                param[str | None]("changeEvent", change_event),
                param[str | None]("enterEvent", enter_event),
                param[str | None]("leaveEvent", leave_event),
                param[
                    (
                        ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdf
                        | ActWebApiModelsMetaDataSchemaAssignPicklistVariantAtrbdfDict
                        | None
                    )
                ]("picklist", picklist),
                param[
                    (
                        ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkw
                        | ActWebApiModelsMetaDataSchemaFieldBehaviorVariantQglvkwDict
                        | None
                    )
                ]("calculated", calculated),
            ),
            decoder=async_json_decoder[ActWebApiModelsMetaDataSchemaNewColumn],
            error_mapper=metadata_info_post_field_ad1_fa9_c5_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_post_table_6_abdbd3_a(
        self,
        name: str,
        display_name: str,
        *,
        description: str | None = None,
        is_define_field: bool | None = None,
        parent_entities: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsMetaDataSchemaEntity, MetadataInfoPostTable6Abdbd3AErrorBody]:
        """Send a ``POST`` request.

        Args:
            name: The technical name of the custom table. Becomes the physical table CUST_&lt;NAME&gt; and primary key
                &lt;NAME&gt;ID (normalized to upper case). Letters, digits, and underscores only; must begin with a
                letter or underscore. Maximum 27 characters (the framework prepends a 5-character "CUST_" prefix).
            display_name: The user-facing display name of the custom table (the APC tab label). Stored verbatim. Maximum
                32 characters.
            description: An optional description of the custom table. Maximum 128 characters.
            is_define_field: Indicates whether the custom table is visible in the Define Fields UI.
            parent_entities: Optional parent entities to link this custom table to: Contacts, Groups, Companies,
                Opportunities. When empty, a standalone top-level custom table is created; otherwise a sub-entity is
                created with a many-to-many junction table to each named parent.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/metadata/entities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str]("name", name),
                param[str]("displayName", display_name),
                param[str | None]("description", description),
                param[bool | None]("isDefineField", is_define_field),
                param[list[str] | None]("parentEntities", parent_entities),
            ),
            decoder=async_json_decoder[ActWebApiModelsMetaDataSchemaEntity],
            error_mapper=metadata_info_post_table6_abdbd3_a_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_put_drop_down_list_235230_b0(
        self,
        id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        type_: str | None = None,
        is_editable: bool | None = None,
        is_auto_insert: bool | None = None,
        description: str | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        items: (
            list[
                (
                    ActWebApiModelsMetaDataPicklistsDropDownPickListItem
                    | ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict
                )
            ]
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsMetaDataPicklistsDropDownList, MetadataInfoPutDropDownList235230B0ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given drop-down list.
            id_: Gets the unique identifier of the PickList object.
            name: Gets or sets the name of the PickList.
            type_: Gets or sets the name of the PickList.
            is_editable: Indicates that the drop-down will allow editing.
            is_auto_insert: Indicates that the drop-down will allow multiple item selection.
            description: Gets or sets the description of the PickList.
            created: Gets the creation date of the PickList object.
            edited: Gets the edit date of the PickList object.
            items: List of drop-down list items that are associated to this drop-down list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/metadata/drop-down/lists/{id}"),
            path_params=[param[str]("id", id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("type", type_),
                param[bool | None]("isEditable", is_editable),
                param[bool | None]("isAutoInsert", is_auto_insert),
                param[str | None]("description", description),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsMetaDataPicklistsDropDownPickListItem
                                | ActWebApiModelsMetaDataPicklistsDropDownPickListItemDict
                            )
                        ]
                        | None
                    )
                ]("items", items),
            ),
            decoder=async_json_decoder[ActWebApiModelsMetaDataPicklistsDropDownList],
            error_mapper=metadata_info_put_drop_down_list235230_b0_error_mapper,
            request_options=request_options,
        )

    async def metadata_info_put_field_e8_fc57_ab(
        self,
        id_template: str,
        record_type_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        column_name: str | None = None,
        record_type: str | None = None,
        alias_name: str | None = None,
        column_type: str | None = None,
        display_name: str | None = None,
        table_name: str | None = None,
        type_: str | None = None,
        data_type: str | None = None,
        virtual_id: str | None = None,
        virtual_type: str | None = None,
        virtual_object: str | None = None,
        virtual_field: str | None = None,
        length: int | None = None,
        minimum_length: int | None = None,
        precision: int | None = None,
        scale: int | None = None,
        min_value: str | None = None,
        max_value: str | None = None,
        default_value: str | None = None,
        field_format: str | None = None,
        formula: str | None = None,
        calc_display: str | None = None,
        is_allow_blank: bool | None = None,
        is_custom: bool | None = None,
        is_defined_field: bool | None = None,
        is_displayed: bool | None = None,
        is_nullable: bool | None = None,
        is_primary: bool | None = None,
        is_protected: bool | None = None,
        is_read_only: bool | None = None,
        is_tracked: bool | None = None,
        is_virtual: bool | None = None,
        create_date: RFC3339DateTime | None = None,
        edit_date: RFC3339DateTime | None = None,
        change_event: str | None = None,
        enter_event: str | None = None,
        leave_event: str | None = None,
        picklist: (
            ActWebApiModelsMetaDataSchemaPickListInfo | ActWebApiModelsMetaDataSchemaPickListInfoDict | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsMetaDataSchemaColumn, MetadataInfoPutFieldE8Fc57AbErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given field.
            record_type_template: Value sent with the request.
            id_: Value sent with the request.
            name: Value sent with the request.
            column_name: Value sent with the request.
            record_type: Value sent with the request.
            alias_name: Value sent with the request.
            column_type: Value sent with the request.
            display_name: Value sent with the request.
            table_name: Value sent with the request.
            type_: Value sent with the request.
            data_type: Value sent with the request.
            virtual_id: Value sent with the request.
            virtual_type: Value sent with the request.
            virtual_object: Value sent with the request.
            virtual_field: Value sent with the request.
            length: Value sent with the request.
            minimum_length: Value sent with the request.
            precision: Value sent with the request.
            scale: Value sent with the request.
            min_value: Value sent with the request.
            max_value: Value sent with the request.
            default_value: Value sent with the request.
            field_format: Value sent with the request.
            formula: Gets the database calculated field expression for the column.
            calc_display: Gets the database calculated field expression for the column.
            is_allow_blank: Value sent with the request.
            is_custom: Value sent with the request.
            is_defined_field: Value sent with the request.
            is_displayed: Value sent with the request.
            is_nullable: Value sent with the request.
            is_primary: Value sent with the request.
            is_protected: Value sent with the request.
            is_read_only: Indicates this field to be readonly
            is_tracked: Value sent with the request.
            is_virtual: Value sent with the request.
            create_date: Value sent with the request.
            edit_date: Value sent with the request.
            change_event: Value sent with the request.
            enter_event: Value sent with the request.
            leave_event: Value sent with the request.
            picklist: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/metadata/{recordType}/fields/{id}"),
            path_params=[param[str]("id", id_template), param[str]("recordType", record_type_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("columnName", column_name),
                param[str | None]("recordType", record_type),
                param[str | None]("aliasName", alias_name),
                param[str | None]("columnType", column_type),
                param[str | None]("displayName", display_name),
                param[str | None]("tableName", table_name),
                param[str | None]("type", type_),
                param[str | None]("dataType", data_type),
                param[str | None]("virtualId", virtual_id),
                param[str | None]("virtualType", virtual_type),
                param[str | None]("virtualObject", virtual_object),
                param[str | None]("virtualField", virtual_field),
                param[int | None]("length", length),
                param[int | None]("minimumLength", minimum_length),
                param[int | None]("precision", precision),
                param[int | None]("scale", scale),
                param[str | None]("minValue", min_value),
                param[str | None]("maxValue", max_value),
                param[str | None]("defaultValue", default_value),
                param[str | None]("fieldFormat", field_format),
                param[str | None]("formula", formula),
                param[str | None]("calcDisplay", calc_display),
                param[bool | None]("isAllowBlank", is_allow_blank),
                param[bool | None]("isCustom", is_custom),
                param[bool | None]("isDefinedField", is_defined_field),
                param[bool | None]("isDisplayed", is_displayed),
                param[bool | None]("isNullable", is_nullable),
                param[bool | None]("isPrimary", is_primary),
                param[bool | None]("isProtected", is_protected),
                param[bool | None]("isReadOnly", is_read_only),
                param[bool | None]("isTracked", is_tracked),
                param[bool | None]("isVirtual", is_virtual),
                param[RFC3339DateTime | None]("createDate", create_date),
                param[RFC3339DateTime | None]("editDate", edit_date),
                param[str | None]("changeEvent", change_event),
                param[str | None]("enterEvent", enter_event),
                param[str | None]("leaveEvent", leave_event),
                param[ActWebApiModelsMetaDataSchemaPickListInfo | ActWebApiModelsMetaDataSchemaPickListInfoDict | None](
                    "picklist", picklist
                ),
            ),
            decoder=async_json_decoder[ActWebApiModelsMetaDataSchemaColumn],
            error_mapper=metadata_info_put_field_e8_fc57_ab_error_mapper,
            request_options=request_options,
        )
