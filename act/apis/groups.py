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
    json_body,
    json_decoder,
    param,
    unwrap,
)
from ..errors.groups_delete_associated_groups_from_contact_cfef8_edf_error import (
    GroupsDeleteAssociatedGroupsFromContactCfef8EdfErrorBody,
    groups_delete_associated_groups_from_contact_cfef8_edf_error_mapper,
)
from ..errors.groups_delete_associated_groups_from_contact_d64_a54_e1_error import (
    GroupsDeleteAssociatedGroupsFromContactD64A54E1ErrorBody,
    groups_delete_associated_groups_from_contact_d64_a54_e1_error_mapper,
)
from ..errors.groups_delete_associated_groups_from_opportunity4_a000_b6_e_error import (
    GroupsDeleteAssociatedGroupsFromOpportunity4A000B6EErrorBody,
    groups_delete_associated_groups_from_opportunity4_a000_b6_e_error_mapper,
)
from ..errors.groups_delete_associated_groups_from_opportunity678469_a3_error import (
    GroupsDeleteAssociatedGroupsFromOpportunity678469A3ErrorBody,
    groups_delete_associated_groups_from_opportunity678469_a3_error_mapper,
)
from ..errors.groups_delete_group26_d17601_error import (
    GroupsDeleteGroup26D17601ErrorBody,
    groups_delete_group26_d17601_error_mapper,
)
from ..errors.groups_get_associated_groups_from_contact584_d5498_error import (
    GroupsGetAssociatedGroupsFromContact584D5498ErrorBody,
    groups_get_associated_groups_from_contact584_d5498_error_mapper,
)
from ..errors.groups_get_associated_groups_from_custom_entity2_b27_d8_f3_error import (
    GroupsGetAssociatedGroupsFromCustomEntity2B27D8F3ErrorBody,
    groups_get_associated_groups_from_custom_entity2_b27_d8_f3_error_mapper,
)
from ..errors.groups_get_associated_groups_from_group163_d567_e_error import (
    GroupsGetAssociatedGroupsFromGroup163D567EErrorBody,
    groups_get_associated_groups_from_group163_d567_e_error_mapper,
)
from ..errors.groups_get_associated_groups_from_opportunity_b7851_ae9_error import (
    GroupsGetAssociatedGroupsFromOpportunityB7851Ae9ErrorBody,
    groups_get_associated_groups_from_opportunity_b7851_ae9_error_mapper,
)
from ..errors.groups_get_dynamic_list_criteria02_b7_b98_d_error import (
    GroupsGetDynamicListCriteria02B7B98DErrorBody,
    groups_get_dynamic_list_criteria02_b7_b98_d_error_mapper,
)
from ..errors.groups_get_dynamic_list_criteria_metadata5_f31_c879_error import (
    GroupsGetDynamicListCriteriaMetadata5F31C879ErrorBody,
    groups_get_dynamic_list_criteria_metadata5_f31_c879_error_mapper,
)
from ..errors.groups_get_dynamic_list_criteria_operators199_db107_error import (
    GroupsGetDynamicListCriteriaOperators199Db107ErrorBody,
    groups_get_dynamic_list_criteria_operators199_db107_error_mapper,
)
from ..errors.groups_get_group_access_level907_b2362_error import (
    GroupsGetGroupAccessLevel907B2362ErrorBody,
    groups_get_group_access_level907_b2362_error_mapper,
)
from ..errors.groups_get_groups99_bf0_a48_error import (
    GroupsGetGroups99Bf0A48ErrorBody,
    groups_get_groups99_bf0_a48_error_mapper,
)
from ..errors.groups_get_groups_dd9_b20_f4_error import (
    GroupsGetGroupsDd9B20F4ErrorBody,
    groups_get_groups_dd9_b20_f4_error_mapper,
)
from ..errors.groups_patch_group_f19_e7730_error import (
    GroupsPatchGroupF19E7730ErrorBody,
    groups_patch_group_f19_e7730_error_mapper,
)
from ..errors.groups_post_dynamic_list_criteria_company_preview192_bfb76_error import (
    GroupsPostDynamicListCriteriaCompanyPreview192Bfb76ErrorBody,
    groups_post_dynamic_list_criteria_company_preview192_bfb76_error_mapper,
)
from ..errors.groups_post_dynamic_list_criteria_contact_preview04388_db5_error import (
    GroupsPostDynamicListCriteriaContactPreview04388Db5ErrorBody,
    groups_post_dynamic_list_criteria_contact_preview04388_db5_error_mapper,
)
from ..errors.groups_post_dynamic_list_criteria_group_preview_c2843_be4_error import (
    GroupsPostDynamicListCriteriaGroupPreviewC2843Be4ErrorBody,
    groups_post_dynamic_list_criteria_group_preview_c2843_be4_error_mapper,
)
from ..errors.groups_post_dynamic_list_criteria_opportunity_preview29303_f6_d_error import (
    GroupsPostDynamicListCriteriaOpportunityPreview29303F6DErrorBody,
    groups_post_dynamic_list_criteria_opportunity_preview29303_f6_d_error_mapper,
)
from ..errors.groups_post_dynamic_list_criteria_preview_c5992_d65_error import (
    GroupsPostDynamicListCriteriaPreviewC5992D65ErrorBody,
    groups_post_dynamic_list_criteria_preview_c5992_d65_error_mapper,
)
from ..errors.groups_post_group22_c1_ba27_error import (
    GroupsPostGroup22C1Ba27ErrorBody,
    groups_post_group22_c1_ba27_error_mapper,
)
from ..errors.groups_put_associated_groups_to_contact_a219_addd_error import (
    GroupsPutAssociatedGroupsToContactA219AdddErrorBody,
    groups_put_associated_groups_to_contact_a219_addd_error_mapper,
)
from ..errors.groups_put_associated_groups_to_contact_f74551_da_error import (
    GroupsPutAssociatedGroupsToContactF74551DaErrorBody,
    groups_put_associated_groups_to_contact_f74551_da_error_mapper,
)
from ..errors.groups_put_associated_groups_to_opportunity4_ad8_aa6_a_error import (
    GroupsPutAssociatedGroupsToOpportunity4Ad8Aa6AErrorBody,
    groups_put_associated_groups_to_opportunity4_ad8_aa6_a_error_mapper,
)
from ..errors.groups_put_associated_groups_to_opportunity7_bca2_fde_error import (
    GroupsPutAssociatedGroupsToOpportunity7Bca2FdeErrorBody,
    groups_put_associated_groups_to_opportunity7_bca2_fde_error_mapper,
)
from ..errors.groups_put_dynamic_list_criteria1_d93_bfeb_error import (
    GroupsPutDynamicListCriteria1D93BfebErrorBody,
    groups_put_dynamic_list_criteria1_d93_bfeb_error_mapper,
)
from ..errors.groups_put_group_accessors2_d0_dd7_fe_error import (
    GroupsPutGroupAccessors2D0Dd7FeErrorBody,
    groups_put_group_accessors2_d0_dd7_fe_error_mapper,
)
from ..errors.groups_put_group_feb23_d37_error import (
    GroupsPutGroupFeb23D37ErrorBody,
    groups_put_group_feb23_d37_error_mapper,
)
from ..models.act_web_api_models_address_variant_qsmirv import (
    ActWebApiModelsAddressVariantQsmirv,
    ActWebApiModelsAddressVariantQsmirvDict,
)
from ..models.act_web_api_models_companies_company_act_web_api_groups_api import (
    ActWebApiModelsCompaniesCompanyActWebApiGroupsApi,
)
from ..models.act_web_api_models_contacts_access_level import ActWebApiModelsContactsAccessLevel
from ..models.act_web_api_models_contacts_contact_act_web_api_groups_api import (
    ActWebApiModelsContactsContactActWebApiGroupsApi,
)
from ..models.act_web_api_models_groups_group import ActWebApiModelsGroupsGroup
from ..models.act_web_api_models_lists_criteria import ActWebApiModelsListsCriteria, ActWebApiModelsListsCriteriaDict
from ..models.act_web_api_models_lists_dynamic_list_metadata import ActWebApiModelsListsDynamicListMetadata
from ..models.act_web_api_models_opportunities_opportunity import ActWebApiModelsOpportunitiesOpportunity
from ..models.act_web_api_models_users_accessor import ActWebApiModelsUsersAccessor, ActWebApiModelsUsersAccessorDict
from ..models.enums.type import TypeOrStr
from ..server.server import Server


class Groups:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = GroupsWithRawResponse(client, server)

    def groups_delete_associated_groups_from_contact_cfef8_edf(
        self, contact_id: str, *, groups: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            groups: List of group identifiers.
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
            self._with_raw_response.groups_delete_associated_groups_from_contact_cfef8_edf(
                contact_id, groups=groups, request_options=request_options
            ),
        )

    def groups_delete_associated_groups_from_contact_d64_a54_e1(
        self, contact_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            group_id: The unique identifier (id) for a given contact.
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
            self._with_raw_response.groups_delete_associated_groups_from_contact_d64_a54_e1(
                contact_id, group_id, request_options=request_options
            ),
        )

    def groups_delete_associated_groups_from_opportunity_4_a000_b6_e(
        self,
        opportunity_id: str,
        *,
        groups: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            groups: List of group identifiers.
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
            self._with_raw_response.groups_delete_associated_groups_from_opportunity_4_a000_b6_e(
                opportunity_id, groups=groups, request_options=request_options
            ),
        )

    def groups_delete_associated_groups_from_opportunity_678469_a3(
        self, opportunity_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            group_id: The unique identifier (id) for a given group.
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
            self._with_raw_response.groups_delete_associated_groups_from_opportunity_678469_a3(
                opportunity_id, group_id, request_options=request_options
            ),
        )

    def groups_delete_group_26_d17601(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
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
        return unwrap(self._with_raw_response.groups_delete_group_26_d17601(group_id, request_options=request_options))

    def groups_get_associated_groups_from_contact_584_d5498(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsGroupsGroup]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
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
            self._with_raw_response.groups_get_associated_groups_from_contact_584_d5498(
                contact_id, request_options=request_options
            ),
        )

    def groups_get_associated_groups_from_custom_entity_2_b27_d8_f3(
        self, entity_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsGroupsGroup]:
        """Send a ``GET`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given entity row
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
            self._with_raw_response.groups_get_associated_groups_from_custom_entity_2_b27_d8_f3(
                entity_name, id_, request_options=request_options
            ),
        )

    def groups_get_associated_groups_from_group_163_d567_e(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsGroupsGroup]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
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
            self._with_raw_response.groups_get_associated_groups_from_group_163_d567_e(
                group_id, request_options=request_options
            ),
        )

    def groups_get_associated_groups_from_opportunity_b7851_ae9(
        self, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsGroupsGroup]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            self._with_raw_response.groups_get_associated_groups_from_opportunity_b7851_ae9(
                opportunity_id, request_options=request_options
            ),
        )

    def groups_get_dynamic_list_criteria_metadata_5_f31_c879(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsListsDynamicListMetadata]:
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
            self._with_raw_response.groups_get_dynamic_list_criteria_metadata_5_f31_c879(
                request_options=request_options
            ),
        )

    def groups_get_dynamic_list_criteria_operators_199_db107(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[dict[str, Any]]:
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
            self._with_raw_response.groups_get_dynamic_list_criteria_operators_199_db107(
                request_options=request_options
            ),
        )

    def groups_get_dynamic_list_criteria_02_b7_b98_d(
        self, list_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsListsCriteria]:
        """Send a ``GET`` request.

        Args:
            list_id: The unique identifier (id) for a given list
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.groups_get_dynamic_list_criteria_02_b7_b98_d(
                list_id, request_options=request_options
            ),
        )

    def groups_get_group_access_level_907_b2362(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier for the group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.groups_get_group_access_level_907_b2362(group_id, request_options=request_options)
        )

    def groups_get_groups_99_bf0_a48(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsGroupsGroup:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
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
        return unwrap(self._with_raw_response.groups_get_groups_99_bf0_a48(group_id, request_options=request_options))

    def groups_get_groups_dd9_b20_f4(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsGroupsGroup]:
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
        return unwrap(self._with_raw_response.groups_get_groups_dd9_b20_f4(request_options=request_options))

    def groups_patch_group_f19_e7730(
        self,
        group_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        contacts: int | None = None,
        parent_id: str | None = None,
        has_subgroups: bool | None = None,
        hierarchy_level: int | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        import_date: RFC3339DateTime | None = None,
        address: ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsGroupsGroup:
        """Send a ``PATCH`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            id_: The unique identifier (id) for a group.
            name: The name of the group.
            description: A brief written respresentation of a group.
            contacts: Get the total number of contacts within the group. Contacts is nullable and hide it if the value
                is null
            parent_id: The group's parent entity.
            has_subgroups: This readonly property indicates that this group has sub groups.
            hierarchy_level: The level this group appears in its hierarchy.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            address: The group address.
            record_manager_id: The record manager.
            custom_fields: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            edited_by: Value sent with the request.
            record_manager: Value sent with the request.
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
            self._with_raw_response.groups_patch_group_f19_e7730(
                group_id,
                id_=id_,
                name=name,
                description=description,
                contacts=contacts,
                parent_id=parent_id,
                has_subgroups=has_subgroups,
                hierarchy_level=hierarchy_level,
                is_private=is_private,
                acl=acl,
                import_date=import_date,
                address=address,
                record_manager_id=record_manager_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    def groups_post_dynamic_list_criteria_company_preview_192_bfb76(
        self,
        *,
        include_private: bool | None = None,
        date_format: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsCompaniesCompanyActWebApiGroupsApi]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.groups_post_dynamic_list_criteria_company_preview_192_bfb76(
                include_private=include_private, date_format=date_format, request_options=request_options
            ),
        )

    def groups_post_dynamic_list_criteria_contact_preview_04388_db5(
        self,
        *,
        include_private: bool | None = None,
        include_users: bool | None = None,
        date_format: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiGroupsApi]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            include_users: Include contacts and users
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.groups_post_dynamic_list_criteria_contact_preview_04388_db5(
                include_private=include_private,
                include_users=include_users,
                date_format=date_format,
                request_options=request_options,
            ),
        )

    def groups_post_dynamic_list_criteria_group_preview_c2843_be4(
        self,
        *,
        include_private: bool | None = None,
        date_format: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsGroupsGroup]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.groups_post_dynamic_list_criteria_group_preview_c2843_be4(
                include_private=include_private, date_format=date_format, request_options=request_options
            ),
        )

    def groups_post_dynamic_list_criteria_opportunity_preview_29303_f6_d(
        self,
        *,
        include_private: bool | None = None,
        date_format: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsOpportunitiesOpportunity]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.groups_post_dynamic_list_criteria_opportunity_preview_29303_f6_d(
                include_private=include_private, date_format=date_format, request_options=request_options
            ),
        )

    def groups_post_dynamic_list_criteria_preview_c5992_d65(
        self,
        *,
        include_private: bool | None = None,
        include_users: bool | None = None,
        date_format: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiGroupsApi]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            include_users: Include contacts and users
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.groups_post_dynamic_list_criteria_preview_c5992_d65(
                include_private=include_private,
                include_users=include_users,
                date_format=date_format,
                request_options=request_options,
            ),
        )

    def groups_post_group_22_c1_ba27(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        contacts: int | None = None,
        parent_id: str | None = None,
        has_subgroups: bool | None = None,
        hierarchy_level: int | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        import_date: RFC3339DateTime | None = None,
        address: ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsGroupsGroup:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a group.
            name: The name of the group.
            description: A brief written respresentation of a group.
            contacts: Get the total number of contacts within the group. Contacts is nullable and hide it if the value
                is null
            parent_id: The group's parent entity.
            has_subgroups: This readonly property indicates that this group has sub groups.
            hierarchy_level: The level this group appears in its hierarchy.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            address: The group address.
            record_manager_id: The record manager.
            custom_fields: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            edited_by: Value sent with the request.
            record_manager: Value sent with the request.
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
            self._with_raw_response.groups_post_group_22_c1_ba27(
                id_=id_,
                name=name,
                description=description,
                contacts=contacts,
                parent_id=parent_id,
                has_subgroups=has_subgroups,
                hierarchy_level=hierarchy_level,
                is_private=is_private,
                acl=acl,
                import_date=import_date,
                address=address,
                record_manager_id=record_manager_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    def groups_put_associated_groups_to_contact_a219_addd(
        self, contact_id: str, *, groups: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContactActWebApiGroupsApi]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            groups: List of group identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request has been successfully processed and that the response contain list of assigned
            contacts.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.groups_put_associated_groups_to_contact_a219_addd(
                contact_id, groups=groups, request_options=request_options
            ),
        )

    def groups_put_associated_groups_to_contact_f74551_da(
        self, contact_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContactActWebApiGroupsApi]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request has been successfully processed and that the response contain list of assigned
            contacts.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.groups_put_associated_groups_to_contact_f74551_da(
                contact_id, group_id, request_options=request_options
            ),
        )

    def groups_put_associated_groups_to_opportunity_4_ad8_aa6_a(
        self, opportunity_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContactActWebApiGroupsApi]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request has been successfully processed and that the response contain list of assigned
            contacts.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.groups_put_associated_groups_to_opportunity_4_ad8_aa6_a(
                opportunity_id, group_id, request_options=request_options
            ),
        )

    def groups_put_associated_groups_to_opportunity_7_bca2_fde(
        self,
        opportunity_id: str,
        *,
        groups: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiGroupsApi]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            groups: List of group identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request has been successfully processed and that the response contain list of assigned
            contacts.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.groups_put_associated_groups_to_opportunity_7_bca2_fde(
                opportunity_id, groups=groups, request_options=request_options
            ),
        )

    def groups_put_dynamic_list_criteria_1_d93_bfeb(
        self,
        list_id: str,
        body: list[ActWebApiModelsListsCriteria | ActWebApiModelsListsCriteriaDict],
        *,
        date_format: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsListsCriteria]:
        """Send a ``PUT`` request.

        Args:
            list_id: The unique identifier (id) for a given list.
            body: The criteria used to build the dynamic list.
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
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
            self._with_raw_response.groups_put_dynamic_list_criteria_1_d93_bfeb(
                list_id, body, date_format=date_format, request_options=request_options
            ),
        )

    def groups_put_group_accessors_2_d0_dd7_fe(
        self,
        group_id: str,
        *,
        type_: TypeOrStr | None = None,
        accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            type_: Defines the entity's access level.
            accessors: The accessors that have been selected for limited access.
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
            self._with_raw_response.groups_put_group_accessors_2_d0_dd7_fe(
                group_id, type_=type_, accessors=accessors, request_options=request_options
            ),
        )

    def groups_put_group_feb23_d37(
        self,
        group_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        contacts: int | None = None,
        parent_id: str | None = None,
        has_subgroups: bool | None = None,
        hierarchy_level: int | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        import_date: RFC3339DateTime | None = None,
        address: ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsGroupsGroup:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            id_: The unique identifier (id) for a group.
            name: The name of the group.
            description: A brief written respresentation of a group.
            contacts: Get the total number of contacts within the group. Contacts is nullable and hide it if the value
                is null
            parent_id: The group's parent entity.
            has_subgroups: This readonly property indicates that this group has sub groups.
            hierarchy_level: The level this group appears in its hierarchy.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            address: The group address.
            record_manager_id: The record manager.
            custom_fields: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            edited_by: Value sent with the request.
            record_manager: Value sent with the request.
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
            self._with_raw_response.groups_put_group_feb23_d37(
                group_id,
                id_=id_,
                name=name,
                description=description,
                contacts=contacts,
                parent_id=parent_id,
                has_subgroups=has_subgroups,
                hierarchy_level=hierarchy_level,
                is_private=is_private,
                acl=acl,
                import_date=import_date,
                address=address,
                record_manager_id=record_manager_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> GroupsWithRawResponse:
        return self._with_raw_response


class AsyncGroups:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncGroupsWithRawResponse(client, server)

    async def groups_delete_associated_groups_from_contact_cfef8_edf(
        self,
        contact_id: str,
        *,
        groups: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            groups: List of group identifiers.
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
            await self._with_raw_response.groups_delete_associated_groups_from_contact_cfef8_edf(
                contact_id, groups=groups, request_options=request_options
            ),
        )

    async def groups_delete_associated_groups_from_contact_d64_a54_e1(
        self, contact_id: str, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            group_id: The unique identifier (id) for a given contact.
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
            await self._with_raw_response.groups_delete_associated_groups_from_contact_d64_a54_e1(
                contact_id, group_id, request_options=request_options
            ),
        )

    async def groups_delete_associated_groups_from_opportunity_4_a000_b6_e(
        self,
        opportunity_id: str,
        *,
        groups: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            groups: List of group identifiers.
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
            await self._with_raw_response.groups_delete_associated_groups_from_opportunity_4_a000_b6_e(
                opportunity_id, groups=groups, request_options=request_options
            ),
        )

    async def groups_delete_associated_groups_from_opportunity_678469_a3(
        self, opportunity_id: str, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            group_id: The unique identifier (id) for a given group.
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
            await self._with_raw_response.groups_delete_associated_groups_from_opportunity_678469_a3(
                opportunity_id, group_id, request_options=request_options
            ),
        )

    async def groups_delete_group_26_d17601(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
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
            await self._with_raw_response.groups_delete_group_26_d17601(group_id, request_options=request_options)
        )

    async def groups_get_associated_groups_from_contact_584_d5498(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsGroupsGroup]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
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
            await self._with_raw_response.groups_get_associated_groups_from_contact_584_d5498(
                contact_id, request_options=request_options
            ),
        )

    async def groups_get_associated_groups_from_custom_entity_2_b27_d8_f3(
        self, entity_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsGroupsGroup]:
        """Send a ``GET`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given entity row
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
            await self._with_raw_response.groups_get_associated_groups_from_custom_entity_2_b27_d8_f3(
                entity_name, id_, request_options=request_options
            ),
        )

    async def groups_get_associated_groups_from_group_163_d567_e(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsGroupsGroup]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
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
            await self._with_raw_response.groups_get_associated_groups_from_group_163_d567_e(
                group_id, request_options=request_options
            ),
        )

    async def groups_get_associated_groups_from_opportunity_b7851_ae9(
        self, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsGroupsGroup]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            await self._with_raw_response.groups_get_associated_groups_from_opportunity_b7851_ae9(
                opportunity_id, request_options=request_options
            ),
        )

    async def groups_get_dynamic_list_criteria_metadata_5_f31_c879(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsListsDynamicListMetadata]:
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
            await self._with_raw_response.groups_get_dynamic_list_criteria_metadata_5_f31_c879(
                request_options=request_options
            ),
        )

    async def groups_get_dynamic_list_criteria_operators_199_db107(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[dict[str, Any]]:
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
            await self._with_raw_response.groups_get_dynamic_list_criteria_operators_199_db107(
                request_options=request_options
            ),
        )

    async def groups_get_dynamic_list_criteria_02_b7_b98_d(
        self, list_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsListsCriteria]:
        """Send a ``GET`` request.

        Args:
            list_id: The unique identifier (id) for a given list
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.groups_get_dynamic_list_criteria_02_b7_b98_d(
                list_id, request_options=request_options
            ),
        )

    async def groups_get_group_access_level_907_b2362(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier for the group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.groups_get_group_access_level_907_b2362(
                group_id, request_options=request_options
            ),
        )

    async def groups_get_groups_99_bf0_a48(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsGroupsGroup:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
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
            await self._with_raw_response.groups_get_groups_99_bf0_a48(group_id, request_options=request_options)
        )

    async def groups_get_groups_dd9_b20_f4(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsGroupsGroup]:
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
        return unwrap(await self._with_raw_response.groups_get_groups_dd9_b20_f4(request_options=request_options))

    async def groups_patch_group_f19_e7730(
        self,
        group_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        contacts: int | None = None,
        parent_id: str | None = None,
        has_subgroups: bool | None = None,
        hierarchy_level: int | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        import_date: RFC3339DateTime | None = None,
        address: ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsGroupsGroup:
        """Send a ``PATCH`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            id_: The unique identifier (id) for a group.
            name: The name of the group.
            description: A brief written respresentation of a group.
            contacts: Get the total number of contacts within the group. Contacts is nullable and hide it if the value
                is null
            parent_id: The group's parent entity.
            has_subgroups: This readonly property indicates that this group has sub groups.
            hierarchy_level: The level this group appears in its hierarchy.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            address: The group address.
            record_manager_id: The record manager.
            custom_fields: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            edited_by: Value sent with the request.
            record_manager: Value sent with the request.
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
            await self._with_raw_response.groups_patch_group_f19_e7730(
                group_id,
                id_=id_,
                name=name,
                description=description,
                contacts=contacts,
                parent_id=parent_id,
                has_subgroups=has_subgroups,
                hierarchy_level=hierarchy_level,
                is_private=is_private,
                acl=acl,
                import_date=import_date,
                address=address,
                record_manager_id=record_manager_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    async def groups_post_dynamic_list_criteria_company_preview_192_bfb76(
        self,
        *,
        include_private: bool | None = None,
        date_format: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsCompaniesCompanyActWebApiGroupsApi]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.groups_post_dynamic_list_criteria_company_preview_192_bfb76(
                include_private=include_private, date_format=date_format, request_options=request_options
            ),
        )

    async def groups_post_dynamic_list_criteria_contact_preview_04388_db5(
        self,
        *,
        include_private: bool | None = None,
        include_users: bool | None = None,
        date_format: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiGroupsApi]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            include_users: Include contacts and users
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.groups_post_dynamic_list_criteria_contact_preview_04388_db5(
                include_private=include_private,
                include_users=include_users,
                date_format=date_format,
                request_options=request_options,
            ),
        )

    async def groups_post_dynamic_list_criteria_group_preview_c2843_be4(
        self,
        *,
        include_private: bool | None = None,
        date_format: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsGroupsGroup]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.groups_post_dynamic_list_criteria_group_preview_c2843_be4(
                include_private=include_private, date_format=date_format, request_options=request_options
            ),
        )

    async def groups_post_dynamic_list_criteria_opportunity_preview_29303_f6_d(
        self,
        *,
        include_private: bool | None = None,
        date_format: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsOpportunitiesOpportunity]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.groups_post_dynamic_list_criteria_opportunity_preview_29303_f6_d(
                include_private=include_private, date_format=date_format, request_options=request_options
            ),
        )

    async def groups_post_dynamic_list_criteria_preview_c5992_d65(
        self,
        *,
        include_private: bool | None = None,
        include_users: bool | None = None,
        date_format: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiGroupsApi]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            include_users: Include contacts and users
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.groups_post_dynamic_list_criteria_preview_c5992_d65(
                include_private=include_private,
                include_users=include_users,
                date_format=date_format,
                request_options=request_options,
            ),
        )

    async def groups_post_group_22_c1_ba27(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        contacts: int | None = None,
        parent_id: str | None = None,
        has_subgroups: bool | None = None,
        hierarchy_level: int | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        import_date: RFC3339DateTime | None = None,
        address: ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsGroupsGroup:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a group.
            name: The name of the group.
            description: A brief written respresentation of a group.
            contacts: Get the total number of contacts within the group. Contacts is nullable and hide it if the value
                is null
            parent_id: The group's parent entity.
            has_subgroups: This readonly property indicates that this group has sub groups.
            hierarchy_level: The level this group appears in its hierarchy.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            address: The group address.
            record_manager_id: The record manager.
            custom_fields: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            edited_by: Value sent with the request.
            record_manager: Value sent with the request.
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
            await self._with_raw_response.groups_post_group_22_c1_ba27(
                id_=id_,
                name=name,
                description=description,
                contacts=contacts,
                parent_id=parent_id,
                has_subgroups=has_subgroups,
                hierarchy_level=hierarchy_level,
                is_private=is_private,
                acl=acl,
                import_date=import_date,
                address=address,
                record_manager_id=record_manager_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    async def groups_put_associated_groups_to_contact_a219_addd(
        self,
        contact_id: str,
        *,
        groups: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiGroupsApi]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            groups: List of group identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request has been successfully processed and that the response contain list of assigned
            contacts.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.groups_put_associated_groups_to_contact_a219_addd(
                contact_id, groups=groups, request_options=request_options
            ),
        )

    async def groups_put_associated_groups_to_contact_f74551_da(
        self, contact_id: str, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContactActWebApiGroupsApi]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request has been successfully processed and that the response contain list of assigned
            contacts.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.groups_put_associated_groups_to_contact_f74551_da(
                contact_id, group_id, request_options=request_options
            ),
        )

    async def groups_put_associated_groups_to_opportunity_4_ad8_aa6_a(
        self, opportunity_id: str, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContactActWebApiGroupsApi]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request has been successfully processed and that the response contain list of assigned
            contacts.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.groups_put_associated_groups_to_opportunity_4_ad8_aa6_a(
                opportunity_id, group_id, request_options=request_options
            ),
        )

    async def groups_put_associated_groups_to_opportunity_7_bca2_fde(
        self,
        opportunity_id: str,
        *,
        groups: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiGroupsApi]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            groups: List of group identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request has been successfully processed and that the response contain list of assigned
            contacts.

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.groups_put_associated_groups_to_opportunity_7_bca2_fde(
                opportunity_id, groups=groups, request_options=request_options
            ),
        )

    async def groups_put_dynamic_list_criteria_1_d93_bfeb(
        self,
        list_id: str,
        body: list[ActWebApiModelsListsCriteria | ActWebApiModelsListsCriteriaDict],
        *,
        date_format: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsListsCriteria]:
        """Send a ``PUT`` request.

        Args:
            list_id: The unique identifier (id) for a given list.
            body: The criteria used to build the dynamic list.
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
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
            await self._with_raw_response.groups_put_dynamic_list_criteria_1_d93_bfeb(
                list_id, body, date_format=date_format, request_options=request_options
            ),
        )

    async def groups_put_group_accessors_2_d0_dd7_fe(
        self,
        group_id: str,
        *,
        type_: TypeOrStr | None = None,
        accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            type_: Defines the entity's access level.
            accessors: The accessors that have been selected for limited access.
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
            await self._with_raw_response.groups_put_group_accessors_2_d0_dd7_fe(
                group_id, type_=type_, accessors=accessors, request_options=request_options
            ),
        )

    async def groups_put_group_feb23_d37(
        self,
        group_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        contacts: int | None = None,
        parent_id: str | None = None,
        has_subgroups: bool | None = None,
        hierarchy_level: int | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        import_date: RFC3339DateTime | None = None,
        address: ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsGroupsGroup:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            id_: The unique identifier (id) for a group.
            name: The name of the group.
            description: A brief written respresentation of a group.
            contacts: Get the total number of contacts within the group. Contacts is nullable and hide it if the value
                is null
            parent_id: The group's parent entity.
            has_subgroups: This readonly property indicates that this group has sub groups.
            hierarchy_level: The level this group appears in its hierarchy.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            address: The group address.
            record_manager_id: The record manager.
            custom_fields: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            edited_by: Value sent with the request.
            record_manager: Value sent with the request.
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
            await self._with_raw_response.groups_put_group_feb23_d37(
                group_id,
                id_=id_,
                name=name,
                description=description,
                contacts=contacts,
                parent_id=parent_id,
                has_subgroups=has_subgroups,
                hierarchy_level=hierarchy_level,
                is_private=is_private,
                acl=acl,
                import_date=import_date,
                address=address,
                record_manager_id=record_manager_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncGroupsWithRawResponse:
        return self._with_raw_response


class GroupsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def groups_delete_associated_groups_from_contact_cfef8_edf(
        self, contact_id: str, *, groups: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GroupsDeleteAssociatedGroupsFromContactCfef8EdfErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            groups: List of group identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/associated-groups"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("groups", groups)),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=groups_delete_associated_groups_from_contact_cfef8_edf_error_mapper,
            request_options=request_options,
        )

    def groups_delete_associated_groups_from_contact_d64_a54_e1(
        self, contact_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GroupsDeleteAssociatedGroupsFromContactD64A54E1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            group_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/associated-groups/{groupId}"),
            path_params=[param[str]("contactId", contact_id), param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=groups_delete_associated_groups_from_contact_d64_a54_e1_error_mapper,
            request_options=request_options,
        )

    def groups_delete_associated_groups_from_opportunity_4_a000_b6_e(
        self,
        opportunity_id: str,
        *,
        groups: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GroupsDeleteAssociatedGroupsFromOpportunity4A000B6EErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            groups: List of group identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-groups"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("groups", groups)),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=groups_delete_associated_groups_from_opportunity4_a000_b6_e_error_mapper,
            request_options=request_options,
        )

    def groups_delete_associated_groups_from_opportunity_678469_a3(
        self, opportunity_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GroupsDeleteAssociatedGroupsFromOpportunity678469A3ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-groups/{groupId}"),
            path_params=[param[str]("opportunityId", opportunity_id), param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=groups_delete_associated_groups_from_opportunity678469_a3_error_mapper,
            request_options=request_options,
        )

    def groups_delete_group_26_d17601(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GroupsDeleteGroup26D17601ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/groups/{groupId}"),
            path_params=[param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=groups_delete_group26_d17601_error_mapper,
            request_options=request_options,
        )

    def groups_get_associated_groups_from_contact_584_d5498(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsGroupsGroup], GroupsGetAssociatedGroupsFromContact584D5498ErrorBody]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{contactId}/associated-groups"),
            path_params=[param[str]("contactId", contact_id)],
            decoder=json_decoder[list[ActWebApiModelsGroupsGroup]],
            error_mapper=groups_get_associated_groups_from_contact584_d5498_error_mapper,
            request_options=request_options,
        )

    def groups_get_associated_groups_from_custom_entity_2_b27_d8_f3(
        self, entity_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsGroupsGroup], GroupsGetAssociatedGroupsFromCustomEntity2B27D8F3ErrorBody]:
        """Send a ``GET`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given entity row
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/{entityName}/{id}/associated-groups"),
            path_params=[param[str]("entityName", entity_name), param[str]("id", id_)],
            decoder=json_decoder[list[ActWebApiModelsGroupsGroup]],
            error_mapper=groups_get_associated_groups_from_custom_entity2_b27_d8_f3_error_mapper,
            request_options=request_options,
        )

    def groups_get_associated_groups_from_group_163_d567_e(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsGroupsGroup], GroupsGetAssociatedGroupsFromGroup163D567EErrorBody]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups/{groupId}/associated-groups"),
            path_params=[param[str]("groupId", group_id)],
            decoder=json_decoder[list[ActWebApiModelsGroupsGroup]],
            error_mapper=groups_get_associated_groups_from_group163_d567_e_error_mapper,
            request_options=request_options,
        )

    def groups_get_associated_groups_from_opportunity_b7851_ae9(
        self, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsGroupsGroup], GroupsGetAssociatedGroupsFromOpportunityB7851Ae9ErrorBody]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-groups"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            decoder=json_decoder[list[ActWebApiModelsGroupsGroup]],
            error_mapper=groups_get_associated_groups_from_opportunity_b7851_ae9_error_mapper,
            request_options=request_options,
        )

    def groups_get_dynamic_list_criteria_metadata_5_f31_c879(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsListsDynamicListMetadata], GroupsGetDynamicListCriteriaMetadata5F31C879ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/dynamic-list/metadata"),
            decoder=json_decoder[list[ActWebApiModelsListsDynamicListMetadata]],
            error_mapper=groups_get_dynamic_list_criteria_metadata5_f31_c879_error_mapper,
            request_options=request_options,
        )

    def groups_get_dynamic_list_criteria_operators_199_db107(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[dict[str, Any]], GroupsGetDynamicListCriteriaOperators199Db107ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/dynamic-list/operators"),
            decoder=json_decoder[list[dict[str, Any]]],
            error_mapper=groups_get_dynamic_list_criteria_operators199_db107_error_mapper,
            request_options=request_options,
        )

    def groups_get_dynamic_list_criteria_02_b7_b98_d(
        self, list_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsListsCriteria], GroupsGetDynamicListCriteria02B7B98DErrorBody]:
        """Send a ``GET`` request.

        Args:
            list_id: The unique identifier (id) for a given list
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/lists/{listId}/dynamic-criteria"),
            path_params=[param[str]("listId", list_id)],
            decoder=json_decoder[list[ActWebApiModelsListsCriteria]],
            error_mapper=groups_get_dynamic_list_criteria02_b7_b98_d_error_mapper,
            request_options=request_options,
        )

    def groups_get_group_access_level_907_b2362(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, GroupsGetGroupAccessLevel907B2362ErrorBody]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier for the group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups/{groupId}/access"),
            path_params=[param[str]("groupId", group_id)],
            decoder=json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=groups_get_group_access_level907_b2362_error_mapper,
            request_options=request_options,
        )

    def groups_get_groups_99_bf0_a48(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsGroupsGroup, GroupsGetGroups99Bf0A48ErrorBody]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups/{groupId}"),
            path_params=[param[str]("groupId", group_id)],
            decoder=json_decoder[ActWebApiModelsGroupsGroup],
            error_mapper=groups_get_groups99_bf0_a48_error_mapper,
            request_options=request_options,
        )

    def groups_get_groups_dd9_b20_f4(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsGroupsGroup], GroupsGetGroupsDd9B20F4ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups"),
            decoder=json_decoder[list[ActWebApiModelsGroupsGroup]],
            error_mapper=groups_get_groups_dd9_b20_f4_error_mapper,
            request_options=request_options,
        )

    def groups_patch_group_f19_e7730(
        self,
        group_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        contacts: int | None = None,
        parent_id: str | None = None,
        has_subgroups: bool | None = None,
        hierarchy_level: int | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        import_date: RFC3339DateTime | None = None,
        address: ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsGroupsGroup, GroupsPatchGroupF19E7730ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            id_: The unique identifier (id) for a group.
            name: The name of the group.
            description: A brief written respresentation of a group.
            contacts: Get the total number of contacts within the group. Contacts is nullable and hide it if the value
                is null
            parent_id: The group's parent entity.
            has_subgroups: This readonly property indicates that this group has sub groups.
            hierarchy_level: The level this group appears in its hierarchy.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            address: The group address.
            record_manager_id: The record manager.
            custom_fields: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            edited_by: Value sent with the request.
            record_manager: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/groups/{groupId}"),
            path_params=[param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[int | None]("contacts", contacts),
                param[str | None]("parentID", parent_id),
                param[bool | None]("hasSubgroups", has_subgroups),
                param[int | None]("hierarchyLevel", hierarchy_level),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None](
                    "address", address
                ),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsGroupsGroup],
            error_mapper=groups_patch_group_f19_e7730_error_mapper,
            request_options=request_options,
        )

    def groups_post_dynamic_list_criteria_company_preview_192_bfb76(
        self,
        *,
        include_private: bool | None = None,
        date_format: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsCompaniesCompanyActWebApiGroupsApi],
        GroupsPostDynamicListCriteriaCompanyPreview192Bfb76ErrorBody,
    ]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/dynamic-list/company-preview"),
            query_params=[
                param[bool | None]("includePrivate", include_private),
                param[str | None]("dateFormat", date_format),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsCompaniesCompanyActWebApiGroupsApi]],
            error_mapper=groups_post_dynamic_list_criteria_company_preview192_bfb76_error_mapper,
            request_options=request_options,
        )

    def groups_post_dynamic_list_criteria_contact_preview_04388_db5(
        self,
        *,
        include_private: bool | None = None,
        include_users: bool | None = None,
        date_format: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiGroupsApi],
        GroupsPostDynamicListCriteriaContactPreview04388Db5ErrorBody,
    ]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            include_users: Include contacts and users
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/dynamic-list/contact-preview"),
            query_params=[
                param[bool | None]("includePrivate", include_private),
                param[bool | None]("includeUsers", include_users),
                param[str | None]("dateFormat", date_format),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiGroupsApi]],
            error_mapper=groups_post_dynamic_list_criteria_contact_preview04388_db5_error_mapper,
            request_options=request_options,
        )

    def groups_post_dynamic_list_criteria_group_preview_c2843_be4(
        self,
        *,
        include_private: bool | None = None,
        date_format: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsGroupsGroup], GroupsPostDynamicListCriteriaGroupPreviewC2843Be4ErrorBody]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/dynamic-list/group-preview"),
            query_params=[
                param[bool | None]("includePrivate", include_private),
                param[str | None]("dateFormat", date_format),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsGroupsGroup]],
            error_mapper=groups_post_dynamic_list_criteria_group_preview_c2843_be4_error_mapper,
            request_options=request_options,
        )

    def groups_post_dynamic_list_criteria_opportunity_preview_29303_f6_d(
        self,
        *,
        include_private: bool | None = None,
        date_format: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunity], GroupsPostDynamicListCriteriaOpportunityPreview29303F6DErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/dynamic-list/opportunity-preview"),
            query_params=[
                param[bool | None]("includePrivate", include_private),
                param[str | None]("dateFormat", date_format),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesOpportunity]],
            error_mapper=groups_post_dynamic_list_criteria_opportunity_preview29303_f6_d_error_mapper,
            request_options=request_options,
        )

    def groups_post_dynamic_list_criteria_preview_c5992_d65(
        self,
        *,
        include_private: bool | None = None,
        include_users: bool | None = None,
        date_format: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiGroupsApi], GroupsPostDynamicListCriteriaPreviewC5992D65ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            include_users: Include contacts and users
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/dynamic-list/preview"),
            query_params=[
                param[bool | None]("includePrivate", include_private),
                param[bool | None]("includeUsers", include_users),
                param[str | None]("dateFormat", date_format),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiGroupsApi]],
            error_mapper=groups_post_dynamic_list_criteria_preview_c5992_d65_error_mapper,
            request_options=request_options,
        )

    def groups_post_group_22_c1_ba27(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        contacts: int | None = None,
        parent_id: str | None = None,
        has_subgroups: bool | None = None,
        hierarchy_level: int | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        import_date: RFC3339DateTime | None = None,
        address: ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsGroupsGroup, GroupsPostGroup22C1Ba27ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a group.
            name: The name of the group.
            description: A brief written respresentation of a group.
            contacts: Get the total number of contacts within the group. Contacts is nullable and hide it if the value
                is null
            parent_id: The group's parent entity.
            has_subgroups: This readonly property indicates that this group has sub groups.
            hierarchy_level: The level this group appears in its hierarchy.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            address: The group address.
            record_manager_id: The record manager.
            custom_fields: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            edited_by: Value sent with the request.
            record_manager: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/groups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[int | None]("contacts", contacts),
                param[str | None]("parentID", parent_id),
                param[bool | None]("hasSubgroups", has_subgroups),
                param[int | None]("hierarchyLevel", hierarchy_level),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None](
                    "address", address
                ),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsGroupsGroup],
            error_mapper=groups_post_group22_c1_ba27_error_mapper,
            request_options=request_options,
        )

    def groups_put_associated_groups_to_contact_a219_addd(
        self, contact_id: str, *, groups: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiGroupsApi], GroupsPutAssociatedGroupsToContactA219AdddErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            groups: List of group identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/associated-groups"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("groups", groups)),
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiGroupsApi]],
            error_mapper=groups_put_associated_groups_to_contact_a219_addd_error_mapper,
            request_options=request_options,
        )

    def groups_put_associated_groups_to_contact_f74551_da(
        self, contact_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiGroupsApi], GroupsPutAssociatedGroupsToContactF74551DaErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/associated-groups/{groupId}"),
            path_params=[param[str]("contactId", contact_id), param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiGroupsApi]],
            error_mapper=groups_put_associated_groups_to_contact_f74551_da_error_mapper,
            request_options=request_options,
        )

    def groups_put_associated_groups_to_opportunity_4_ad8_aa6_a(
        self, opportunity_id: str, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiGroupsApi], GroupsPutAssociatedGroupsToOpportunity4Ad8Aa6AErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-groups/{groupId}"),
            path_params=[param[str]("opportunityId", opportunity_id), param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiGroupsApi]],
            error_mapper=groups_put_associated_groups_to_opportunity4_ad8_aa6_a_error_mapper,
            request_options=request_options,
        )

    def groups_put_associated_groups_to_opportunity_7_bca2_fde(
        self,
        opportunity_id: str,
        *,
        groups: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiGroupsApi], GroupsPutAssociatedGroupsToOpportunity7Bca2FdeErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            groups: List of group identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-groups"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("groups", groups)),
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiGroupsApi]],
            error_mapper=groups_put_associated_groups_to_opportunity7_bca2_fde_error_mapper,
            request_options=request_options,
        )

    def groups_put_dynamic_list_criteria_1_d93_bfeb(
        self,
        list_id: str,
        body: list[ActWebApiModelsListsCriteria | ActWebApiModelsListsCriteriaDict],
        *,
        date_format: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsListsCriteria], GroupsPutDynamicListCriteria1D93BfebErrorBody]:
        """Send a ``PUT`` request.

        Args:
            list_id: The unique identifier (id) for a given list.
            body: The criteria used to build the dynamic list.
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/lists/{listId}/dynamic-criteria"),
            path_params=[param[str]("listId", list_id)],
            query_params=[param[str | None]("dateFormat", date_format)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[ActWebApiModelsListsCriteria | ActWebApiModelsListsCriteriaDict]](body),
            decoder=json_decoder[list[ActWebApiModelsListsCriteria]],
            error_mapper=groups_put_dynamic_list_criteria1_d93_bfeb_error_mapper,
            request_options=request_options,
        )

    def groups_put_group_accessors_2_d0_dd7_fe(
        self,
        group_id: str,
        *,
        type_: TypeOrStr | None = None,
        accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, GroupsPutGroupAccessors2D0Dd7FeErrorBody]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            type_: Defines the entity's access level.
            accessors: The accessors that have been selected for limited access.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/groups/{groupId}/access"),
            path_params=[param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[TypeOrStr | None]("type", type_),
                param[list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None](
                    "accessors", accessors
                ),
            ),
            decoder=json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=groups_put_group_accessors2_d0_dd7_fe_error_mapper,
            request_options=request_options,
        )

    def groups_put_group_feb23_d37(
        self,
        group_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        contacts: int | None = None,
        parent_id: str | None = None,
        has_subgroups: bool | None = None,
        hierarchy_level: int | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        import_date: RFC3339DateTime | None = None,
        address: ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsGroupsGroup, GroupsPutGroupFeb23D37ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            id_: The unique identifier (id) for a group.
            name: The name of the group.
            description: A brief written respresentation of a group.
            contacts: Get the total number of contacts within the group. Contacts is nullable and hide it if the value
                is null
            parent_id: The group's parent entity.
            has_subgroups: This readonly property indicates that this group has sub groups.
            hierarchy_level: The level this group appears in its hierarchy.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            address: The group address.
            record_manager_id: The record manager.
            custom_fields: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            edited_by: Value sent with the request.
            record_manager: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/groups/{groupId}"),
            path_params=[param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[int | None]("contacts", contacts),
                param[str | None]("parentID", parent_id),
                param[bool | None]("hasSubgroups", has_subgroups),
                param[int | None]("hierarchyLevel", hierarchy_level),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None](
                    "address", address
                ),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsGroupsGroup],
            error_mapper=groups_put_group_feb23_d37_error_mapper,
            request_options=request_options,
        )


class AsyncGroupsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def groups_delete_associated_groups_from_contact_cfef8_edf(
        self,
        contact_id: str,
        *,
        groups: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GroupsDeleteAssociatedGroupsFromContactCfef8EdfErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            groups: List of group identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/associated-groups"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("groups", groups)),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=groups_delete_associated_groups_from_contact_cfef8_edf_error_mapper,
            request_options=request_options,
        )

    async def groups_delete_associated_groups_from_contact_d64_a54_e1(
        self, contact_id: str, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GroupsDeleteAssociatedGroupsFromContactD64A54E1ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            group_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/associated-groups/{groupId}"),
            path_params=[param[str]("contactId", contact_id), param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=groups_delete_associated_groups_from_contact_d64_a54_e1_error_mapper,
            request_options=request_options,
        )

    async def groups_delete_associated_groups_from_opportunity_4_a000_b6_e(
        self,
        opportunity_id: str,
        *,
        groups: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], GroupsDeleteAssociatedGroupsFromOpportunity4A000B6EErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            groups: List of group identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-groups"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("groups", groups)),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=groups_delete_associated_groups_from_opportunity4_a000_b6_e_error_mapper,
            request_options=request_options,
        )

    async def groups_delete_associated_groups_from_opportunity_678469_a3(
        self, opportunity_id: str, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GroupsDeleteAssociatedGroupsFromOpportunity678469A3ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-groups/{groupId}"),
            path_params=[param[str]("opportunityId", opportunity_id), param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=groups_delete_associated_groups_from_opportunity678469_a3_error_mapper,
            request_options=request_options,
        )

    async def groups_delete_group_26_d17601(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], GroupsDeleteGroup26D17601ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/groups/{groupId}"),
            path_params=[param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=groups_delete_group26_d17601_error_mapper,
            request_options=request_options,
        )

    async def groups_get_associated_groups_from_contact_584_d5498(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsGroupsGroup], GroupsGetAssociatedGroupsFromContact584D5498ErrorBody]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{contactId}/associated-groups"),
            path_params=[param[str]("contactId", contact_id)],
            decoder=async_json_decoder[list[ActWebApiModelsGroupsGroup]],
            error_mapper=groups_get_associated_groups_from_contact584_d5498_error_mapper,
            request_options=request_options,
        )

    async def groups_get_associated_groups_from_custom_entity_2_b27_d8_f3(
        self, entity_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsGroupsGroup], GroupsGetAssociatedGroupsFromCustomEntity2B27D8F3ErrorBody]:
        """Send a ``GET`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given entity row
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/{entityName}/{id}/associated-groups"),
            path_params=[param[str]("entityName", entity_name), param[str]("id", id_)],
            decoder=async_json_decoder[list[ActWebApiModelsGroupsGroup]],
            error_mapper=groups_get_associated_groups_from_custom_entity2_b27_d8_f3_error_mapper,
            request_options=request_options,
        )

    async def groups_get_associated_groups_from_group_163_d567_e(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsGroupsGroup], GroupsGetAssociatedGroupsFromGroup163D567EErrorBody]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups/{groupId}/associated-groups"),
            path_params=[param[str]("groupId", group_id)],
            decoder=async_json_decoder[list[ActWebApiModelsGroupsGroup]],
            error_mapper=groups_get_associated_groups_from_group163_d567_e_error_mapper,
            request_options=request_options,
        )

    async def groups_get_associated_groups_from_opportunity_b7851_ae9(
        self, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsGroupsGroup], GroupsGetAssociatedGroupsFromOpportunityB7851Ae9ErrorBody]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-groups"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            decoder=async_json_decoder[list[ActWebApiModelsGroupsGroup]],
            error_mapper=groups_get_associated_groups_from_opportunity_b7851_ae9_error_mapper,
            request_options=request_options,
        )

    async def groups_get_dynamic_list_criteria_metadata_5_f31_c879(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsListsDynamicListMetadata], GroupsGetDynamicListCriteriaMetadata5F31C879ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/dynamic-list/metadata"),
            decoder=async_json_decoder[list[ActWebApiModelsListsDynamicListMetadata]],
            error_mapper=groups_get_dynamic_list_criteria_metadata5_f31_c879_error_mapper,
            request_options=request_options,
        )

    async def groups_get_dynamic_list_criteria_operators_199_db107(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[dict[str, Any]], GroupsGetDynamicListCriteriaOperators199Db107ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/dynamic-list/operators"),
            decoder=async_json_decoder[list[dict[str, Any]]],
            error_mapper=groups_get_dynamic_list_criteria_operators199_db107_error_mapper,
            request_options=request_options,
        )

    async def groups_get_dynamic_list_criteria_02_b7_b98_d(
        self, list_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsListsCriteria], GroupsGetDynamicListCriteria02B7B98DErrorBody]:
        """Send a ``GET`` request.

        Args:
            list_id: The unique identifier (id) for a given list
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/lists/{listId}/dynamic-criteria"),
            path_params=[param[str]("listId", list_id)],
            decoder=async_json_decoder[list[ActWebApiModelsListsCriteria]],
            error_mapper=groups_get_dynamic_list_criteria02_b7_b98_d_error_mapper,
            request_options=request_options,
        )

    async def groups_get_group_access_level_907_b2362(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, GroupsGetGroupAccessLevel907B2362ErrorBody]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier for the group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups/{groupId}/access"),
            path_params=[param[str]("groupId", group_id)],
            decoder=async_json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=groups_get_group_access_level907_b2362_error_mapper,
            request_options=request_options,
        )

    async def groups_get_groups_99_bf0_a48(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsGroupsGroup, GroupsGetGroups99Bf0A48ErrorBody]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups/{groupId}"),
            path_params=[param[str]("groupId", group_id)],
            decoder=async_json_decoder[ActWebApiModelsGroupsGroup],
            error_mapper=groups_get_groups99_bf0_a48_error_mapper,
            request_options=request_options,
        )

    async def groups_get_groups_dd9_b20_f4(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsGroupsGroup], GroupsGetGroupsDd9B20F4ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups"),
            decoder=async_json_decoder[list[ActWebApiModelsGroupsGroup]],
            error_mapper=groups_get_groups_dd9_b20_f4_error_mapper,
            request_options=request_options,
        )

    async def groups_patch_group_f19_e7730(
        self,
        group_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        contacts: int | None = None,
        parent_id: str | None = None,
        has_subgroups: bool | None = None,
        hierarchy_level: int | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        import_date: RFC3339DateTime | None = None,
        address: ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsGroupsGroup, GroupsPatchGroupF19E7730ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            id_: The unique identifier (id) for a group.
            name: The name of the group.
            description: A brief written respresentation of a group.
            contacts: Get the total number of contacts within the group. Contacts is nullable and hide it if the value
                is null
            parent_id: The group's parent entity.
            has_subgroups: This readonly property indicates that this group has sub groups.
            hierarchy_level: The level this group appears in its hierarchy.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            address: The group address.
            record_manager_id: The record manager.
            custom_fields: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            edited_by: Value sent with the request.
            record_manager: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/groups/{groupId}"),
            path_params=[param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[int | None]("contacts", contacts),
                param[str | None]("parentID", parent_id),
                param[bool | None]("hasSubgroups", has_subgroups),
                param[int | None]("hierarchyLevel", hierarchy_level),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None](
                    "address", address
                ),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsGroupsGroup],
            error_mapper=groups_patch_group_f19_e7730_error_mapper,
            request_options=request_options,
        )

    async def groups_post_dynamic_list_criteria_company_preview_192_bfb76(
        self,
        *,
        include_private: bool | None = None,
        date_format: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsCompaniesCompanyActWebApiGroupsApi],
        GroupsPostDynamicListCriteriaCompanyPreview192Bfb76ErrorBody,
    ]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/dynamic-list/company-preview"),
            query_params=[
                param[bool | None]("includePrivate", include_private),
                param[str | None]("dateFormat", date_format),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsCompaniesCompanyActWebApiGroupsApi]],
            error_mapper=groups_post_dynamic_list_criteria_company_preview192_bfb76_error_mapper,
            request_options=request_options,
        )

    async def groups_post_dynamic_list_criteria_contact_preview_04388_db5(
        self,
        *,
        include_private: bool | None = None,
        include_users: bool | None = None,
        date_format: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiGroupsApi],
        GroupsPostDynamicListCriteriaContactPreview04388Db5ErrorBody,
    ]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            include_users: Include contacts and users
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/dynamic-list/contact-preview"),
            query_params=[
                param[bool | None]("includePrivate", include_private),
                param[bool | None]("includeUsers", include_users),
                param[str | None]("dateFormat", date_format),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiGroupsApi]],
            error_mapper=groups_post_dynamic_list_criteria_contact_preview04388_db5_error_mapper,
            request_options=request_options,
        )

    async def groups_post_dynamic_list_criteria_group_preview_c2843_be4(
        self,
        *,
        include_private: bool | None = None,
        date_format: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsGroupsGroup], GroupsPostDynamicListCriteriaGroupPreviewC2843Be4ErrorBody]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/dynamic-list/group-preview"),
            query_params=[
                param[bool | None]("includePrivate", include_private),
                param[str | None]("dateFormat", date_format),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsGroupsGroup]],
            error_mapper=groups_post_dynamic_list_criteria_group_preview_c2843_be4_error_mapper,
            request_options=request_options,
        )

    async def groups_post_dynamic_list_criteria_opportunity_preview_29303_f6_d(
        self,
        *,
        include_private: bool | None = None,
        date_format: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunity], GroupsPostDynamicListCriteriaOpportunityPreview29303F6DErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/dynamic-list/opportunity-preview"),
            query_params=[
                param[bool | None]("includePrivate", include_private),
                param[str | None]("dateFormat", date_format),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesOpportunity]],
            error_mapper=groups_post_dynamic_list_criteria_opportunity_preview29303_f6_d_error_mapper,
            request_options=request_options,
        )

    async def groups_post_dynamic_list_criteria_preview_c5992_d65(
        self,
        *,
        include_private: bool | None = None,
        include_users: bool | None = None,
        date_format: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiGroupsApi], GroupsPostDynamicListCriteriaPreviewC5992D65ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            include_private: Include entities that are marked as private
            include_users: Include contacts and users
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/dynamic-list/preview"),
            query_params=[
                param[bool | None]("includePrivate", include_private),
                param[bool | None]("includeUsers", include_users),
                param[str | None]("dateFormat", date_format),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiGroupsApi]],
            error_mapper=groups_post_dynamic_list_criteria_preview_c5992_d65_error_mapper,
            request_options=request_options,
        )

    async def groups_post_group_22_c1_ba27(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        contacts: int | None = None,
        parent_id: str | None = None,
        has_subgroups: bool | None = None,
        hierarchy_level: int | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        import_date: RFC3339DateTime | None = None,
        address: ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsGroupsGroup, GroupsPostGroup22C1Ba27ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a group.
            name: The name of the group.
            description: A brief written respresentation of a group.
            contacts: Get the total number of contacts within the group. Contacts is nullable and hide it if the value
                is null
            parent_id: The group's parent entity.
            has_subgroups: This readonly property indicates that this group has sub groups.
            hierarchy_level: The level this group appears in its hierarchy.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            address: The group address.
            record_manager_id: The record manager.
            custom_fields: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            edited_by: Value sent with the request.
            record_manager: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/groups"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[int | None]("contacts", contacts),
                param[str | None]("parentID", parent_id),
                param[bool | None]("hasSubgroups", has_subgroups),
                param[int | None]("hierarchyLevel", hierarchy_level),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None](
                    "address", address
                ),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsGroupsGroup],
            error_mapper=groups_post_group22_c1_ba27_error_mapper,
            request_options=request_options,
        )

    async def groups_put_associated_groups_to_contact_a219_addd(
        self,
        contact_id: str,
        *,
        groups: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiGroupsApi], GroupsPutAssociatedGroupsToContactA219AdddErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            groups: List of group identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/associated-groups"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("groups", groups)),
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiGroupsApi]],
            error_mapper=groups_put_associated_groups_to_contact_a219_addd_error_mapper,
            request_options=request_options,
        )

    async def groups_put_associated_groups_to_contact_f74551_da(
        self, contact_id: str, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiGroupsApi], GroupsPutAssociatedGroupsToContactF74551DaErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/associated-groups/{groupId}"),
            path_params=[param[str]("contactId", contact_id), param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiGroupsApi]],
            error_mapper=groups_put_associated_groups_to_contact_f74551_da_error_mapper,
            request_options=request_options,
        )

    async def groups_put_associated_groups_to_opportunity_4_ad8_aa6_a(
        self, opportunity_id: str, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiGroupsApi], GroupsPutAssociatedGroupsToOpportunity4Ad8Aa6AErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-groups/{groupId}"),
            path_params=[param[str]("opportunityId", opportunity_id), param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiGroupsApi]],
            error_mapper=groups_put_associated_groups_to_opportunity4_ad8_aa6_a_error_mapper,
            request_options=request_options,
        )

    async def groups_put_associated_groups_to_opportunity_7_bca2_fde(
        self,
        opportunity_id: str,
        *,
        groups: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiGroupsApi], GroupsPutAssociatedGroupsToOpportunity7Bca2FdeErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            groups: List of group identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-groups"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("groups", groups)),
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiGroupsApi]],
            error_mapper=groups_put_associated_groups_to_opportunity7_bca2_fde_error_mapper,
            request_options=request_options,
        )

    async def groups_put_dynamic_list_criteria_1_d93_bfeb(
        self,
        list_id: str,
        body: list[ActWebApiModelsListsCriteria | ActWebApiModelsListsCriteriaDict],
        *,
        date_format: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsListsCriteria], GroupsPutDynamicListCriteria1D93BfebErrorBody]:
        """Send a ``PUT`` request.

        Args:
            list_id: The unique identifier (id) for a given list.
            body: The criteria used to build the dynamic list.
            date_format: Optional date format string for parsing date criteria values (e.g., "dd/MM/yyyy" or
                "MM/dd/yyyy"). If not provided, defaults to dd/MM/yyyy.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/lists/{listId}/dynamic-criteria"),
            path_params=[param[str]("listId", list_id)],
            query_params=[param[str | None]("dateFormat", date_format)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[list[ActWebApiModelsListsCriteria | ActWebApiModelsListsCriteriaDict]](body),
            decoder=async_json_decoder[list[ActWebApiModelsListsCriteria]],
            error_mapper=groups_put_dynamic_list_criteria1_d93_bfeb_error_mapper,
            request_options=request_options,
        )

    async def groups_put_group_accessors_2_d0_dd7_fe(
        self,
        group_id: str,
        *,
        type_: TypeOrStr | None = None,
        accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, GroupsPutGroupAccessors2D0Dd7FeErrorBody]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            type_: Defines the entity's access level.
            accessors: The accessors that have been selected for limited access.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/groups/{groupId}/access"),
            path_params=[param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[TypeOrStr | None]("type", type_),
                param[list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None](
                    "accessors", accessors
                ),
            ),
            decoder=async_json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=groups_put_group_accessors2_d0_dd7_fe_error_mapper,
            request_options=request_options,
        )

    async def groups_put_group_feb23_d37(
        self,
        group_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        contacts: int | None = None,
        parent_id: str | None = None,
        has_subgroups: bool | None = None,
        hierarchy_level: int | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        import_date: RFC3339DateTime | None = None,
        address: ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsGroupsGroup, GroupsPutGroupFeb23D37ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            id_: The unique identifier (id) for a group.
            name: The name of the group.
            description: A brief written respresentation of a group.
            contacts: Get the total number of contacts within the group. Contacts is nullable and hide it if the value
                is null
            parent_id: The group's parent entity.
            has_subgroups: This readonly property indicates that this group has sub groups.
            hierarchy_level: The level this group appears in its hierarchy.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            address: The group address.
            record_manager_id: The record manager.
            custom_fields: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            edited_by: Value sent with the request.
            record_manager: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/groups/{groupId}"),
            path_params=[param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[int | None]("contacts", contacts),
                param[str | None]("parentID", parent_id),
                param[bool | None]("hasSubgroups", has_subgroups),
                param[int | None]("hierarchyLevel", hierarchy_level),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[ActWebApiModelsAddressVariantQsmirv | ActWebApiModelsAddressVariantQsmirvDict | None](
                    "address", address
                ),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsGroupsGroup],
            error_mapper=groups_put_group_feb23_d37_error_mapper,
            request_options=request_options,
        )
