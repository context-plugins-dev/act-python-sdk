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
from ..errors.contacts_delete_associated_contacts_from_company01636144_error import (
    ContactsDeleteAssociatedContactsFromCompany01636144ErrorBody,
    contacts_delete_associated_contacts_from_company01636144_error_mapper,
)
from ..errors.contacts_delete_associated_contacts_from_company_bf82_bc0_f_error import (
    ContactsDeleteAssociatedContactsFromCompanyBf82Bc0FErrorBody,
    contacts_delete_associated_contacts_from_company_bf82_bc0_f_error_mapper,
)
from ..errors.contacts_delete_associated_contacts_from_group62_f8_f0_fa_error import (
    ContactsDeleteAssociatedContactsFromGroup62F8F0FaErrorBody,
    contacts_delete_associated_contacts_from_group62_f8_f0_fa_error_mapper,
)
from ..errors.contacts_delete_associated_contacts_from_group_acb6_d180_error import (
    ContactsDeleteAssociatedContactsFromGroupAcb6D180ErrorBody,
    contacts_delete_associated_contacts_from_group_acb6_d180_error_mapper,
)
from ..errors.contacts_delete_associated_contacts_from_opportunity1_d52_afd2_error import (
    ContactsDeleteAssociatedContactsFromOpportunity1D52Afd2ErrorBody,
    contacts_delete_associated_contacts_from_opportunity1_d52_afd2_error_mapper,
)
from ..errors.contacts_delete_associated_contacts_from_opportunity474_a1_a27_error import (
    ContactsDeleteAssociatedContactsFromOpportunity474A1A27ErrorBody,
    contacts_delete_associated_contacts_from_opportunity474_a1_a27_error_mapper,
)
from ..errors.contacts_delete_contact59870332_error import (
    ContactsDeleteContact59870332ErrorBody,
    contacts_delete_contact59870332_error_mapper,
)
from ..errors.contacts_get_associated_contacts_from_company34_a1_c438_error import (
    ContactsGetAssociatedContactsFromCompany34A1C438ErrorBody,
    contacts_get_associated_contacts_from_company34_a1_c438_error_mapper,
)
from ..errors.contacts_get_associated_contacts_from_custom_entity6197_f6_e7_error import (
    ContactsGetAssociatedContactsFromCustomEntity6197F6E7ErrorBody,
    contacts_get_associated_contacts_from_custom_entity6197_f6_e7_error_mapper,
)
from ..errors.contacts_get_associated_contacts_from_group8_fb71684_error import (
    ContactsGetAssociatedContactsFromGroup8Fb71684ErrorBody,
    contacts_get_associated_contacts_from_group8_fb71684_error_mapper,
)
from ..errors.contacts_get_associated_contacts_from_opportunity25342_ca2_error import (
    ContactsGetAssociatedContactsFromOpportunity25342Ca2ErrorBody,
    contacts_get_associated_contacts_from_opportunity25342_ca2_error_mapper,
)
from ..errors.contacts_get_contact_access_level1_fd81_cbe_error import (
    ContactsGetContactAccessLevel1Fd81CbeErrorBody,
    contacts_get_contact_access_level1_fd81_cbe_error_mapper,
)
from ..errors.contacts_get_contact_e09_eb702_error import (
    ContactsGetContactE09Eb702ErrorBody,
    contacts_get_contact_e09_eb702_error_mapper,
)
from ..errors.contacts_get_contact_web_info52862_aa8_error import (
    ContactsGetContactWebInfo52862Aa8ErrorBody,
    contacts_get_contact_web_info52862_aa8_error_mapper,
)
from ..errors.contacts_get_contacts70_c5959_a_error import (
    ContactsGetContacts70C5959AErrorBody,
    contacts_get_contacts70_c5959_a_error_mapper,
)
from ..errors.contacts_get_contacts_by_group_array1477_f23_b_error import (
    ContactsGetContactsByGroupArray1477F23BErrorBody,
    contacts_get_contacts_by_group_array1477_f23_b_error_mapper,
)
from ..errors.contacts_get_contacts_by_ids55_f074_bd_error import (
    ContactsGetContactsByIds55F074BdErrorBody,
    contacts_get_contacts_by_ids55_f074_bd_error_mapper,
)
from ..errors.contacts_get_contacts_nearby79_c9_a6_e2_error import (
    ContactsGetContactsNearby79C9A6E2ErrorBody,
    contacts_get_contacts_nearby79_c9_a6_e2_error_mapper,
)
from ..errors.contacts_get_my_record_a9_bca3_eb_error import (
    ContactsGetMyRecordA9Bca3EbErrorBody,
    contacts_get_my_record_a9_bca3_eb_error_mapper,
)
from ..errors.contacts_patch_contact7296_ff7_d_error import (
    ContactsPatchContact7296Ff7DErrorBody,
    contacts_patch_contact7296_ff7_d_error_mapper,
)
from ..errors.contacts_post_contact03914590_error import (
    ContactsPostContact03914590ErrorBody,
    contacts_post_contact03914590_error_mapper,
)
from ..errors.contacts_put_associated_contacts_to_company621_af2_e3_error import (
    ContactsPutAssociatedContactsToCompany621Af2E3ErrorBody,
    contacts_put_associated_contacts_to_company621_af2_e3_error_mapper,
)
from ..errors.contacts_put_associated_contacts_to_company_aff2_f533_error import (
    ContactsPutAssociatedContactsToCompanyAff2F533ErrorBody,
    contacts_put_associated_contacts_to_company_aff2_f533_error_mapper,
)
from ..errors.contacts_put_associated_contacts_to_group4264268_c_error import (
    ContactsPutAssociatedContactsToGroup4264268CErrorBody,
    contacts_put_associated_contacts_to_group4264268_c_error_mapper,
)
from ..errors.contacts_put_associated_contacts_to_group_f1_ca97_f7_error import (
    ContactsPutAssociatedContactsToGroupF1Ca97F7ErrorBody,
    contacts_put_associated_contacts_to_group_f1_ca97_f7_error_mapper,
)
from ..errors.contacts_put_associated_contacts_to_opportunity098_f6405_error import (
    ContactsPutAssociatedContactsToOpportunity098F6405ErrorBody,
    contacts_put_associated_contacts_to_opportunity098_f6405_error_mapper,
)
from ..errors.contacts_put_associated_contacts_to_opportunity_c1_b26508_error import (
    ContactsPutAssociatedContactsToOpportunityC1B26508ErrorBody,
    contacts_put_associated_contacts_to_opportunity_c1_b26508_error_mapper,
)
from ..errors.contacts_put_contact9_b5285_c5_error import (
    ContactsPutContact9B5285C5ErrorBody,
    contacts_put_contact9_b5285_c5_error_mapper,
)
from ..errors.contacts_put_contact_accessors626023_e8_error import (
    ContactsPutContactAccessors626023E8ErrorBody,
    contacts_put_contact_accessors626023_e8_error_mapper,
)
from ..errors.contacts_put_duplicate_contacts5_bfa5_e9_a_error import (
    ContactsPutDuplicateContacts5Bfa5E9AErrorBody,
    contacts_put_duplicate_contacts5_bfa5_e9_a_error_mapper,
)
from ..errors.contacts_put_duplicate_contacts_a9_b3_d92_a_error import (
    ContactsPutDuplicateContactsA9B3D92AErrorBody,
    contacts_put_duplicate_contacts_a9_b3_d92_a_error_mapper,
)
from ..errors.contacts_put_hot_lead_subscription2249_f5_f4_error import (
    ContactsPutHotLeadSubscription2249F5F4ErrorBody,
    contacts_put_hot_lead_subscription2249_f5_f4_error_mapper,
)
from ..errors.contacts_put_web_info802_ba403_error import (
    ContactsPutWebInfo802Ba403ErrorBody,
    contacts_put_web_info802_ba403_error_mapper,
)
from ..models.act_web_api_models_address_variant_bhwthg import (
    ActWebApiModelsAddressVariantBhwthg,
    ActWebApiModelsAddressVariantBhwthgDict,
)
from ..models.act_web_api_models_address_variant_hnjfvw import (
    ActWebApiModelsAddressVariantHnjfvw,
    ActWebApiModelsAddressVariantHnjfvwDict,
)
from ..models.act_web_api_models_contacts_access_level import ActWebApiModelsContactsAccessLevel
from ..models.act_web_api_models_contacts_contact_act_web_api_contacts_api import (
    ActWebApiModelsContactsContactActWebApiContactsApi,
)
from ..models.act_web_api_models_users_accessor import ActWebApiModelsUsersAccessor, ActWebApiModelsUsersAccessorDict
from ..models.act_web_api_models_users_web_info import ActWebApiModelsUsersWebInfo
from ..models.enums.phone_format import PhoneFormatOrStr
from ..models.enums.type import TypeOrStr
from ..server.server import Server


class Contacts:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = ContactsWithRawResponse(client, server)

    def contacts_delete_associated_contacts_from_company_01636144(
        self, company_id: str, *, contacts: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            contacts: List of contact identifiers.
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
            self._with_raw_response.contacts_delete_associated_contacts_from_company_01636144(
                company_id, contacts=contacts, request_options=request_options
            ),
        )

    def contacts_delete_associated_contacts_from_company_bf82_bc0_f(
        self, company_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            contact_id: The unique identifier (id) for a given contact.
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
            self._with_raw_response.contacts_delete_associated_contacts_from_company_bf82_bc0_f(
                company_id, contact_id, request_options=request_options
            ),
        )

    def contacts_delete_associated_contacts_from_group_62_f8_f0_fa(
        self, group_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            contact_id: The unique identifier (id) for a given contact.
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
            self._with_raw_response.contacts_delete_associated_contacts_from_group_62_f8_f0_fa(
                group_id, contact_id, request_options=request_options
            ),
        )

    def contacts_delete_associated_contacts_from_group_acb6_d180(
        self, group_id: str, *, contacts: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            contacts: List of contact identifiers.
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
            self._with_raw_response.contacts_delete_associated_contacts_from_group_acb6_d180(
                group_id, contacts=contacts, request_options=request_options
            ),
        )

    def contacts_delete_associated_contacts_from_opportunity_1_d52_afd2(
        self,
        opportunity_id: str,
        *,
        contacts: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            contacts: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.contacts_delete_associated_contacts_from_opportunity_1_d52_afd2(
                opportunity_id, contacts=contacts, request_options=request_options
            ),
        )

    def contacts_delete_associated_contacts_from_opportunity_474_a1_a27(
        self, opportunity_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.contacts_delete_associated_contacts_from_opportunity_474_a1_a27(
                opportunity_id, contact_id, request_options=request_options
            ),
        )

    def contacts_delete_contact_59870332(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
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
            self._with_raw_response.contacts_delete_contact_59870332(contact_id, request_options=request_options)
        )

    def contacts_get_associated_contacts_from_company_34_a1_c438(
        self,
        company_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            phone_format: Value sent with the request.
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
            self._with_raw_response.contacts_get_associated_contacts_from_company_34_a1_c438(
                company_id, phone_format=phone_format, request_options=request_options
            ),
        )

    def contacts_get_associated_contacts_from_custom_entity_6197_f6_e7(
        self,
        entity_name: str,
        id_: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``GET`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given entity row
            phone_format: Value sent with the request.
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
            self._with_raw_response.contacts_get_associated_contacts_from_custom_entity_6197_f6_e7(
                entity_name, id_, phone_format=phone_format, request_options=request_options
            ),
        )

    def contacts_get_associated_contacts_from_group_8_fb71684(
        self,
        group_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            phone_format: Value sent with the request.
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
            self._with_raw_response.contacts_get_associated_contacts_from_group_8_fb71684(
                group_id, phone_format=phone_format, request_options=request_options
            ),
        )

    def contacts_get_associated_contacts_from_opportunity_25342_ca2(
        self,
        opportunity_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            phone_format: Value sent with the request.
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
            self._with_raw_response.contacts_get_associated_contacts_from_opportunity_25342_ca2(
                opportunity_id, phone_format=phone_format, request_options=request_options
            ),
        )

    def contacts_get_contact_access_level_1_fd81_cbe(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier for the contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.contacts_get_contact_access_level_1_fd81_cbe(
                contact_id, request_options=request_options
            ),
        )

    def contacts_get_contact_web_info_52862_aa8(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsUsersWebInfo]:
        """Send a ``GET`` request.

        Args:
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
        return unwrap(self._with_raw_response.contacts_get_contact_web_info_52862_aa8(request_options=request_options))

    def contacts_get_contact_e09_eb702(
        self,
        contact_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsContactActWebApiContactsApi:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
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
            self._with_raw_response.contacts_get_contact_e09_eb702(
                contact_id, phone_format=phone_format, request_options=request_options
            ),
        )

    def contacts_get_contacts_by_group_array_1477_f23_b(
        self,
        *,
        ids: list[str] | None = None,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``GET`` request.

        Args:
            ids: An comma-delimited string array of unique identifier (id) for a given group.
            phone_format: Value sent with the request.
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
            self._with_raw_response.contacts_get_contacts_by_group_array_1477_f23_b(
                ids=ids, phone_format=phone_format, request_options=request_options
            ),
        )

    def contacts_get_contacts_by_ids_55_f074_bd(
        self,
        ids: list[str],
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``GET`` request.

        Args:
            ids: A list of unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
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
            self._with_raw_response.contacts_get_contacts_by_ids_55_f074_bd(
                ids, phone_format=phone_format, request_options=request_options
            ),
        )

    def contacts_get_contacts_nearby_79_c9_a6_e2(
        self,
        latitude: float,
        longitude: float,
        radius: int,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``GET`` request.

        Args:
            latitude: The angular distance of a place north or south of the earth's equator, or of a celestial object
                north or south of the celestial equator, usually expressed in degrees and minutes.
            longitude: The angular distance of a place east or west of the meridian at Greenwich, England, or west of
                the standard meridian of a celestial object, usually expressed in degrees and minutes.
            radius: The circumference distance in kilometers from the given latitude and longitude.
            phone_format: Value sent with the request.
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
            self._with_raw_response.contacts_get_contacts_nearby_79_c9_a6_e2(
                latitude, longitude, radius, phone_format=phone_format, request_options=request_options
            ),
        )

    def contacts_get_contacts_70_c5959_a(
        self, *, phone_format: PhoneFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``GET`` request.

        Args:
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.contacts_get_contacts_70_c5959_a(
                phone_format=phone_format, request_options=request_options
            ),
        )

    def contacts_get_my_record_a9_bca3_eb(
        self, *, phone_format: PhoneFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsContactsContactActWebApiContactsApi:
        """Send a ``GET`` request.

        Args:
            phone_format: Value sent with the request.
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
            self._with_raw_response.contacts_get_my_record_a9_bca3_eb(
                phone_format=phone_format, request_options=request_options
            ),
        )

    def contacts_patch_contact_7296_ff7_d(
        self,
        contact_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        id_: str | None = None,
        id_status: str | None = None,
        is_user: bool | None = None,
        company: str | None = None,
        department: str | None = None,
        company_id: str | None = None,
        contact_type: str | None = None,
        name_prefix: str | None = None,
        first_name: str | None = None,
        middle_name: str | None = None,
        last_name: str | None = None,
        name_suffix: str | None = None,
        full_name: str | None = None,
        is_favorite: bool | None = None,
        is_imported: bool | None = None,
        import_date: RFC3339DateTime | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        last_results: str | None = None,
        last_email: RFC3339DateTime | None = None,
        last_attempt: RFC3339DateTime | None = None,
        last_reach: RFC3339DateTime | None = None,
        last_meeting: RFC3339DateTime | None = None,
        last_letter_sent: RFC3339DateTime | None = None,
        messenger_id: str | None = None,
        referred_by: str | None = None,
        salutation: str | None = None,
        job_title: str | None = None,
        ama_score: int | None = None,
        email_address: str | None = None,
        alt_email_address: str | None = None,
        personal_email_address: str | None = None,
        website: str | None = None,
        birthday: RFC3339DateTime | None = None,
        business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None,
        business_phone: str | None = None,
        business_extension: str | None = None,
        business_country_code: int | None = None,
        business_mask_format: str | None = None,
        mobile_phone: str | None = None,
        mobile_extension: str | None = None,
        mobile_country_code: int | None = None,
        mobile_mask_format: str | None = None,
        fax_phone: str | None = None,
        fax_extension: str | None = None,
        fax_country_code: int | None = None,
        fax_mask_format: str | None = None,
        home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None,
        home_phone: str | None = None,
        home_extension: str | None = None,
        home_country_code: int | None = None,
        home_mask_format: str | None = None,
        alternate_phone: str | None = None,
        alternate_extension: str | None = None,
        alternate_country_code: int | None = None,
        alternate_mask_format: str | None = None,
        pager_phone: str | None = None,
        pager_extension: str | None = None,
        pager_country_code: int | None = None,
        pager_mask_format: str | None = None,
        aem_opt_out: bool | None = None,
        aem_bounce_back: bool | None = None,
        record_manager_id: str | None = None,
        quickbooks_id: str | None = None,
        nylas_contact_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsContactActWebApiContactsApi:
        """Send a ``PATCH`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
            id_: The unique identifier (id) for this contact.
            id_status: The relative social or professional position of an individual within a group or organization.
            is_user: An indicator if this contact is also a user within the system.
            company: The organization that this contact is associated with.
            department: An area of special expertise or responsibility.
            company_id: The unique identifier (companyID) for a given companies.
            contact_type: The type of contact: Contact, Secondary, or User.
            name_prefix: A patronymic prefix.
            first_name: A personal given name.
            middle_name: A name between one's first name and surname.
            last_name: The family name or surname.
            name_suffix: Provides additional information about the person that identifies an individual position,
                educational degree, accreditation, orffice, or honors.
            full_name: The first name, any middle names, and surname of a contact. This may also include name prefixes
                and sufixes that are defined within Act!
            is_favorite: Assign this contact as a favorite.
            is_imported: Identifies last communication or action with a contact.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            is_private: Identifies last communication or action with a contact.
            acl: Access Levels
            last_results: Identifies last communication or action with a contact.
            last_email: Value sent with the request.
            last_attempt: Value sent with the request.
            last_reach: Value sent with the request.
            last_meeting: Value sent with the request.
            last_letter_sent: Value sent with the request.
            messenger_id: An online identifier alias.
            referred_by: Indicates how this contact came about.
            salutation: A gesture or utterance made as a greeting or acknowledgment.
            job_title: The title or position this contact holds.
            ama_score: The contact's
            email_address: A unique electronic address that an individual can be contacted.
            alt_email_address: A unique electronic address that an individual can be contacted.
            personal_email_address: A unique electronic address that an individual can be contacted.
            website: The contact's web site.
            birthday: The anniversary of the day on which a person was born.
            business_address: The contact's business address.
            business_phone: The contact's business phone number.
            business_extension: The contact's business phone number extension.
            business_country_code: The contact's business phone country code.
            business_mask_format: The contact's business phone mask format.
            mobile_phone: The contact's mobile phone number.
            mobile_extension: The contact's mobile phone extension.
            mobile_country_code: The contact's mobile phone country code.
            mobile_mask_format: The contact's mobile phone mask format.
            fax_phone: The contact's fax phone number.
            fax_extension: The contact's fax phone number extension.
            fax_country_code: The contact's fax phone country code.
            fax_mask_format: The contact's fax phone mask format.
            home_address: The contact's home address.
            home_phone: The contact's home phone number.
            home_extension: The contact's home phone extension.
            home_country_code: The contact's home phone country code.
            home_mask_format: The contact's home phone mask format.
            alternate_phone: The contact's alternate phone number.
            alternate_extension: The contact's alternate phone number extension.
            alternate_country_code: The contact's alternate phone country code.
            alternate_mask_format: The contact's alternate phone mask.
            pager_phone: The contact's pager phone number.
            pager_extension: The contact's pager phone number extension
            pager_country_code: The contact's pager phone country code.
            pager_mask_format: The contact's pager phone mask.
            aem_opt_out: Value sent with the request.
            aem_bounce_back: Value sent with the request.
            record_manager_id: The record manager.
            quickbooks_id: Quickbooks external Id to match record with quickbooks contact
            nylas_contact_id: Nylas contact Id to match record with a contact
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
            self._with_raw_response.contacts_patch_contact_7296_ff7_d(
                contact_id,
                phone_format=phone_format,
                id_=id_,
                id_status=id_status,
                is_user=is_user,
                company=company,
                department=department,
                company_id=company_id,
                contact_type=contact_type,
                name_prefix=name_prefix,
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
                name_suffix=name_suffix,
                full_name=full_name,
                is_favorite=is_favorite,
                is_imported=is_imported,
                import_date=import_date,
                is_private=is_private,
                acl=acl,
                last_results=last_results,
                last_email=last_email,
                last_attempt=last_attempt,
                last_reach=last_reach,
                last_meeting=last_meeting,
                last_letter_sent=last_letter_sent,
                messenger_id=messenger_id,
                referred_by=referred_by,
                salutation=salutation,
                job_title=job_title,
                ama_score=ama_score,
                email_address=email_address,
                alt_email_address=alt_email_address,
                personal_email_address=personal_email_address,
                website=website,
                birthday=birthday,
                business_address=business_address,
                business_phone=business_phone,
                business_extension=business_extension,
                business_country_code=business_country_code,
                business_mask_format=business_mask_format,
                mobile_phone=mobile_phone,
                mobile_extension=mobile_extension,
                mobile_country_code=mobile_country_code,
                mobile_mask_format=mobile_mask_format,
                fax_phone=fax_phone,
                fax_extension=fax_extension,
                fax_country_code=fax_country_code,
                fax_mask_format=fax_mask_format,
                home_address=home_address,
                home_phone=home_phone,
                home_extension=home_extension,
                home_country_code=home_country_code,
                home_mask_format=home_mask_format,
                alternate_phone=alternate_phone,
                alternate_extension=alternate_extension,
                alternate_country_code=alternate_country_code,
                alternate_mask_format=alternate_mask_format,
                pager_phone=pager_phone,
                pager_extension=pager_extension,
                pager_country_code=pager_country_code,
                pager_mask_format=pager_mask_format,
                aem_opt_out=aem_opt_out,
                aem_bounce_back=aem_bounce_back,
                record_manager_id=record_manager_id,
                quickbooks_id=quickbooks_id,
                nylas_contact_id=nylas_contact_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    def contacts_post_contact_03914590(
        self,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        id_: str | None = None,
        id_status: str | None = None,
        is_user: bool | None = None,
        company: str | None = None,
        department: str | None = None,
        company_id: str | None = None,
        contact_type: str | None = None,
        name_prefix: str | None = None,
        first_name: str | None = None,
        middle_name: str | None = None,
        last_name: str | None = None,
        name_suffix: str | None = None,
        full_name: str | None = None,
        is_favorite: bool | None = None,
        is_imported: bool | None = None,
        import_date: RFC3339DateTime | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        last_results: str | None = None,
        last_email: RFC3339DateTime | None = None,
        last_attempt: RFC3339DateTime | None = None,
        last_reach: RFC3339DateTime | None = None,
        last_meeting: RFC3339DateTime | None = None,
        last_letter_sent: RFC3339DateTime | None = None,
        messenger_id: str | None = None,
        referred_by: str | None = None,
        salutation: str | None = None,
        job_title: str | None = None,
        ama_score: int | None = None,
        email_address: str | None = None,
        alt_email_address: str | None = None,
        personal_email_address: str | None = None,
        website: str | None = None,
        birthday: RFC3339DateTime | None = None,
        business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None,
        business_phone: str | None = None,
        business_extension: str | None = None,
        business_country_code: int | None = None,
        business_mask_format: str | None = None,
        mobile_phone: str | None = None,
        mobile_extension: str | None = None,
        mobile_country_code: int | None = None,
        mobile_mask_format: str | None = None,
        fax_phone: str | None = None,
        fax_extension: str | None = None,
        fax_country_code: int | None = None,
        fax_mask_format: str | None = None,
        home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None,
        home_phone: str | None = None,
        home_extension: str | None = None,
        home_country_code: int | None = None,
        home_mask_format: str | None = None,
        alternate_phone: str | None = None,
        alternate_extension: str | None = None,
        alternate_country_code: int | None = None,
        alternate_mask_format: str | None = None,
        pager_phone: str | None = None,
        pager_extension: str | None = None,
        pager_country_code: int | None = None,
        pager_mask_format: str | None = None,
        aem_opt_out: bool | None = None,
        aem_bounce_back: bool | None = None,
        record_manager_id: str | None = None,
        quickbooks_id: str | None = None,
        nylas_contact_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsContactActWebApiContactsApi:
        """Send a ``POST`` request.

        Args:
            phone_format: Value sent with the request.
            id_: The unique identifier (id) for this contact.
            id_status: The relative social or professional position of an individual within a group or organization.
            is_user: An indicator if this contact is also a user within the system.
            company: The organization that this contact is associated with.
            department: An area of special expertise or responsibility.
            company_id: The unique identifier (companyID) for a given companies.
            contact_type: The type of contact: Contact, Secondary, or User.
            name_prefix: A patronymic prefix.
            first_name: A personal given name.
            middle_name: A name between one's first name and surname.
            last_name: The family name or surname.
            name_suffix: Provides additional information about the person that identifies an individual position,
                educational degree, accreditation, orffice, or honors.
            full_name: The first name, any middle names, and surname of a contact. This may also include name prefixes
                and sufixes that are defined within Act!
            is_favorite: Assign this contact as a favorite.
            is_imported: Identifies last communication or action with a contact.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            is_private: Identifies last communication or action with a contact.
            acl: Access Levels
            last_results: Identifies last communication or action with a contact.
            last_email: Value sent with the request.
            last_attempt: Value sent with the request.
            last_reach: Value sent with the request.
            last_meeting: Value sent with the request.
            last_letter_sent: Value sent with the request.
            messenger_id: An online identifier alias.
            referred_by: Indicates how this contact came about.
            salutation: A gesture or utterance made as a greeting or acknowledgment.
            job_title: The title or position this contact holds.
            ama_score: The contact's
            email_address: A unique electronic address that an individual can be contacted.
            alt_email_address: A unique electronic address that an individual can be contacted.
            personal_email_address: A unique electronic address that an individual can be contacted.
            website: The contact's web site.
            birthday: The anniversary of the day on which a person was born.
            business_address: The contact's business address.
            business_phone: The contact's business phone number.
            business_extension: The contact's business phone number extension.
            business_country_code: The contact's business phone country code.
            business_mask_format: The contact's business phone mask format.
            mobile_phone: The contact's mobile phone number.
            mobile_extension: The contact's mobile phone extension.
            mobile_country_code: The contact's mobile phone country code.
            mobile_mask_format: The contact's mobile phone mask format.
            fax_phone: The contact's fax phone number.
            fax_extension: The contact's fax phone number extension.
            fax_country_code: The contact's fax phone country code.
            fax_mask_format: The contact's fax phone mask format.
            home_address: The contact's home address.
            home_phone: The contact's home phone number.
            home_extension: The contact's home phone extension.
            home_country_code: The contact's home phone country code.
            home_mask_format: The contact's home phone mask format.
            alternate_phone: The contact's alternate phone number.
            alternate_extension: The contact's alternate phone number extension.
            alternate_country_code: The contact's alternate phone country code.
            alternate_mask_format: The contact's alternate phone mask.
            pager_phone: The contact's pager phone number.
            pager_extension: The contact's pager phone number extension
            pager_country_code: The contact's pager phone country code.
            pager_mask_format: The contact's pager phone mask.
            aem_opt_out: Value sent with the request.
            aem_bounce_back: Value sent with the request.
            record_manager_id: The record manager.
            quickbooks_id: Quickbooks external Id to match record with quickbooks contact
            nylas_contact_id: Nylas contact Id to match record with a contact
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
            self._with_raw_response.contacts_post_contact_03914590(
                phone_format=phone_format,
                id_=id_,
                id_status=id_status,
                is_user=is_user,
                company=company,
                department=department,
                company_id=company_id,
                contact_type=contact_type,
                name_prefix=name_prefix,
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
                name_suffix=name_suffix,
                full_name=full_name,
                is_favorite=is_favorite,
                is_imported=is_imported,
                import_date=import_date,
                is_private=is_private,
                acl=acl,
                last_results=last_results,
                last_email=last_email,
                last_attempt=last_attempt,
                last_reach=last_reach,
                last_meeting=last_meeting,
                last_letter_sent=last_letter_sent,
                messenger_id=messenger_id,
                referred_by=referred_by,
                salutation=salutation,
                job_title=job_title,
                ama_score=ama_score,
                email_address=email_address,
                alt_email_address=alt_email_address,
                personal_email_address=personal_email_address,
                website=website,
                birthday=birthday,
                business_address=business_address,
                business_phone=business_phone,
                business_extension=business_extension,
                business_country_code=business_country_code,
                business_mask_format=business_mask_format,
                mobile_phone=mobile_phone,
                mobile_extension=mobile_extension,
                mobile_country_code=mobile_country_code,
                mobile_mask_format=mobile_mask_format,
                fax_phone=fax_phone,
                fax_extension=fax_extension,
                fax_country_code=fax_country_code,
                fax_mask_format=fax_mask_format,
                home_address=home_address,
                home_phone=home_phone,
                home_extension=home_extension,
                home_country_code=home_country_code,
                home_mask_format=home_mask_format,
                alternate_phone=alternate_phone,
                alternate_extension=alternate_extension,
                alternate_country_code=alternate_country_code,
                alternate_mask_format=alternate_mask_format,
                pager_phone=pager_phone,
                pager_extension=pager_extension,
                pager_country_code=pager_country_code,
                pager_mask_format=pager_mask_format,
                aem_opt_out=aem_opt_out,
                aem_bounce_back=aem_bounce_back,
                record_manager_id=record_manager_id,
                quickbooks_id=quickbooks_id,
                nylas_contact_id=nylas_contact_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    def contacts_put_associated_contacts_to_company_621_af2_e3(
        self, company_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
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
            self._with_raw_response.contacts_put_associated_contacts_to_company_621_af2_e3(
                company_id, contact_id, request_options=request_options
            ),
        )

    def contacts_put_associated_contacts_to_company_aff2_f533(
        self,
        company_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        contacts: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            phone_format: Value sent with the request.
            contacts: List of contact identifiers.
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
            self._with_raw_response.contacts_put_associated_contacts_to_company_aff2_f533(
                company_id, phone_format=phone_format, contacts=contacts, request_options=request_options
            ),
        )

    def contacts_put_associated_contacts_to_group_4264268_c(
        self,
        group_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        contacts: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            phone_format: Value sent with the request.
            contacts: List of contact identifiers.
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
            self._with_raw_response.contacts_put_associated_contacts_to_group_4264268_c(
                group_id, phone_format=phone_format, contacts=contacts, request_options=request_options
            ),
        )

    def contacts_put_associated_contacts_to_group_f1_ca97_f7(
        self, group_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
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
            self._with_raw_response.contacts_put_associated_contacts_to_group_f1_ca97_f7(
                group_id, contact_id, request_options=request_options
            ),
        )

    def contacts_put_associated_contacts_to_opportunity_098_f6405(
        self, opportunity_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            contact_id: The unique identifier (id) for a given contact.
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
            self._with_raw_response.contacts_put_associated_contacts_to_opportunity_098_f6405(
                opportunity_id, contact_id, request_options=request_options
            ),
        )

    def contacts_put_associated_contacts_to_opportunity_c1_b26508(
        self,
        opportunity_id: str,
        *,
        contacts: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            contacts: List of contact identifiers.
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
            self._with_raw_response.contacts_put_associated_contacts_to_opportunity_c1_b26508(
                opportunity_id, contacts=contacts, request_options=request_options
            ),
        )

    def contacts_put_contact_accessors_626023_e8(
        self,
        contact_id: str,
        *,
        type_: TypeOrStr | None = None,
        accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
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
            self._with_raw_response.contacts_put_contact_accessors_626023_e8(
                contact_id, type_=type_, accessors=accessors, request_options=request_options
            ),
        )

    def contacts_put_contact_9_b5285_c5(
        self,
        contact_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        id_: str | None = None,
        id_status: str | None = None,
        is_user: bool | None = None,
        company: str | None = None,
        department: str | None = None,
        company_id: str | None = None,
        contact_type: str | None = None,
        name_prefix: str | None = None,
        first_name: str | None = None,
        middle_name: str | None = None,
        last_name: str | None = None,
        name_suffix: str | None = None,
        full_name: str | None = None,
        is_favorite: bool | None = None,
        is_imported: bool | None = None,
        import_date: RFC3339DateTime | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        last_results: str | None = None,
        last_email: RFC3339DateTime | None = None,
        last_attempt: RFC3339DateTime | None = None,
        last_reach: RFC3339DateTime | None = None,
        last_meeting: RFC3339DateTime | None = None,
        last_letter_sent: RFC3339DateTime | None = None,
        messenger_id: str | None = None,
        referred_by: str | None = None,
        salutation: str | None = None,
        job_title: str | None = None,
        ama_score: int | None = None,
        email_address: str | None = None,
        alt_email_address: str | None = None,
        personal_email_address: str | None = None,
        website: str | None = None,
        birthday: RFC3339DateTime | None = None,
        business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None,
        business_phone: str | None = None,
        business_extension: str | None = None,
        business_country_code: int | None = None,
        business_mask_format: str | None = None,
        mobile_phone: str | None = None,
        mobile_extension: str | None = None,
        mobile_country_code: int | None = None,
        mobile_mask_format: str | None = None,
        fax_phone: str | None = None,
        fax_extension: str | None = None,
        fax_country_code: int | None = None,
        fax_mask_format: str | None = None,
        home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None,
        home_phone: str | None = None,
        home_extension: str | None = None,
        home_country_code: int | None = None,
        home_mask_format: str | None = None,
        alternate_phone: str | None = None,
        alternate_extension: str | None = None,
        alternate_country_code: int | None = None,
        alternate_mask_format: str | None = None,
        pager_phone: str | None = None,
        pager_extension: str | None = None,
        pager_country_code: int | None = None,
        pager_mask_format: str | None = None,
        aem_opt_out: bool | None = None,
        aem_bounce_back: bool | None = None,
        record_manager_id: str | None = None,
        quickbooks_id: str | None = None,
        nylas_contact_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsContactActWebApiContactsApi:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
            id_: The unique identifier (id) for this contact.
            id_status: The relative social or professional position of an individual within a group or organization.
            is_user: An indicator if this contact is also a user within the system.
            company: The organization that this contact is associated with.
            department: An area of special expertise or responsibility.
            company_id: The unique identifier (companyID) for a given companies.
            contact_type: The type of contact: Contact, Secondary, or User.
            name_prefix: A patronymic prefix.
            first_name: A personal given name.
            middle_name: A name between one's first name and surname.
            last_name: The family name or surname.
            name_suffix: Provides additional information about the person that identifies an individual position,
                educational degree, accreditation, orffice, or honors.
            full_name: The first name, any middle names, and surname of a contact. This may also include name prefixes
                and sufixes that are defined within Act!
            is_favorite: Assign this contact as a favorite.
            is_imported: Identifies last communication or action with a contact.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            is_private: Identifies last communication or action with a contact.
            acl: Access Levels
            last_results: Identifies last communication or action with a contact.
            last_email: Value sent with the request.
            last_attempt: Value sent with the request.
            last_reach: Value sent with the request.
            last_meeting: Value sent with the request.
            last_letter_sent: Value sent with the request.
            messenger_id: An online identifier alias.
            referred_by: Indicates how this contact came about.
            salutation: A gesture or utterance made as a greeting or acknowledgment.
            job_title: The title or position this contact holds.
            ama_score: The contact's
            email_address: A unique electronic address that an individual can be contacted.
            alt_email_address: A unique electronic address that an individual can be contacted.
            personal_email_address: A unique electronic address that an individual can be contacted.
            website: The contact's web site.
            birthday: The anniversary of the day on which a person was born.
            business_address: The contact's business address.
            business_phone: The contact's business phone number.
            business_extension: The contact's business phone number extension.
            business_country_code: The contact's business phone country code.
            business_mask_format: The contact's business phone mask format.
            mobile_phone: The contact's mobile phone number.
            mobile_extension: The contact's mobile phone extension.
            mobile_country_code: The contact's mobile phone country code.
            mobile_mask_format: The contact's mobile phone mask format.
            fax_phone: The contact's fax phone number.
            fax_extension: The contact's fax phone number extension.
            fax_country_code: The contact's fax phone country code.
            fax_mask_format: The contact's fax phone mask format.
            home_address: The contact's home address.
            home_phone: The contact's home phone number.
            home_extension: The contact's home phone extension.
            home_country_code: The contact's home phone country code.
            home_mask_format: The contact's home phone mask format.
            alternate_phone: The contact's alternate phone number.
            alternate_extension: The contact's alternate phone number extension.
            alternate_country_code: The contact's alternate phone country code.
            alternate_mask_format: The contact's alternate phone mask.
            pager_phone: The contact's pager phone number.
            pager_extension: The contact's pager phone number extension
            pager_country_code: The contact's pager phone country code.
            pager_mask_format: The contact's pager phone mask.
            aem_opt_out: Value sent with the request.
            aem_bounce_back: Value sent with the request.
            record_manager_id: The record manager.
            quickbooks_id: Quickbooks external Id to match record with quickbooks contact
            nylas_contact_id: Nylas contact Id to match record with a contact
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
            self._with_raw_response.contacts_put_contact_9_b5285_c5(
                contact_id,
                phone_format=phone_format,
                id_=id_,
                id_status=id_status,
                is_user=is_user,
                company=company,
                department=department,
                company_id=company_id,
                contact_type=contact_type,
                name_prefix=name_prefix,
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
                name_suffix=name_suffix,
                full_name=full_name,
                is_favorite=is_favorite,
                is_imported=is_imported,
                import_date=import_date,
                is_private=is_private,
                acl=acl,
                last_results=last_results,
                last_email=last_email,
                last_attempt=last_attempt,
                last_reach=last_reach,
                last_meeting=last_meeting,
                last_letter_sent=last_letter_sent,
                messenger_id=messenger_id,
                referred_by=referred_by,
                salutation=salutation,
                job_title=job_title,
                ama_score=ama_score,
                email_address=email_address,
                alt_email_address=alt_email_address,
                personal_email_address=personal_email_address,
                website=website,
                birthday=birthday,
                business_address=business_address,
                business_phone=business_phone,
                business_extension=business_extension,
                business_country_code=business_country_code,
                business_mask_format=business_mask_format,
                mobile_phone=mobile_phone,
                mobile_extension=mobile_extension,
                mobile_country_code=mobile_country_code,
                mobile_mask_format=mobile_mask_format,
                fax_phone=fax_phone,
                fax_extension=fax_extension,
                fax_country_code=fax_country_code,
                fax_mask_format=fax_mask_format,
                home_address=home_address,
                home_phone=home_phone,
                home_extension=home_extension,
                home_country_code=home_country_code,
                home_mask_format=home_mask_format,
                alternate_phone=alternate_phone,
                alternate_extension=alternate_extension,
                alternate_country_code=alternate_country_code,
                alternate_mask_format=alternate_mask_format,
                pager_phone=pager_phone,
                pager_extension=pager_extension,
                pager_country_code=pager_country_code,
                pager_mask_format=pager_mask_format,
                aem_opt_out=aem_opt_out,
                aem_bounce_back=aem_bounce_back,
                record_manager_id=record_manager_id,
                quickbooks_id=quickbooks_id,
                nylas_contact_id=nylas_contact_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    def contacts_put_duplicate_contacts_5_bfa5_e9_a(
        self,
        *,
        primary_fields: bool | None = None,
        contacts: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``PUT`` request.

        Args:
            primary_fields: Duplicate contact will only primary fields: {Primary Fields: True | All Fields: false
            contacts: List of contact identifiers.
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
            self._with_raw_response.contacts_put_duplicate_contacts_5_bfa5_e9_a(
                primary_fields=primary_fields, contacts=contacts, request_options=request_options
            ),
        )

    def contacts_put_duplicate_contacts_a9_b3_d92_a(
        self,
        contact_id: str,
        *,
        primary_fields: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            primary_fields: Duplicate contact will only primary fields: {Primary Fields: True | All Fields: false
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
            self._with_raw_response.contacts_put_duplicate_contacts_a9_b3_d92_a(
                contact_id, primary_fields=primary_fields, request_options=request_options
            ),
        )

    def contacts_put_hot_lead_subscription_2249_f5_f4(
        self, contact_id: str, *, active: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsContactsContactActWebApiContactsApi:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            active: If the contact will be subscribed to hot leads.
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
            self._with_raw_response.contacts_put_hot_lead_subscription_2249_f5_f4(
                contact_id, active=active, request_options=request_options
            ),
        )

    def contacts_put_web_info_802_ba403(
        self,
        id_template: str,
        link_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        href: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given WebInfo Group.
            link_id: The unique identifier (id) for a WebInfo Group HyperLink.
            id_: Value sent with the request.
            name: Name of the anchor link tag
            href: Specifies the URL of the page the link will redirect to.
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
            self._with_raw_response.contacts_put_web_info_802_ba403(
                id_template, link_id, id_=id_, name=name, href=href, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> ContactsWithRawResponse:
        return self._with_raw_response


class AsyncContacts:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncContactsWithRawResponse(client, server)

    async def contacts_delete_associated_contacts_from_company_01636144(
        self,
        company_id: str,
        *,
        contacts: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            contacts: List of contact identifiers.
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
            await self._with_raw_response.contacts_delete_associated_contacts_from_company_01636144(
                company_id, contacts=contacts, request_options=request_options
            ),
        )

    async def contacts_delete_associated_contacts_from_company_bf82_bc0_f(
        self, company_id: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            contact_id: The unique identifier (id) for a given contact.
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
            await self._with_raw_response.contacts_delete_associated_contacts_from_company_bf82_bc0_f(
                company_id, contact_id, request_options=request_options
            ),
        )

    async def contacts_delete_associated_contacts_from_group_62_f8_f0_fa(
        self, group_id: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            contact_id: The unique identifier (id) for a given contact.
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
            await self._with_raw_response.contacts_delete_associated_contacts_from_group_62_f8_f0_fa(
                group_id, contact_id, request_options=request_options
            ),
        )

    async def contacts_delete_associated_contacts_from_group_acb6_d180(
        self,
        group_id: str,
        *,
        contacts: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            contacts: List of contact identifiers.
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
            await self._with_raw_response.contacts_delete_associated_contacts_from_group_acb6_d180(
                group_id, contacts=contacts, request_options=request_options
            ),
        )

    async def contacts_delete_associated_contacts_from_opportunity_1_d52_afd2(
        self,
        opportunity_id: str,
        *,
        contacts: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            contacts: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.contacts_delete_associated_contacts_from_opportunity_1_d52_afd2(
                opportunity_id, contacts=contacts, request_options=request_options
            ),
        )

    async def contacts_delete_associated_contacts_from_opportunity_474_a1_a27(
        self, opportunity_id: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: BadRequest indicates that the request could not be understood by the server. BadRequest is sent
                when no other error is applicable, or if the exact error is unknown or does not have its own error code.
                Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate header
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.contacts_delete_associated_contacts_from_opportunity_474_a1_a27(
                opportunity_id, contact_id, request_options=request_options
            ),
        )

    async def contacts_delete_contact_59870332(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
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
            await self._with_raw_response.contacts_delete_contact_59870332(contact_id, request_options=request_options)
        )

    async def contacts_get_associated_contacts_from_company_34_a1_c438(
        self,
        company_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            phone_format: Value sent with the request.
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
            await self._with_raw_response.contacts_get_associated_contacts_from_company_34_a1_c438(
                company_id, phone_format=phone_format, request_options=request_options
            ),
        )

    async def contacts_get_associated_contacts_from_custom_entity_6197_f6_e7(
        self,
        entity_name: str,
        id_: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``GET`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given entity row
            phone_format: Value sent with the request.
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
            await self._with_raw_response.contacts_get_associated_contacts_from_custom_entity_6197_f6_e7(
                entity_name, id_, phone_format=phone_format, request_options=request_options
            ),
        )

    async def contacts_get_associated_contacts_from_group_8_fb71684(
        self,
        group_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            phone_format: Value sent with the request.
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
            await self._with_raw_response.contacts_get_associated_contacts_from_group_8_fb71684(
                group_id, phone_format=phone_format, request_options=request_options
            ),
        )

    async def contacts_get_associated_contacts_from_opportunity_25342_ca2(
        self,
        opportunity_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            phone_format: Value sent with the request.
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
            await self._with_raw_response.contacts_get_associated_contacts_from_opportunity_25342_ca2(
                opportunity_id, phone_format=phone_format, request_options=request_options
            ),
        )

    async def contacts_get_contact_access_level_1_fd81_cbe(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier for the contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.contacts_get_contact_access_level_1_fd81_cbe(
                contact_id, request_options=request_options
            ),
        )

    async def contacts_get_contact_web_info_52862_aa8(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsUsersWebInfo]:
        """Send a ``GET`` request.

        Args:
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
            await self._with_raw_response.contacts_get_contact_web_info_52862_aa8(request_options=request_options)
        )

    async def contacts_get_contact_e09_eb702(
        self,
        contact_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsContactActWebApiContactsApi:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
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
            await self._with_raw_response.contacts_get_contact_e09_eb702(
                contact_id, phone_format=phone_format, request_options=request_options
            ),
        )

    async def contacts_get_contacts_by_group_array_1477_f23_b(
        self,
        *,
        ids: list[str] | None = None,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``GET`` request.

        Args:
            ids: An comma-delimited string array of unique identifier (id) for a given group.
            phone_format: Value sent with the request.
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
            await self._with_raw_response.contacts_get_contacts_by_group_array_1477_f23_b(
                ids=ids, phone_format=phone_format, request_options=request_options
            ),
        )

    async def contacts_get_contacts_by_ids_55_f074_bd(
        self,
        ids: list[str],
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``GET`` request.

        Args:
            ids: A list of unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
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
            await self._with_raw_response.contacts_get_contacts_by_ids_55_f074_bd(
                ids, phone_format=phone_format, request_options=request_options
            ),
        )

    async def contacts_get_contacts_nearby_79_c9_a6_e2(
        self,
        latitude: float,
        longitude: float,
        radius: int,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``GET`` request.

        Args:
            latitude: The angular distance of a place north or south of the earth's equator, or of a celestial object
                north or south of the celestial equator, usually expressed in degrees and minutes.
            longitude: The angular distance of a place east or west of the meridian at Greenwich, England, or west of
                the standard meridian of a celestial object, usually expressed in degrees and minutes.
            radius: The circumference distance in kilometers from the given latitude and longitude.
            phone_format: Value sent with the request.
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
            await self._with_raw_response.contacts_get_contacts_nearby_79_c9_a6_e2(
                latitude, longitude, radius, phone_format=phone_format, request_options=request_options
            ),
        )

    async def contacts_get_contacts_70_c5959_a(
        self, *, phone_format: PhoneFormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``GET`` request.

        Args:
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.contacts_get_contacts_70_c5959_a(
                phone_format=phone_format, request_options=request_options
            ),
        )

    async def contacts_get_my_record_a9_bca3_eb(
        self, *, phone_format: PhoneFormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsContactsContactActWebApiContactsApi:
        """Send a ``GET`` request.

        Args:
            phone_format: Value sent with the request.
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
            await self._with_raw_response.contacts_get_my_record_a9_bca3_eb(
                phone_format=phone_format, request_options=request_options
            ),
        )

    async def contacts_patch_contact_7296_ff7_d(
        self,
        contact_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        id_: str | None = None,
        id_status: str | None = None,
        is_user: bool | None = None,
        company: str | None = None,
        department: str | None = None,
        company_id: str | None = None,
        contact_type: str | None = None,
        name_prefix: str | None = None,
        first_name: str | None = None,
        middle_name: str | None = None,
        last_name: str | None = None,
        name_suffix: str | None = None,
        full_name: str | None = None,
        is_favorite: bool | None = None,
        is_imported: bool | None = None,
        import_date: RFC3339DateTime | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        last_results: str | None = None,
        last_email: RFC3339DateTime | None = None,
        last_attempt: RFC3339DateTime | None = None,
        last_reach: RFC3339DateTime | None = None,
        last_meeting: RFC3339DateTime | None = None,
        last_letter_sent: RFC3339DateTime | None = None,
        messenger_id: str | None = None,
        referred_by: str | None = None,
        salutation: str | None = None,
        job_title: str | None = None,
        ama_score: int | None = None,
        email_address: str | None = None,
        alt_email_address: str | None = None,
        personal_email_address: str | None = None,
        website: str | None = None,
        birthday: RFC3339DateTime | None = None,
        business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None,
        business_phone: str | None = None,
        business_extension: str | None = None,
        business_country_code: int | None = None,
        business_mask_format: str | None = None,
        mobile_phone: str | None = None,
        mobile_extension: str | None = None,
        mobile_country_code: int | None = None,
        mobile_mask_format: str | None = None,
        fax_phone: str | None = None,
        fax_extension: str | None = None,
        fax_country_code: int | None = None,
        fax_mask_format: str | None = None,
        home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None,
        home_phone: str | None = None,
        home_extension: str | None = None,
        home_country_code: int | None = None,
        home_mask_format: str | None = None,
        alternate_phone: str | None = None,
        alternate_extension: str | None = None,
        alternate_country_code: int | None = None,
        alternate_mask_format: str | None = None,
        pager_phone: str | None = None,
        pager_extension: str | None = None,
        pager_country_code: int | None = None,
        pager_mask_format: str | None = None,
        aem_opt_out: bool | None = None,
        aem_bounce_back: bool | None = None,
        record_manager_id: str | None = None,
        quickbooks_id: str | None = None,
        nylas_contact_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsContactActWebApiContactsApi:
        """Send a ``PATCH`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
            id_: The unique identifier (id) for this contact.
            id_status: The relative social or professional position of an individual within a group or organization.
            is_user: An indicator if this contact is also a user within the system.
            company: The organization that this contact is associated with.
            department: An area of special expertise or responsibility.
            company_id: The unique identifier (companyID) for a given companies.
            contact_type: The type of contact: Contact, Secondary, or User.
            name_prefix: A patronymic prefix.
            first_name: A personal given name.
            middle_name: A name between one's first name and surname.
            last_name: The family name or surname.
            name_suffix: Provides additional information about the person that identifies an individual position,
                educational degree, accreditation, orffice, or honors.
            full_name: The first name, any middle names, and surname of a contact. This may also include name prefixes
                and sufixes that are defined within Act!
            is_favorite: Assign this contact as a favorite.
            is_imported: Identifies last communication or action with a contact.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            is_private: Identifies last communication or action with a contact.
            acl: Access Levels
            last_results: Identifies last communication or action with a contact.
            last_email: Value sent with the request.
            last_attempt: Value sent with the request.
            last_reach: Value sent with the request.
            last_meeting: Value sent with the request.
            last_letter_sent: Value sent with the request.
            messenger_id: An online identifier alias.
            referred_by: Indicates how this contact came about.
            salutation: A gesture or utterance made as a greeting or acknowledgment.
            job_title: The title or position this contact holds.
            ama_score: The contact's
            email_address: A unique electronic address that an individual can be contacted.
            alt_email_address: A unique electronic address that an individual can be contacted.
            personal_email_address: A unique electronic address that an individual can be contacted.
            website: The contact's web site.
            birthday: The anniversary of the day on which a person was born.
            business_address: The contact's business address.
            business_phone: The contact's business phone number.
            business_extension: The contact's business phone number extension.
            business_country_code: The contact's business phone country code.
            business_mask_format: The contact's business phone mask format.
            mobile_phone: The contact's mobile phone number.
            mobile_extension: The contact's mobile phone extension.
            mobile_country_code: The contact's mobile phone country code.
            mobile_mask_format: The contact's mobile phone mask format.
            fax_phone: The contact's fax phone number.
            fax_extension: The contact's fax phone number extension.
            fax_country_code: The contact's fax phone country code.
            fax_mask_format: The contact's fax phone mask format.
            home_address: The contact's home address.
            home_phone: The contact's home phone number.
            home_extension: The contact's home phone extension.
            home_country_code: The contact's home phone country code.
            home_mask_format: The contact's home phone mask format.
            alternate_phone: The contact's alternate phone number.
            alternate_extension: The contact's alternate phone number extension.
            alternate_country_code: The contact's alternate phone country code.
            alternate_mask_format: The contact's alternate phone mask.
            pager_phone: The contact's pager phone number.
            pager_extension: The contact's pager phone number extension
            pager_country_code: The contact's pager phone country code.
            pager_mask_format: The contact's pager phone mask.
            aem_opt_out: Value sent with the request.
            aem_bounce_back: Value sent with the request.
            record_manager_id: The record manager.
            quickbooks_id: Quickbooks external Id to match record with quickbooks contact
            nylas_contact_id: Nylas contact Id to match record with a contact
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
            await self._with_raw_response.contacts_patch_contact_7296_ff7_d(
                contact_id,
                phone_format=phone_format,
                id_=id_,
                id_status=id_status,
                is_user=is_user,
                company=company,
                department=department,
                company_id=company_id,
                contact_type=contact_type,
                name_prefix=name_prefix,
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
                name_suffix=name_suffix,
                full_name=full_name,
                is_favorite=is_favorite,
                is_imported=is_imported,
                import_date=import_date,
                is_private=is_private,
                acl=acl,
                last_results=last_results,
                last_email=last_email,
                last_attempt=last_attempt,
                last_reach=last_reach,
                last_meeting=last_meeting,
                last_letter_sent=last_letter_sent,
                messenger_id=messenger_id,
                referred_by=referred_by,
                salutation=salutation,
                job_title=job_title,
                ama_score=ama_score,
                email_address=email_address,
                alt_email_address=alt_email_address,
                personal_email_address=personal_email_address,
                website=website,
                birthday=birthday,
                business_address=business_address,
                business_phone=business_phone,
                business_extension=business_extension,
                business_country_code=business_country_code,
                business_mask_format=business_mask_format,
                mobile_phone=mobile_phone,
                mobile_extension=mobile_extension,
                mobile_country_code=mobile_country_code,
                mobile_mask_format=mobile_mask_format,
                fax_phone=fax_phone,
                fax_extension=fax_extension,
                fax_country_code=fax_country_code,
                fax_mask_format=fax_mask_format,
                home_address=home_address,
                home_phone=home_phone,
                home_extension=home_extension,
                home_country_code=home_country_code,
                home_mask_format=home_mask_format,
                alternate_phone=alternate_phone,
                alternate_extension=alternate_extension,
                alternate_country_code=alternate_country_code,
                alternate_mask_format=alternate_mask_format,
                pager_phone=pager_phone,
                pager_extension=pager_extension,
                pager_country_code=pager_country_code,
                pager_mask_format=pager_mask_format,
                aem_opt_out=aem_opt_out,
                aem_bounce_back=aem_bounce_back,
                record_manager_id=record_manager_id,
                quickbooks_id=quickbooks_id,
                nylas_contact_id=nylas_contact_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    async def contacts_post_contact_03914590(
        self,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        id_: str | None = None,
        id_status: str | None = None,
        is_user: bool | None = None,
        company: str | None = None,
        department: str | None = None,
        company_id: str | None = None,
        contact_type: str | None = None,
        name_prefix: str | None = None,
        first_name: str | None = None,
        middle_name: str | None = None,
        last_name: str | None = None,
        name_suffix: str | None = None,
        full_name: str | None = None,
        is_favorite: bool | None = None,
        is_imported: bool | None = None,
        import_date: RFC3339DateTime | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        last_results: str | None = None,
        last_email: RFC3339DateTime | None = None,
        last_attempt: RFC3339DateTime | None = None,
        last_reach: RFC3339DateTime | None = None,
        last_meeting: RFC3339DateTime | None = None,
        last_letter_sent: RFC3339DateTime | None = None,
        messenger_id: str | None = None,
        referred_by: str | None = None,
        salutation: str | None = None,
        job_title: str | None = None,
        ama_score: int | None = None,
        email_address: str | None = None,
        alt_email_address: str | None = None,
        personal_email_address: str | None = None,
        website: str | None = None,
        birthday: RFC3339DateTime | None = None,
        business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None,
        business_phone: str | None = None,
        business_extension: str | None = None,
        business_country_code: int | None = None,
        business_mask_format: str | None = None,
        mobile_phone: str | None = None,
        mobile_extension: str | None = None,
        mobile_country_code: int | None = None,
        mobile_mask_format: str | None = None,
        fax_phone: str | None = None,
        fax_extension: str | None = None,
        fax_country_code: int | None = None,
        fax_mask_format: str | None = None,
        home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None,
        home_phone: str | None = None,
        home_extension: str | None = None,
        home_country_code: int | None = None,
        home_mask_format: str | None = None,
        alternate_phone: str | None = None,
        alternate_extension: str | None = None,
        alternate_country_code: int | None = None,
        alternate_mask_format: str | None = None,
        pager_phone: str | None = None,
        pager_extension: str | None = None,
        pager_country_code: int | None = None,
        pager_mask_format: str | None = None,
        aem_opt_out: bool | None = None,
        aem_bounce_back: bool | None = None,
        record_manager_id: str | None = None,
        quickbooks_id: str | None = None,
        nylas_contact_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsContactActWebApiContactsApi:
        """Send a ``POST`` request.

        Args:
            phone_format: Value sent with the request.
            id_: The unique identifier (id) for this contact.
            id_status: The relative social or professional position of an individual within a group or organization.
            is_user: An indicator if this contact is also a user within the system.
            company: The organization that this contact is associated with.
            department: An area of special expertise or responsibility.
            company_id: The unique identifier (companyID) for a given companies.
            contact_type: The type of contact: Contact, Secondary, or User.
            name_prefix: A patronymic prefix.
            first_name: A personal given name.
            middle_name: A name between one's first name and surname.
            last_name: The family name or surname.
            name_suffix: Provides additional information about the person that identifies an individual position,
                educational degree, accreditation, orffice, or honors.
            full_name: The first name, any middle names, and surname of a contact. This may also include name prefixes
                and sufixes that are defined within Act!
            is_favorite: Assign this contact as a favorite.
            is_imported: Identifies last communication or action with a contact.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            is_private: Identifies last communication or action with a contact.
            acl: Access Levels
            last_results: Identifies last communication or action with a contact.
            last_email: Value sent with the request.
            last_attempt: Value sent with the request.
            last_reach: Value sent with the request.
            last_meeting: Value sent with the request.
            last_letter_sent: Value sent with the request.
            messenger_id: An online identifier alias.
            referred_by: Indicates how this contact came about.
            salutation: A gesture or utterance made as a greeting or acknowledgment.
            job_title: The title or position this contact holds.
            ama_score: The contact's
            email_address: A unique electronic address that an individual can be contacted.
            alt_email_address: A unique electronic address that an individual can be contacted.
            personal_email_address: A unique electronic address that an individual can be contacted.
            website: The contact's web site.
            birthday: The anniversary of the day on which a person was born.
            business_address: The contact's business address.
            business_phone: The contact's business phone number.
            business_extension: The contact's business phone number extension.
            business_country_code: The contact's business phone country code.
            business_mask_format: The contact's business phone mask format.
            mobile_phone: The contact's mobile phone number.
            mobile_extension: The contact's mobile phone extension.
            mobile_country_code: The contact's mobile phone country code.
            mobile_mask_format: The contact's mobile phone mask format.
            fax_phone: The contact's fax phone number.
            fax_extension: The contact's fax phone number extension.
            fax_country_code: The contact's fax phone country code.
            fax_mask_format: The contact's fax phone mask format.
            home_address: The contact's home address.
            home_phone: The contact's home phone number.
            home_extension: The contact's home phone extension.
            home_country_code: The contact's home phone country code.
            home_mask_format: The contact's home phone mask format.
            alternate_phone: The contact's alternate phone number.
            alternate_extension: The contact's alternate phone number extension.
            alternate_country_code: The contact's alternate phone country code.
            alternate_mask_format: The contact's alternate phone mask.
            pager_phone: The contact's pager phone number.
            pager_extension: The contact's pager phone number extension
            pager_country_code: The contact's pager phone country code.
            pager_mask_format: The contact's pager phone mask.
            aem_opt_out: Value sent with the request.
            aem_bounce_back: Value sent with the request.
            record_manager_id: The record manager.
            quickbooks_id: Quickbooks external Id to match record with quickbooks contact
            nylas_contact_id: Nylas contact Id to match record with a contact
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
            await self._with_raw_response.contacts_post_contact_03914590(
                phone_format=phone_format,
                id_=id_,
                id_status=id_status,
                is_user=is_user,
                company=company,
                department=department,
                company_id=company_id,
                contact_type=contact_type,
                name_prefix=name_prefix,
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
                name_suffix=name_suffix,
                full_name=full_name,
                is_favorite=is_favorite,
                is_imported=is_imported,
                import_date=import_date,
                is_private=is_private,
                acl=acl,
                last_results=last_results,
                last_email=last_email,
                last_attempt=last_attempt,
                last_reach=last_reach,
                last_meeting=last_meeting,
                last_letter_sent=last_letter_sent,
                messenger_id=messenger_id,
                referred_by=referred_by,
                salutation=salutation,
                job_title=job_title,
                ama_score=ama_score,
                email_address=email_address,
                alt_email_address=alt_email_address,
                personal_email_address=personal_email_address,
                website=website,
                birthday=birthday,
                business_address=business_address,
                business_phone=business_phone,
                business_extension=business_extension,
                business_country_code=business_country_code,
                business_mask_format=business_mask_format,
                mobile_phone=mobile_phone,
                mobile_extension=mobile_extension,
                mobile_country_code=mobile_country_code,
                mobile_mask_format=mobile_mask_format,
                fax_phone=fax_phone,
                fax_extension=fax_extension,
                fax_country_code=fax_country_code,
                fax_mask_format=fax_mask_format,
                home_address=home_address,
                home_phone=home_phone,
                home_extension=home_extension,
                home_country_code=home_country_code,
                home_mask_format=home_mask_format,
                alternate_phone=alternate_phone,
                alternate_extension=alternate_extension,
                alternate_country_code=alternate_country_code,
                alternate_mask_format=alternate_mask_format,
                pager_phone=pager_phone,
                pager_extension=pager_extension,
                pager_country_code=pager_country_code,
                pager_mask_format=pager_mask_format,
                aem_opt_out=aem_opt_out,
                aem_bounce_back=aem_bounce_back,
                record_manager_id=record_manager_id,
                quickbooks_id=quickbooks_id,
                nylas_contact_id=nylas_contact_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    async def contacts_put_associated_contacts_to_company_621_af2_e3(
        self, company_id: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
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
            await self._with_raw_response.contacts_put_associated_contacts_to_company_621_af2_e3(
                company_id, contact_id, request_options=request_options
            ),
        )

    async def contacts_put_associated_contacts_to_company_aff2_f533(
        self,
        company_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        contacts: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            phone_format: Value sent with the request.
            contacts: List of contact identifiers.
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
            await self._with_raw_response.contacts_put_associated_contacts_to_company_aff2_f533(
                company_id, phone_format=phone_format, contacts=contacts, request_options=request_options
            ),
        )

    async def contacts_put_associated_contacts_to_group_4264268_c(
        self,
        group_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        contacts: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            phone_format: Value sent with the request.
            contacts: List of contact identifiers.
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
            await self._with_raw_response.contacts_put_associated_contacts_to_group_4264268_c(
                group_id, phone_format=phone_format, contacts=contacts, request_options=request_options
            ),
        )

    async def contacts_put_associated_contacts_to_group_f1_ca97_f7(
        self, group_id: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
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
            await self._with_raw_response.contacts_put_associated_contacts_to_group_f1_ca97_f7(
                group_id, contact_id, request_options=request_options
            ),
        )

    async def contacts_put_associated_contacts_to_opportunity_098_f6405(
        self, opportunity_id: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            contact_id: The unique identifier (id) for a given contact.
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
            await self._with_raw_response.contacts_put_associated_contacts_to_opportunity_098_f6405(
                opportunity_id, contact_id, request_options=request_options
            ),
        )

    async def contacts_put_associated_contacts_to_opportunity_c1_b26508(
        self,
        opportunity_id: str,
        *,
        contacts: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            contacts: List of contact identifiers.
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
            await self._with_raw_response.contacts_put_associated_contacts_to_opportunity_c1_b26508(
                opportunity_id, contacts=contacts, request_options=request_options
            ),
        )

    async def contacts_put_contact_accessors_626023_e8(
        self,
        contact_id: str,
        *,
        type_: TypeOrStr | None = None,
        accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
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
            await self._with_raw_response.contacts_put_contact_accessors_626023_e8(
                contact_id, type_=type_, accessors=accessors, request_options=request_options
            ),
        )

    async def contacts_put_contact_9_b5285_c5(
        self,
        contact_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        id_: str | None = None,
        id_status: str | None = None,
        is_user: bool | None = None,
        company: str | None = None,
        department: str | None = None,
        company_id: str | None = None,
        contact_type: str | None = None,
        name_prefix: str | None = None,
        first_name: str | None = None,
        middle_name: str | None = None,
        last_name: str | None = None,
        name_suffix: str | None = None,
        full_name: str | None = None,
        is_favorite: bool | None = None,
        is_imported: bool | None = None,
        import_date: RFC3339DateTime | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        last_results: str | None = None,
        last_email: RFC3339DateTime | None = None,
        last_attempt: RFC3339DateTime | None = None,
        last_reach: RFC3339DateTime | None = None,
        last_meeting: RFC3339DateTime | None = None,
        last_letter_sent: RFC3339DateTime | None = None,
        messenger_id: str | None = None,
        referred_by: str | None = None,
        salutation: str | None = None,
        job_title: str | None = None,
        ama_score: int | None = None,
        email_address: str | None = None,
        alt_email_address: str | None = None,
        personal_email_address: str | None = None,
        website: str | None = None,
        birthday: RFC3339DateTime | None = None,
        business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None,
        business_phone: str | None = None,
        business_extension: str | None = None,
        business_country_code: int | None = None,
        business_mask_format: str | None = None,
        mobile_phone: str | None = None,
        mobile_extension: str | None = None,
        mobile_country_code: int | None = None,
        mobile_mask_format: str | None = None,
        fax_phone: str | None = None,
        fax_extension: str | None = None,
        fax_country_code: int | None = None,
        fax_mask_format: str | None = None,
        home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None,
        home_phone: str | None = None,
        home_extension: str | None = None,
        home_country_code: int | None = None,
        home_mask_format: str | None = None,
        alternate_phone: str | None = None,
        alternate_extension: str | None = None,
        alternate_country_code: int | None = None,
        alternate_mask_format: str | None = None,
        pager_phone: str | None = None,
        pager_extension: str | None = None,
        pager_country_code: int | None = None,
        pager_mask_format: str | None = None,
        aem_opt_out: bool | None = None,
        aem_bounce_back: bool | None = None,
        record_manager_id: str | None = None,
        quickbooks_id: str | None = None,
        nylas_contact_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsContactActWebApiContactsApi:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
            id_: The unique identifier (id) for this contact.
            id_status: The relative social or professional position of an individual within a group or organization.
            is_user: An indicator if this contact is also a user within the system.
            company: The organization that this contact is associated with.
            department: An area of special expertise or responsibility.
            company_id: The unique identifier (companyID) for a given companies.
            contact_type: The type of contact: Contact, Secondary, or User.
            name_prefix: A patronymic prefix.
            first_name: A personal given name.
            middle_name: A name between one's first name and surname.
            last_name: The family name or surname.
            name_suffix: Provides additional information about the person that identifies an individual position,
                educational degree, accreditation, orffice, or honors.
            full_name: The first name, any middle names, and surname of a contact. This may also include name prefixes
                and sufixes that are defined within Act!
            is_favorite: Assign this contact as a favorite.
            is_imported: Identifies last communication or action with a contact.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            is_private: Identifies last communication or action with a contact.
            acl: Access Levels
            last_results: Identifies last communication or action with a contact.
            last_email: Value sent with the request.
            last_attempt: Value sent with the request.
            last_reach: Value sent with the request.
            last_meeting: Value sent with the request.
            last_letter_sent: Value sent with the request.
            messenger_id: An online identifier alias.
            referred_by: Indicates how this contact came about.
            salutation: A gesture or utterance made as a greeting or acknowledgment.
            job_title: The title or position this contact holds.
            ama_score: The contact's
            email_address: A unique electronic address that an individual can be contacted.
            alt_email_address: A unique electronic address that an individual can be contacted.
            personal_email_address: A unique electronic address that an individual can be contacted.
            website: The contact's web site.
            birthday: The anniversary of the day on which a person was born.
            business_address: The contact's business address.
            business_phone: The contact's business phone number.
            business_extension: The contact's business phone number extension.
            business_country_code: The contact's business phone country code.
            business_mask_format: The contact's business phone mask format.
            mobile_phone: The contact's mobile phone number.
            mobile_extension: The contact's mobile phone extension.
            mobile_country_code: The contact's mobile phone country code.
            mobile_mask_format: The contact's mobile phone mask format.
            fax_phone: The contact's fax phone number.
            fax_extension: The contact's fax phone number extension.
            fax_country_code: The contact's fax phone country code.
            fax_mask_format: The contact's fax phone mask format.
            home_address: The contact's home address.
            home_phone: The contact's home phone number.
            home_extension: The contact's home phone extension.
            home_country_code: The contact's home phone country code.
            home_mask_format: The contact's home phone mask format.
            alternate_phone: The contact's alternate phone number.
            alternate_extension: The contact's alternate phone number extension.
            alternate_country_code: The contact's alternate phone country code.
            alternate_mask_format: The contact's alternate phone mask.
            pager_phone: The contact's pager phone number.
            pager_extension: The contact's pager phone number extension
            pager_country_code: The contact's pager phone country code.
            pager_mask_format: The contact's pager phone mask.
            aem_opt_out: Value sent with the request.
            aem_bounce_back: Value sent with the request.
            record_manager_id: The record manager.
            quickbooks_id: Quickbooks external Id to match record with quickbooks contact
            nylas_contact_id: Nylas contact Id to match record with a contact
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
            await self._with_raw_response.contacts_put_contact_9_b5285_c5(
                contact_id,
                phone_format=phone_format,
                id_=id_,
                id_status=id_status,
                is_user=is_user,
                company=company,
                department=department,
                company_id=company_id,
                contact_type=contact_type,
                name_prefix=name_prefix,
                first_name=first_name,
                middle_name=middle_name,
                last_name=last_name,
                name_suffix=name_suffix,
                full_name=full_name,
                is_favorite=is_favorite,
                is_imported=is_imported,
                import_date=import_date,
                is_private=is_private,
                acl=acl,
                last_results=last_results,
                last_email=last_email,
                last_attempt=last_attempt,
                last_reach=last_reach,
                last_meeting=last_meeting,
                last_letter_sent=last_letter_sent,
                messenger_id=messenger_id,
                referred_by=referred_by,
                salutation=salutation,
                job_title=job_title,
                ama_score=ama_score,
                email_address=email_address,
                alt_email_address=alt_email_address,
                personal_email_address=personal_email_address,
                website=website,
                birthday=birthday,
                business_address=business_address,
                business_phone=business_phone,
                business_extension=business_extension,
                business_country_code=business_country_code,
                business_mask_format=business_mask_format,
                mobile_phone=mobile_phone,
                mobile_extension=mobile_extension,
                mobile_country_code=mobile_country_code,
                mobile_mask_format=mobile_mask_format,
                fax_phone=fax_phone,
                fax_extension=fax_extension,
                fax_country_code=fax_country_code,
                fax_mask_format=fax_mask_format,
                home_address=home_address,
                home_phone=home_phone,
                home_extension=home_extension,
                home_country_code=home_country_code,
                home_mask_format=home_mask_format,
                alternate_phone=alternate_phone,
                alternate_extension=alternate_extension,
                alternate_country_code=alternate_country_code,
                alternate_mask_format=alternate_mask_format,
                pager_phone=pager_phone,
                pager_extension=pager_extension,
                pager_country_code=pager_country_code,
                pager_mask_format=pager_mask_format,
                aem_opt_out=aem_opt_out,
                aem_bounce_back=aem_bounce_back,
                record_manager_id=record_manager_id,
                quickbooks_id=quickbooks_id,
                nylas_contact_id=nylas_contact_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    async def contacts_put_duplicate_contacts_5_bfa5_e9_a(
        self,
        *,
        primary_fields: bool | None = None,
        contacts: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``PUT`` request.

        Args:
            primary_fields: Duplicate contact will only primary fields: {Primary Fields: True | All Fields: false
            contacts: List of contact identifiers.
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
            await self._with_raw_response.contacts_put_duplicate_contacts_5_bfa5_e9_a(
                primary_fields=primary_fields, contacts=contacts, request_options=request_options
            ),
        )

    async def contacts_put_duplicate_contacts_a9_b3_d92_a(
        self,
        contact_id: str,
        *,
        primary_fields: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiContactsApi]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            primary_fields: Duplicate contact will only primary fields: {Primary Fields: True | All Fields: false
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
            await self._with_raw_response.contacts_put_duplicate_contacts_a9_b3_d92_a(
                contact_id, primary_fields=primary_fields, request_options=request_options
            ),
        )

    async def contacts_put_hot_lead_subscription_2249_f5_f4(
        self, contact_id: str, *, active: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsContactsContactActWebApiContactsApi:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            active: If the contact will be subscribed to hot leads.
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
            await self._with_raw_response.contacts_put_hot_lead_subscription_2249_f5_f4(
                contact_id, active=active, request_options=request_options
            ),
        )

    async def contacts_put_web_info_802_ba403(
        self,
        id_template: str,
        link_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        href: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given WebInfo Group.
            link_id: The unique identifier (id) for a WebInfo Group HyperLink.
            id_: Value sent with the request.
            name: Name of the anchor link tag
            href: Specifies the URL of the page the link will redirect to.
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
            await self._with_raw_response.contacts_put_web_info_802_ba403(
                id_template, link_id, id_=id_, name=name, href=href, request_options=request_options
            ),
        )

    @property
    def with_raw_response(self) -> AsyncContactsWithRawResponse:
        return self._with_raw_response


class ContactsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def contacts_delete_associated_contacts_from_company_01636144(
        self, company_id: str, *, contacts: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ContactsDeleteAssociatedContactsFromCompany01636144ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            contacts: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/companies/{companyId}/associated-contacts"),
            path_params=[param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("contacts", contacts)),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=contacts_delete_associated_contacts_from_company01636144_error_mapper,
            request_options=request_options,
        )

    def contacts_delete_associated_contacts_from_company_bf82_bc0_f(
        self, company_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ContactsDeleteAssociatedContactsFromCompanyBf82Bc0FErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/companies/{companyId}/associated-contacts/{contactId}"),
            path_params=[param[str]("companyId", company_id), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=contacts_delete_associated_contacts_from_company_bf82_bc0_f_error_mapper,
            request_options=request_options,
        )

    def contacts_delete_associated_contacts_from_group_62_f8_f0_fa(
        self, group_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ContactsDeleteAssociatedContactsFromGroup62F8F0FaErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/groups/{groupId}/associated-contacts/{contactId}"),
            path_params=[param[str]("groupId", group_id), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=contacts_delete_associated_contacts_from_group62_f8_f0_fa_error_mapper,
            request_options=request_options,
        )

    def contacts_delete_associated_contacts_from_group_acb6_d180(
        self, group_id: str, *, contacts: list[str] | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ContactsDeleteAssociatedContactsFromGroupAcb6D180ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            contacts: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/groups/{groupId}/associated-contacts"),
            path_params=[param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("contacts", contacts)),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=contacts_delete_associated_contacts_from_group_acb6_d180_error_mapper,
            request_options=request_options,
        )

    def contacts_delete_associated_contacts_from_opportunity_1_d52_afd2(
        self,
        opportunity_id: str,
        *,
        contacts: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsDeleteAssociatedContactsFromOpportunity1D52Afd2ErrorBody,
    ]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            contacts: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-contacts"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("contacts", contacts)),
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_delete_associated_contacts_from_opportunity1_d52_afd2_error_mapper,
            request_options=request_options,
        )

    def contacts_delete_associated_contacts_from_opportunity_474_a1_a27(
        self, opportunity_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsDeleteAssociatedContactsFromOpportunity474A1A27ErrorBody,
    ]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-contacts/{contactId}"),
            path_params=[param[str]("opportunityId", opportunity_id), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_delete_associated_contacts_from_opportunity474_a1_a27_error_mapper,
            request_options=request_options,
        )

    def contacts_delete_contact_59870332(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ContactsDeleteContact59870332ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=contacts_delete_contact59870332_error_mapper,
            request_options=request_options,
        )

    def contacts_get_associated_contacts_from_company_34_a1_c438(
        self,
        company_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsGetAssociatedContactsFromCompany34A1C438ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/{companyId}/associated-contacts"),
            path_params=[param[str]("companyId", company_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_get_associated_contacts_from_company34_a1_c438_error_mapper,
            request_options=request_options,
        )

    def contacts_get_associated_contacts_from_custom_entity_6197_f6_e7(
        self,
        entity_name: str,
        id_: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsGetAssociatedContactsFromCustomEntity6197F6E7ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given entity row
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/{entityName}/{id}/associated-contacts"),
            path_params=[param[str]("entityName", entity_name), param[str]("id", id_)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_get_associated_contacts_from_custom_entity6197_f6_e7_error_mapper,
            request_options=request_options,
        )

    def contacts_get_associated_contacts_from_group_8_fb71684(
        self,
        group_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsGetAssociatedContactsFromGroup8Fb71684ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups/{groupId}/associated-contacts"),
            path_params=[param[str]("groupId", group_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_get_associated_contacts_from_group8_fb71684_error_mapper,
            request_options=request_options,
        )

    def contacts_get_associated_contacts_from_opportunity_25342_ca2(
        self,
        opportunity_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsGetAssociatedContactsFromOpportunity25342Ca2ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-contacts"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_get_associated_contacts_from_opportunity25342_ca2_error_mapper,
            request_options=request_options,
        )

    def contacts_get_contact_access_level_1_fd81_cbe(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, ContactsGetContactAccessLevel1Fd81CbeErrorBody]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier for the contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{contactId}/access"),
            path_params=[param[str]("contactId", contact_id)],
            decoder=json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=contacts_get_contact_access_level1_fd81_cbe_error_mapper,
            request_options=request_options,
        )

    def contacts_get_contact_web_info_52862_aa8(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsUsersWebInfo], ContactsGetContactWebInfo52862Aa8ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/webinfo"),
            decoder=json_decoder[list[ActWebApiModelsUsersWebInfo]],
            error_mapper=contacts_get_contact_web_info52862_aa8_error_mapper,
            request_options=request_options,
        )

    def contacts_get_contact_e09_eb702(
        self,
        contact_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsGetContactE09Eb702ErrorBody]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{contactId}"),
            path_params=[param[str]("contactId", contact_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=json_decoder[ActWebApiModelsContactsContactActWebApiContactsApi],
            error_mapper=contacts_get_contact_e09_eb702_error_mapper,
            request_options=request_options,
        )

    def contacts_get_contacts_by_group_array_1477_f23_b(
        self,
        *,
        ids: list[str] | None = None,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsGetContactsByGroupArray1477F23BErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            ids: An comma-delimited string array of unique identifier (id) for a given group.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/group-contacts"),
            query_params=[
                param[list[str] | None]("ids", ids),
                param[PhoneFormatOrStr | None]("phoneFormat", phone_format),
            ],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_get_contacts_by_group_array1477_f23_b_error_mapper,
            request_options=request_options,
        )

    def contacts_get_contacts_by_ids_55_f074_bd(
        self,
        ids: list[str],
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsGetContactsByIds55F074BdErrorBody]:
        """Send a ``GET`` request.

        Args:
            ids: A list of unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/by-ids"),
            query_params=[param[list[str]]("ids", ids), param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_get_contacts_by_ids55_f074_bd_error_mapper,
            request_options=request_options,
        )

    def contacts_get_contacts_nearby_79_c9_a6_e2(
        self,
        latitude: float,
        longitude: float,
        radius: int,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsGetContactsNearby79C9A6E2ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            latitude: The angular distance of a place north or south of the earth's equator, or of a celestial object
                north or south of the celestial equator, usually expressed in degrees and minutes.
            longitude: The angular distance of a place east or west of the meridian at Greenwich, England, or west of
                the standard meridian of a celestial object, usually expressed in degrees and minutes.
            radius: The circumference distance in kilometers from the given latitude and longitude.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/nearby"),
            query_params=[
                param[float]("latitude", latitude),
                param[float]("longitude", longitude),
                param[int]("radius", radius),
                param[PhoneFormatOrStr | None]("phoneFormat", phone_format),
            ],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_get_contacts_nearby79_c9_a6_e2_error_mapper,
            request_options=request_options,
        )

    def contacts_get_contacts_70_c5959_a(
        self, *, phone_format: PhoneFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsGetContacts70C5959AErrorBody]:
        """Send a ``GET`` request.

        Args:
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts"),
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_get_contacts70_c5959_a_error_mapper,
            request_options=request_options,
        )

    def contacts_get_my_record_a9_bca3_eb(
        self, *, phone_format: PhoneFormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsGetMyRecordA9Bca3EbErrorBody]:
        """Send a ``GET`` request.

        Args:
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/myrecord"),
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=json_decoder[ActWebApiModelsContactsContactActWebApiContactsApi],
            error_mapper=contacts_get_my_record_a9_bca3_eb_error_mapper,
            request_options=request_options,
        )

    def contacts_patch_contact_7296_ff7_d(
        self,
        contact_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        id_: str | None = None,
        id_status: str | None = None,
        is_user: bool | None = None,
        company: str | None = None,
        department: str | None = None,
        company_id: str | None = None,
        contact_type: str | None = None,
        name_prefix: str | None = None,
        first_name: str | None = None,
        middle_name: str | None = None,
        last_name: str | None = None,
        name_suffix: str | None = None,
        full_name: str | None = None,
        is_favorite: bool | None = None,
        is_imported: bool | None = None,
        import_date: RFC3339DateTime | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        last_results: str | None = None,
        last_email: RFC3339DateTime | None = None,
        last_attempt: RFC3339DateTime | None = None,
        last_reach: RFC3339DateTime | None = None,
        last_meeting: RFC3339DateTime | None = None,
        last_letter_sent: RFC3339DateTime | None = None,
        messenger_id: str | None = None,
        referred_by: str | None = None,
        salutation: str | None = None,
        job_title: str | None = None,
        ama_score: int | None = None,
        email_address: str | None = None,
        alt_email_address: str | None = None,
        personal_email_address: str | None = None,
        website: str | None = None,
        birthday: RFC3339DateTime | None = None,
        business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None,
        business_phone: str | None = None,
        business_extension: str | None = None,
        business_country_code: int | None = None,
        business_mask_format: str | None = None,
        mobile_phone: str | None = None,
        mobile_extension: str | None = None,
        mobile_country_code: int | None = None,
        mobile_mask_format: str | None = None,
        fax_phone: str | None = None,
        fax_extension: str | None = None,
        fax_country_code: int | None = None,
        fax_mask_format: str | None = None,
        home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None,
        home_phone: str | None = None,
        home_extension: str | None = None,
        home_country_code: int | None = None,
        home_mask_format: str | None = None,
        alternate_phone: str | None = None,
        alternate_extension: str | None = None,
        alternate_country_code: int | None = None,
        alternate_mask_format: str | None = None,
        pager_phone: str | None = None,
        pager_extension: str | None = None,
        pager_country_code: int | None = None,
        pager_mask_format: str | None = None,
        aem_opt_out: bool | None = None,
        aem_bounce_back: bool | None = None,
        record_manager_id: str | None = None,
        quickbooks_id: str | None = None,
        nylas_contact_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsPatchContact7296Ff7DErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
            id_: The unique identifier (id) for this contact.
            id_status: The relative social or professional position of an individual within a group or organization.
            is_user: An indicator if this contact is also a user within the system.
            company: The organization that this contact is associated with.
            department: An area of special expertise or responsibility.
            company_id: The unique identifier (companyID) for a given companies.
            contact_type: The type of contact: Contact, Secondary, or User.
            name_prefix: A patronymic prefix.
            first_name: A personal given name.
            middle_name: A name between one's first name and surname.
            last_name: The family name or surname.
            name_suffix: Provides additional information about the person that identifies an individual position,
                educational degree, accreditation, orffice, or honors.
            full_name: The first name, any middle names, and surname of a contact. This may also include name prefixes
                and sufixes that are defined within Act!
            is_favorite: Assign this contact as a favorite.
            is_imported: Identifies last communication or action with a contact.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            is_private: Identifies last communication or action with a contact.
            acl: Access Levels
            last_results: Identifies last communication or action with a contact.
            last_email: Value sent with the request.
            last_attempt: Value sent with the request.
            last_reach: Value sent with the request.
            last_meeting: Value sent with the request.
            last_letter_sent: Value sent with the request.
            messenger_id: An online identifier alias.
            referred_by: Indicates how this contact came about.
            salutation: A gesture or utterance made as a greeting or acknowledgment.
            job_title: The title or position this contact holds.
            ama_score: The contact's
            email_address: A unique electronic address that an individual can be contacted.
            alt_email_address: A unique electronic address that an individual can be contacted.
            personal_email_address: A unique electronic address that an individual can be contacted.
            website: The contact's web site.
            birthday: The anniversary of the day on which a person was born.
            business_address: The contact's business address.
            business_phone: The contact's business phone number.
            business_extension: The contact's business phone number extension.
            business_country_code: The contact's business phone country code.
            business_mask_format: The contact's business phone mask format.
            mobile_phone: The contact's mobile phone number.
            mobile_extension: The contact's mobile phone extension.
            mobile_country_code: The contact's mobile phone country code.
            mobile_mask_format: The contact's mobile phone mask format.
            fax_phone: The contact's fax phone number.
            fax_extension: The contact's fax phone number extension.
            fax_country_code: The contact's fax phone country code.
            fax_mask_format: The contact's fax phone mask format.
            home_address: The contact's home address.
            home_phone: The contact's home phone number.
            home_extension: The contact's home phone extension.
            home_country_code: The contact's home phone country code.
            home_mask_format: The contact's home phone mask format.
            alternate_phone: The contact's alternate phone number.
            alternate_extension: The contact's alternate phone number extension.
            alternate_country_code: The contact's alternate phone country code.
            alternate_mask_format: The contact's alternate phone mask.
            pager_phone: The contact's pager phone number.
            pager_extension: The contact's pager phone number extension
            pager_country_code: The contact's pager phone country code.
            pager_mask_format: The contact's pager phone mask.
            aem_opt_out: Value sent with the request.
            aem_bounce_back: Value sent with the request.
            record_manager_id: The record manager.
            quickbooks_id: Quickbooks external Id to match record with quickbooks contact
            nylas_contact_id: Nylas contact Id to match record with a contact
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
            url_template=self._server.default("/api/contacts/{contactId}"),
            path_params=[param[str]("contactId", contact_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("idStatus", id_status),
                param[bool | None]("isUser", is_user),
                param[str | None]("company", company),
                param[str | None]("department", department),
                param[str | None]("companyID", company_id),
                param[str | None]("contactType", contact_type),
                param[str | None]("namePrefix", name_prefix),
                param[str | None]("firstName", first_name),
                param[str | None]("middleName", middle_name),
                param[str | None]("lastName", last_name),
                param[str | None]("nameSuffix", name_suffix),
                param[str | None]("fullName", full_name),
                param[bool | None]("isFavorite", is_favorite),
                param[bool | None]("isImported", is_imported),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[str | None]("lastResults", last_results),
                param[RFC3339DateTime | None]("lastEmail", last_email),
                param[RFC3339DateTime | None]("lastAttempt", last_attempt),
                param[RFC3339DateTime | None]("lastReach", last_reach),
                param[RFC3339DateTime | None]("lastMeeting", last_meeting),
                param[RFC3339DateTime | None]("lastLetterSent", last_letter_sent),
                param[str | None]("messengerID", messenger_id),
                param[str | None]("referredBy", referred_by),
                param[str | None]("salutation", salutation),
                param[str | None]("jobTitle", job_title),
                param[int | None]("amaScore", ama_score),
                param[str | None]("emailAddress", email_address),
                param[str | None]("altEmailAddress", alt_email_address),
                param[str | None]("personalEmailAddress", personal_email_address),
                param[str | None]("website", website),
                param[RFC3339DateTime | None]("birthday", birthday),
                param[ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None](
                    "businessAddress", business_address
                ),
                param[str | None]("businessPhone", business_phone),
                param[str | None]("businessExtension", business_extension),
                param[int | None]("businessCountryCode", business_country_code),
                param[str | None]("businessMaskFormat", business_mask_format),
                param[str | None]("mobilePhone", mobile_phone),
                param[str | None]("mobileExtension", mobile_extension),
                param[int | None]("mobileCountryCode", mobile_country_code),
                param[str | None]("mobileMaskFormat", mobile_mask_format),
                param[str | None]("faxPhone", fax_phone),
                param[str | None]("faxExtension", fax_extension),
                param[int | None]("faxCountryCode", fax_country_code),
                param[str | None]("faxMaskFormat", fax_mask_format),
                param[ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None](
                    "homeAddress", home_address
                ),
                param[str | None]("homePhone", home_phone),
                param[str | None]("homeExtension", home_extension),
                param[int | None]("homeCountryCode", home_country_code),
                param[str | None]("homeMaskFormat", home_mask_format),
                param[str | None]("alternatePhone", alternate_phone),
                param[str | None]("alternateExtension", alternate_extension),
                param[int | None]("alternateCountryCode", alternate_country_code),
                param[str | None]("alternateMaskFormat", alternate_mask_format),
                param[str | None]("pagerPhone", pager_phone),
                param[str | None]("pagerExtension", pager_extension),
                param[int | None]("pagerCountryCode", pager_country_code),
                param[str | None]("pagerMaskFormat", pager_mask_format),
                param[bool | None]("aemOptOut", aem_opt_out),
                param[bool | None]("aemBounceBack", aem_bounce_back),
                param[str | None]("recordManagerID", record_manager_id),
                param[str | None]("quickbooksId", quickbooks_id),
                param[str | None]("nylasContactId", nylas_contact_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsContactsContactActWebApiContactsApi],
            error_mapper=contacts_patch_contact7296_ff7_d_error_mapper,
            request_options=request_options,
        )

    def contacts_post_contact_03914590(
        self,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        id_: str | None = None,
        id_status: str | None = None,
        is_user: bool | None = None,
        company: str | None = None,
        department: str | None = None,
        company_id: str | None = None,
        contact_type: str | None = None,
        name_prefix: str | None = None,
        first_name: str | None = None,
        middle_name: str | None = None,
        last_name: str | None = None,
        name_suffix: str | None = None,
        full_name: str | None = None,
        is_favorite: bool | None = None,
        is_imported: bool | None = None,
        import_date: RFC3339DateTime | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        last_results: str | None = None,
        last_email: RFC3339DateTime | None = None,
        last_attempt: RFC3339DateTime | None = None,
        last_reach: RFC3339DateTime | None = None,
        last_meeting: RFC3339DateTime | None = None,
        last_letter_sent: RFC3339DateTime | None = None,
        messenger_id: str | None = None,
        referred_by: str | None = None,
        salutation: str | None = None,
        job_title: str | None = None,
        ama_score: int | None = None,
        email_address: str | None = None,
        alt_email_address: str | None = None,
        personal_email_address: str | None = None,
        website: str | None = None,
        birthday: RFC3339DateTime | None = None,
        business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None,
        business_phone: str | None = None,
        business_extension: str | None = None,
        business_country_code: int | None = None,
        business_mask_format: str | None = None,
        mobile_phone: str | None = None,
        mobile_extension: str | None = None,
        mobile_country_code: int | None = None,
        mobile_mask_format: str | None = None,
        fax_phone: str | None = None,
        fax_extension: str | None = None,
        fax_country_code: int | None = None,
        fax_mask_format: str | None = None,
        home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None,
        home_phone: str | None = None,
        home_extension: str | None = None,
        home_country_code: int | None = None,
        home_mask_format: str | None = None,
        alternate_phone: str | None = None,
        alternate_extension: str | None = None,
        alternate_country_code: int | None = None,
        alternate_mask_format: str | None = None,
        pager_phone: str | None = None,
        pager_extension: str | None = None,
        pager_country_code: int | None = None,
        pager_mask_format: str | None = None,
        aem_opt_out: bool | None = None,
        aem_bounce_back: bool | None = None,
        record_manager_id: str | None = None,
        quickbooks_id: str | None = None,
        nylas_contact_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsPostContact03914590ErrorBody]:
        """Send a ``POST`` request.

        Args:
            phone_format: Value sent with the request.
            id_: The unique identifier (id) for this contact.
            id_status: The relative social or professional position of an individual within a group or organization.
            is_user: An indicator if this contact is also a user within the system.
            company: The organization that this contact is associated with.
            department: An area of special expertise or responsibility.
            company_id: The unique identifier (companyID) for a given companies.
            contact_type: The type of contact: Contact, Secondary, or User.
            name_prefix: A patronymic prefix.
            first_name: A personal given name.
            middle_name: A name between one's first name and surname.
            last_name: The family name or surname.
            name_suffix: Provides additional information about the person that identifies an individual position,
                educational degree, accreditation, orffice, or honors.
            full_name: The first name, any middle names, and surname of a contact. This may also include name prefixes
                and sufixes that are defined within Act!
            is_favorite: Assign this contact as a favorite.
            is_imported: Identifies last communication or action with a contact.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            is_private: Identifies last communication or action with a contact.
            acl: Access Levels
            last_results: Identifies last communication or action with a contact.
            last_email: Value sent with the request.
            last_attempt: Value sent with the request.
            last_reach: Value sent with the request.
            last_meeting: Value sent with the request.
            last_letter_sent: Value sent with the request.
            messenger_id: An online identifier alias.
            referred_by: Indicates how this contact came about.
            salutation: A gesture or utterance made as a greeting or acknowledgment.
            job_title: The title or position this contact holds.
            ama_score: The contact's
            email_address: A unique electronic address that an individual can be contacted.
            alt_email_address: A unique electronic address that an individual can be contacted.
            personal_email_address: A unique electronic address that an individual can be contacted.
            website: The contact's web site.
            birthday: The anniversary of the day on which a person was born.
            business_address: The contact's business address.
            business_phone: The contact's business phone number.
            business_extension: The contact's business phone number extension.
            business_country_code: The contact's business phone country code.
            business_mask_format: The contact's business phone mask format.
            mobile_phone: The contact's mobile phone number.
            mobile_extension: The contact's mobile phone extension.
            mobile_country_code: The contact's mobile phone country code.
            mobile_mask_format: The contact's mobile phone mask format.
            fax_phone: The contact's fax phone number.
            fax_extension: The contact's fax phone number extension.
            fax_country_code: The contact's fax phone country code.
            fax_mask_format: The contact's fax phone mask format.
            home_address: The contact's home address.
            home_phone: The contact's home phone number.
            home_extension: The contact's home phone extension.
            home_country_code: The contact's home phone country code.
            home_mask_format: The contact's home phone mask format.
            alternate_phone: The contact's alternate phone number.
            alternate_extension: The contact's alternate phone number extension.
            alternate_country_code: The contact's alternate phone country code.
            alternate_mask_format: The contact's alternate phone mask.
            pager_phone: The contact's pager phone number.
            pager_extension: The contact's pager phone number extension
            pager_country_code: The contact's pager phone country code.
            pager_mask_format: The contact's pager phone mask.
            aem_opt_out: Value sent with the request.
            aem_bounce_back: Value sent with the request.
            record_manager_id: The record manager.
            quickbooks_id: Quickbooks external Id to match record with quickbooks contact
            nylas_contact_id: Nylas contact Id to match record with a contact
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
            url_template=self._server.default("/api/contacts"),
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("idStatus", id_status),
                param[bool | None]("isUser", is_user),
                param[str | None]("company", company),
                param[str | None]("department", department),
                param[str | None]("companyID", company_id),
                param[str | None]("contactType", contact_type),
                param[str | None]("namePrefix", name_prefix),
                param[str | None]("firstName", first_name),
                param[str | None]("middleName", middle_name),
                param[str | None]("lastName", last_name),
                param[str | None]("nameSuffix", name_suffix),
                param[str | None]("fullName", full_name),
                param[bool | None]("isFavorite", is_favorite),
                param[bool | None]("isImported", is_imported),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[str | None]("lastResults", last_results),
                param[RFC3339DateTime | None]("lastEmail", last_email),
                param[RFC3339DateTime | None]("lastAttempt", last_attempt),
                param[RFC3339DateTime | None]("lastReach", last_reach),
                param[RFC3339DateTime | None]("lastMeeting", last_meeting),
                param[RFC3339DateTime | None]("lastLetterSent", last_letter_sent),
                param[str | None]("messengerID", messenger_id),
                param[str | None]("referredBy", referred_by),
                param[str | None]("salutation", salutation),
                param[str | None]("jobTitle", job_title),
                param[int | None]("amaScore", ama_score),
                param[str | None]("emailAddress", email_address),
                param[str | None]("altEmailAddress", alt_email_address),
                param[str | None]("personalEmailAddress", personal_email_address),
                param[str | None]("website", website),
                param[RFC3339DateTime | None]("birthday", birthday),
                param[ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None](
                    "businessAddress", business_address
                ),
                param[str | None]("businessPhone", business_phone),
                param[str | None]("businessExtension", business_extension),
                param[int | None]("businessCountryCode", business_country_code),
                param[str | None]("businessMaskFormat", business_mask_format),
                param[str | None]("mobilePhone", mobile_phone),
                param[str | None]("mobileExtension", mobile_extension),
                param[int | None]("mobileCountryCode", mobile_country_code),
                param[str | None]("mobileMaskFormat", mobile_mask_format),
                param[str | None]("faxPhone", fax_phone),
                param[str | None]("faxExtension", fax_extension),
                param[int | None]("faxCountryCode", fax_country_code),
                param[str | None]("faxMaskFormat", fax_mask_format),
                param[ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None](
                    "homeAddress", home_address
                ),
                param[str | None]("homePhone", home_phone),
                param[str | None]("homeExtension", home_extension),
                param[int | None]("homeCountryCode", home_country_code),
                param[str | None]("homeMaskFormat", home_mask_format),
                param[str | None]("alternatePhone", alternate_phone),
                param[str | None]("alternateExtension", alternate_extension),
                param[int | None]("alternateCountryCode", alternate_country_code),
                param[str | None]("alternateMaskFormat", alternate_mask_format),
                param[str | None]("pagerPhone", pager_phone),
                param[str | None]("pagerExtension", pager_extension),
                param[int | None]("pagerCountryCode", pager_country_code),
                param[str | None]("pagerMaskFormat", pager_mask_format),
                param[bool | None]("aemOptOut", aem_opt_out),
                param[bool | None]("aemBounceBack", aem_bounce_back),
                param[str | None]("recordManagerID", record_manager_id),
                param[str | None]("quickbooksId", quickbooks_id),
                param[str | None]("nylasContactId", nylas_contact_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsContactsContactActWebApiContactsApi],
            error_mapper=contacts_post_contact03914590_error_mapper,
            request_options=request_options,
        )

    def contacts_put_associated_contacts_to_company_621_af2_e3(
        self, company_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsPutAssociatedContactsToCompany621Af2E3ErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/companies/{companyId}/associated-contacts/{contactId}"),
            path_params=[param[str]("companyId", company_id), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_put_associated_contacts_to_company621_af2_e3_error_mapper,
            request_options=request_options,
        )

    def contacts_put_associated_contacts_to_company_aff2_f533(
        self,
        company_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        contacts: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsPutAssociatedContactsToCompanyAff2F533ErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            phone_format: Value sent with the request.
            contacts: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/companies/{companyId}/associated-contacts"),
            path_params=[param[str]("companyId", company_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("contacts", contacts)),
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_put_associated_contacts_to_company_aff2_f533_error_mapper,
            request_options=request_options,
        )

    def contacts_put_associated_contacts_to_group_4264268_c(
        self,
        group_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        contacts: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsPutAssociatedContactsToGroup4264268CErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            phone_format: Value sent with the request.
            contacts: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/groups/{groupId}/associated-contacts"),
            path_params=[param[str]("groupId", group_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("contacts", contacts)),
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_put_associated_contacts_to_group4264268_c_error_mapper,
            request_options=request_options,
        )

    def contacts_put_associated_contacts_to_group_f1_ca97_f7(
        self, group_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsPutAssociatedContactsToGroupF1Ca97F7ErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/groups/{groupId}/associated-contacts/{contactId}"),
            path_params=[param[str]("groupId", group_id), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_put_associated_contacts_to_group_f1_ca97_f7_error_mapper,
            request_options=request_options,
        )

    def contacts_put_associated_contacts_to_opportunity_098_f6405(
        self, opportunity_id: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsPutAssociatedContactsToOpportunity098F6405ErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-contacts/{contactId}"),
            path_params=[param[str]("opportunityId", opportunity_id), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_put_associated_contacts_to_opportunity098_f6405_error_mapper,
            request_options=request_options,
        )

    def contacts_put_associated_contacts_to_opportunity_c1_b26508(
        self,
        opportunity_id: str,
        *,
        contacts: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsPutAssociatedContactsToOpportunityC1B26508ErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            contacts: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-contacts"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("contacts", contacts)),
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_put_associated_contacts_to_opportunity_c1_b26508_error_mapper,
            request_options=request_options,
        )

    def contacts_put_contact_accessors_626023_e8(
        self,
        contact_id: str,
        *,
        type_: TypeOrStr | None = None,
        accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, ContactsPutContactAccessors626023E8ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            type_: Defines the entity's access level.
            accessors: The accessors that have been selected for limited access.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/access"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[TypeOrStr | None]("type", type_),
                param[list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None](
                    "accessors", accessors
                ),
            ),
            decoder=json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=contacts_put_contact_accessors626023_e8_error_mapper,
            request_options=request_options,
        )

    def contacts_put_contact_9_b5285_c5(
        self,
        contact_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        id_: str | None = None,
        id_status: str | None = None,
        is_user: bool | None = None,
        company: str | None = None,
        department: str | None = None,
        company_id: str | None = None,
        contact_type: str | None = None,
        name_prefix: str | None = None,
        first_name: str | None = None,
        middle_name: str | None = None,
        last_name: str | None = None,
        name_suffix: str | None = None,
        full_name: str | None = None,
        is_favorite: bool | None = None,
        is_imported: bool | None = None,
        import_date: RFC3339DateTime | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        last_results: str | None = None,
        last_email: RFC3339DateTime | None = None,
        last_attempt: RFC3339DateTime | None = None,
        last_reach: RFC3339DateTime | None = None,
        last_meeting: RFC3339DateTime | None = None,
        last_letter_sent: RFC3339DateTime | None = None,
        messenger_id: str | None = None,
        referred_by: str | None = None,
        salutation: str | None = None,
        job_title: str | None = None,
        ama_score: int | None = None,
        email_address: str | None = None,
        alt_email_address: str | None = None,
        personal_email_address: str | None = None,
        website: str | None = None,
        birthday: RFC3339DateTime | None = None,
        business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None,
        business_phone: str | None = None,
        business_extension: str | None = None,
        business_country_code: int | None = None,
        business_mask_format: str | None = None,
        mobile_phone: str | None = None,
        mobile_extension: str | None = None,
        mobile_country_code: int | None = None,
        mobile_mask_format: str | None = None,
        fax_phone: str | None = None,
        fax_extension: str | None = None,
        fax_country_code: int | None = None,
        fax_mask_format: str | None = None,
        home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None,
        home_phone: str | None = None,
        home_extension: str | None = None,
        home_country_code: int | None = None,
        home_mask_format: str | None = None,
        alternate_phone: str | None = None,
        alternate_extension: str | None = None,
        alternate_country_code: int | None = None,
        alternate_mask_format: str | None = None,
        pager_phone: str | None = None,
        pager_extension: str | None = None,
        pager_country_code: int | None = None,
        pager_mask_format: str | None = None,
        aem_opt_out: bool | None = None,
        aem_bounce_back: bool | None = None,
        record_manager_id: str | None = None,
        quickbooks_id: str | None = None,
        nylas_contact_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsPutContact9B5285C5ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
            id_: The unique identifier (id) for this contact.
            id_status: The relative social or professional position of an individual within a group or organization.
            is_user: An indicator if this contact is also a user within the system.
            company: The organization that this contact is associated with.
            department: An area of special expertise or responsibility.
            company_id: The unique identifier (companyID) for a given companies.
            contact_type: The type of contact: Contact, Secondary, or User.
            name_prefix: A patronymic prefix.
            first_name: A personal given name.
            middle_name: A name between one's first name and surname.
            last_name: The family name or surname.
            name_suffix: Provides additional information about the person that identifies an individual position,
                educational degree, accreditation, orffice, or honors.
            full_name: The first name, any middle names, and surname of a contact. This may also include name prefixes
                and sufixes that are defined within Act!
            is_favorite: Assign this contact as a favorite.
            is_imported: Identifies last communication or action with a contact.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            is_private: Identifies last communication or action with a contact.
            acl: Access Levels
            last_results: Identifies last communication or action with a contact.
            last_email: Value sent with the request.
            last_attempt: Value sent with the request.
            last_reach: Value sent with the request.
            last_meeting: Value sent with the request.
            last_letter_sent: Value sent with the request.
            messenger_id: An online identifier alias.
            referred_by: Indicates how this contact came about.
            salutation: A gesture or utterance made as a greeting or acknowledgment.
            job_title: The title or position this contact holds.
            ama_score: The contact's
            email_address: A unique electronic address that an individual can be contacted.
            alt_email_address: A unique electronic address that an individual can be contacted.
            personal_email_address: A unique electronic address that an individual can be contacted.
            website: The contact's web site.
            birthday: The anniversary of the day on which a person was born.
            business_address: The contact's business address.
            business_phone: The contact's business phone number.
            business_extension: The contact's business phone number extension.
            business_country_code: The contact's business phone country code.
            business_mask_format: The contact's business phone mask format.
            mobile_phone: The contact's mobile phone number.
            mobile_extension: The contact's mobile phone extension.
            mobile_country_code: The contact's mobile phone country code.
            mobile_mask_format: The contact's mobile phone mask format.
            fax_phone: The contact's fax phone number.
            fax_extension: The contact's fax phone number extension.
            fax_country_code: The contact's fax phone country code.
            fax_mask_format: The contact's fax phone mask format.
            home_address: The contact's home address.
            home_phone: The contact's home phone number.
            home_extension: The contact's home phone extension.
            home_country_code: The contact's home phone country code.
            home_mask_format: The contact's home phone mask format.
            alternate_phone: The contact's alternate phone number.
            alternate_extension: The contact's alternate phone number extension.
            alternate_country_code: The contact's alternate phone country code.
            alternate_mask_format: The contact's alternate phone mask.
            pager_phone: The contact's pager phone number.
            pager_extension: The contact's pager phone number extension
            pager_country_code: The contact's pager phone country code.
            pager_mask_format: The contact's pager phone mask.
            aem_opt_out: Value sent with the request.
            aem_bounce_back: Value sent with the request.
            record_manager_id: The record manager.
            quickbooks_id: Quickbooks external Id to match record with quickbooks contact
            nylas_contact_id: Nylas contact Id to match record with a contact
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
            url_template=self._server.default("/api/contacts/{contactId}"),
            path_params=[param[str]("contactId", contact_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("idStatus", id_status),
                param[bool | None]("isUser", is_user),
                param[str | None]("company", company),
                param[str | None]("department", department),
                param[str | None]("companyID", company_id),
                param[str | None]("contactType", contact_type),
                param[str | None]("namePrefix", name_prefix),
                param[str | None]("firstName", first_name),
                param[str | None]("middleName", middle_name),
                param[str | None]("lastName", last_name),
                param[str | None]("nameSuffix", name_suffix),
                param[str | None]("fullName", full_name),
                param[bool | None]("isFavorite", is_favorite),
                param[bool | None]("isImported", is_imported),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[str | None]("lastResults", last_results),
                param[RFC3339DateTime | None]("lastEmail", last_email),
                param[RFC3339DateTime | None]("lastAttempt", last_attempt),
                param[RFC3339DateTime | None]("lastReach", last_reach),
                param[RFC3339DateTime | None]("lastMeeting", last_meeting),
                param[RFC3339DateTime | None]("lastLetterSent", last_letter_sent),
                param[str | None]("messengerID", messenger_id),
                param[str | None]("referredBy", referred_by),
                param[str | None]("salutation", salutation),
                param[str | None]("jobTitle", job_title),
                param[int | None]("amaScore", ama_score),
                param[str | None]("emailAddress", email_address),
                param[str | None]("altEmailAddress", alt_email_address),
                param[str | None]("personalEmailAddress", personal_email_address),
                param[str | None]("website", website),
                param[RFC3339DateTime | None]("birthday", birthday),
                param[ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None](
                    "businessAddress", business_address
                ),
                param[str | None]("businessPhone", business_phone),
                param[str | None]("businessExtension", business_extension),
                param[int | None]("businessCountryCode", business_country_code),
                param[str | None]("businessMaskFormat", business_mask_format),
                param[str | None]("mobilePhone", mobile_phone),
                param[str | None]("mobileExtension", mobile_extension),
                param[int | None]("mobileCountryCode", mobile_country_code),
                param[str | None]("mobileMaskFormat", mobile_mask_format),
                param[str | None]("faxPhone", fax_phone),
                param[str | None]("faxExtension", fax_extension),
                param[int | None]("faxCountryCode", fax_country_code),
                param[str | None]("faxMaskFormat", fax_mask_format),
                param[ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None](
                    "homeAddress", home_address
                ),
                param[str | None]("homePhone", home_phone),
                param[str | None]("homeExtension", home_extension),
                param[int | None]("homeCountryCode", home_country_code),
                param[str | None]("homeMaskFormat", home_mask_format),
                param[str | None]("alternatePhone", alternate_phone),
                param[str | None]("alternateExtension", alternate_extension),
                param[int | None]("alternateCountryCode", alternate_country_code),
                param[str | None]("alternateMaskFormat", alternate_mask_format),
                param[str | None]("pagerPhone", pager_phone),
                param[str | None]("pagerExtension", pager_extension),
                param[int | None]("pagerCountryCode", pager_country_code),
                param[str | None]("pagerMaskFormat", pager_mask_format),
                param[bool | None]("aemOptOut", aem_opt_out),
                param[bool | None]("aemBounceBack", aem_bounce_back),
                param[str | None]("recordManagerID", record_manager_id),
                param[str | None]("quickbooksId", quickbooks_id),
                param[str | None]("nylasContactId", nylas_contact_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsContactsContactActWebApiContactsApi],
            error_mapper=contacts_put_contact9_b5285_c5_error_mapper,
            request_options=request_options,
        )

    def contacts_put_duplicate_contacts_5_bfa5_e9_a(
        self,
        *,
        primary_fields: bool | None = None,
        contacts: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsPutDuplicateContacts5Bfa5E9AErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            primary_fields: Duplicate contact will only primary fields: {Primary Fields: True | All Fields: false
            contacts: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/duplicate"),
            query_params=[param[bool | None]("primaryFields", primary_fields)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("contacts", contacts)),
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_put_duplicate_contacts5_bfa5_e9_a_error_mapper,
            request_options=request_options,
        )

    def contacts_put_duplicate_contacts_a9_b3_d92_a(
        self,
        contact_id: str,
        *,
        primary_fields: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsPutDuplicateContactsA9B3D92AErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            primary_fields: Duplicate contact will only primary fields: {Primary Fields: True | All Fields: false
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/duplicate"),
            path_params=[param[str]("contactId", contact_id)],
            query_params=[param[bool | None]("primaryFields", primary_fields)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_put_duplicate_contacts_a9_b3_d92_a_error_mapper,
            request_options=request_options,
        )

    def contacts_put_hot_lead_subscription_2249_f5_f4(
        self, contact_id: str, *, active: bool | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsPutHotLeadSubscription2249F5F4ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            active: If the contact will be subscribed to hot leads.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/hotlead-subscription"),
            path_params=[param[str]("contactId", contact_id)],
            query_params=[param[bool | None]("active", active)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[ActWebApiModelsContactsContactActWebApiContactsApi],
            error_mapper=contacts_put_hot_lead_subscription2249_f5_f4_error_mapper,
            request_options=request_options,
        )

    def contacts_put_web_info_802_ba403(
        self,
        id_template: str,
        link_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        href: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, ContactsPutWebInfo802Ba403ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given WebInfo Group.
            link_id: The unique identifier (id) for a WebInfo Group HyperLink.
            id_: Value sent with the request.
            name: Name of the anchor link tag
            href: Specifies the URL of the page the link will redirect to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/webinfo/{id}/HyperLink/{linkId}"),
            path_params=[param[str]("id", id_template), param[str]("linkId", link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_), param[str | None]("name", name), param[str | None]("href", href)
            ),
            decoder=json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=contacts_put_web_info802_ba403_error_mapper,
            request_options=request_options,
        )


class AsyncContactsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def contacts_delete_associated_contacts_from_company_01636144(
        self,
        company_id: str,
        *,
        contacts: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ContactsDeleteAssociatedContactsFromCompany01636144ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            contacts: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/companies/{companyId}/associated-contacts"),
            path_params=[param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("contacts", contacts)),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=contacts_delete_associated_contacts_from_company01636144_error_mapper,
            request_options=request_options,
        )

    async def contacts_delete_associated_contacts_from_company_bf82_bc0_f(
        self, company_id: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ContactsDeleteAssociatedContactsFromCompanyBf82Bc0FErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/companies/{companyId}/associated-contacts/{contactId}"),
            path_params=[param[str]("companyId", company_id), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=contacts_delete_associated_contacts_from_company_bf82_bc0_f_error_mapper,
            request_options=request_options,
        )

    async def contacts_delete_associated_contacts_from_group_62_f8_f0_fa(
        self, group_id: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ContactsDeleteAssociatedContactsFromGroup62F8F0FaErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/groups/{groupId}/associated-contacts/{contactId}"),
            path_params=[param[str]("groupId", group_id), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=contacts_delete_associated_contacts_from_group62_f8_f0_fa_error_mapper,
            request_options=request_options,
        )

    async def contacts_delete_associated_contacts_from_group_acb6_d180(
        self,
        group_id: str,
        *,
        contacts: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], ContactsDeleteAssociatedContactsFromGroupAcb6D180ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            contacts: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/groups/{groupId}/associated-contacts"),
            path_params=[param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("contacts", contacts)),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=contacts_delete_associated_contacts_from_group_acb6_d180_error_mapper,
            request_options=request_options,
        )

    async def contacts_delete_associated_contacts_from_opportunity_1_d52_afd2(
        self,
        opportunity_id: str,
        *,
        contacts: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsDeleteAssociatedContactsFromOpportunity1D52Afd2ErrorBody,
    ]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            contacts: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-contacts"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("contacts", contacts)),
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_delete_associated_contacts_from_opportunity1_d52_afd2_error_mapper,
            request_options=request_options,
        )

    async def contacts_delete_associated_contacts_from_opportunity_474_a1_a27(
        self, opportunity_id: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsDeleteAssociatedContactsFromOpportunity474A1A27ErrorBody,
    ]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-contacts/{contactId}"),
            path_params=[param[str]("opportunityId", opportunity_id), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_delete_associated_contacts_from_opportunity474_a1_a27_error_mapper,
            request_options=request_options,
        )

    async def contacts_delete_contact_59870332(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], ContactsDeleteContact59870332ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=contacts_delete_contact59870332_error_mapper,
            request_options=request_options,
        )

    async def contacts_get_associated_contacts_from_company_34_a1_c438(
        self,
        company_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsGetAssociatedContactsFromCompany34A1C438ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/{companyId}/associated-contacts"),
            path_params=[param[str]("companyId", company_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_get_associated_contacts_from_company34_a1_c438_error_mapper,
            request_options=request_options,
        )

    async def contacts_get_associated_contacts_from_custom_entity_6197_f6_e7(
        self,
        entity_name: str,
        id_: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsGetAssociatedContactsFromCustomEntity6197F6E7ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            entity_name: The name of the custom entity.
            id_: The unique identifier (id) for a given entity row
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/{entityName}/{id}/associated-contacts"),
            path_params=[param[str]("entityName", entity_name), param[str]("id", id_)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_get_associated_contacts_from_custom_entity6197_f6_e7_error_mapper,
            request_options=request_options,
        )

    async def contacts_get_associated_contacts_from_group_8_fb71684(
        self,
        group_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsGetAssociatedContactsFromGroup8Fb71684ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups/{groupId}/associated-contacts"),
            path_params=[param[str]("groupId", group_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_get_associated_contacts_from_group8_fb71684_error_mapper,
            request_options=request_options,
        )

    async def contacts_get_associated_contacts_from_opportunity_25342_ca2(
        self,
        opportunity_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsGetAssociatedContactsFromOpportunity25342Ca2ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-contacts"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_get_associated_contacts_from_opportunity25342_ca2_error_mapper,
            request_options=request_options,
        )

    async def contacts_get_contact_access_level_1_fd81_cbe(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, ContactsGetContactAccessLevel1Fd81CbeErrorBody]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier for the contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{contactId}/access"),
            path_params=[param[str]("contactId", contact_id)],
            decoder=async_json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=contacts_get_contact_access_level1_fd81_cbe_error_mapper,
            request_options=request_options,
        )

    async def contacts_get_contact_web_info_52862_aa8(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsUsersWebInfo], ContactsGetContactWebInfo52862Aa8ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/webinfo"),
            decoder=async_json_decoder[list[ActWebApiModelsUsersWebInfo]],
            error_mapper=contacts_get_contact_web_info52862_aa8_error_mapper,
            request_options=request_options,
        )

    async def contacts_get_contact_e09_eb702(
        self,
        contact_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsGetContactE09Eb702ErrorBody]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{contactId}"),
            path_params=[param[str]("contactId", contact_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=async_json_decoder[ActWebApiModelsContactsContactActWebApiContactsApi],
            error_mapper=contacts_get_contact_e09_eb702_error_mapper,
            request_options=request_options,
        )

    async def contacts_get_contacts_by_group_array_1477_f23_b(
        self,
        *,
        ids: list[str] | None = None,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsGetContactsByGroupArray1477F23BErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            ids: An comma-delimited string array of unique identifier (id) for a given group.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/group-contacts"),
            query_params=[
                param[list[str] | None]("ids", ids),
                param[PhoneFormatOrStr | None]("phoneFormat", phone_format),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_get_contacts_by_group_array1477_f23_b_error_mapper,
            request_options=request_options,
        )

    async def contacts_get_contacts_by_ids_55_f074_bd(
        self,
        ids: list[str],
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsGetContactsByIds55F074BdErrorBody]:
        """Send a ``GET`` request.

        Args:
            ids: A list of unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/by-ids"),
            query_params=[param[list[str]]("ids", ids), param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_get_contacts_by_ids55_f074_bd_error_mapper,
            request_options=request_options,
        )

    async def contacts_get_contacts_nearby_79_c9_a6_e2(
        self,
        latitude: float,
        longitude: float,
        radius: int,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsGetContactsNearby79C9A6E2ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            latitude: The angular distance of a place north or south of the earth's equator, or of a celestial object
                north or south of the celestial equator, usually expressed in degrees and minutes.
            longitude: The angular distance of a place east or west of the meridian at Greenwich, England, or west of
                the standard meridian of a celestial object, usually expressed in degrees and minutes.
            radius: The circumference distance in kilometers from the given latitude and longitude.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/nearby"),
            query_params=[
                param[float]("latitude", latitude),
                param[float]("longitude", longitude),
                param[int]("radius", radius),
                param[PhoneFormatOrStr | None]("phoneFormat", phone_format),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_get_contacts_nearby79_c9_a6_e2_error_mapper,
            request_options=request_options,
        )

    async def contacts_get_contacts_70_c5959_a(
        self, *, phone_format: PhoneFormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsGetContacts70C5959AErrorBody]:
        """Send a ``GET`` request.

        Args:
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts"),
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_get_contacts70_c5959_a_error_mapper,
            request_options=request_options,
        )

    async def contacts_get_my_record_a9_bca3_eb(
        self, *, phone_format: PhoneFormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsGetMyRecordA9Bca3EbErrorBody]:
        """Send a ``GET`` request.

        Args:
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/myrecord"),
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=async_json_decoder[ActWebApiModelsContactsContactActWebApiContactsApi],
            error_mapper=contacts_get_my_record_a9_bca3_eb_error_mapper,
            request_options=request_options,
        )

    async def contacts_patch_contact_7296_ff7_d(
        self,
        contact_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        id_: str | None = None,
        id_status: str | None = None,
        is_user: bool | None = None,
        company: str | None = None,
        department: str | None = None,
        company_id: str | None = None,
        contact_type: str | None = None,
        name_prefix: str | None = None,
        first_name: str | None = None,
        middle_name: str | None = None,
        last_name: str | None = None,
        name_suffix: str | None = None,
        full_name: str | None = None,
        is_favorite: bool | None = None,
        is_imported: bool | None = None,
        import_date: RFC3339DateTime | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        last_results: str | None = None,
        last_email: RFC3339DateTime | None = None,
        last_attempt: RFC3339DateTime | None = None,
        last_reach: RFC3339DateTime | None = None,
        last_meeting: RFC3339DateTime | None = None,
        last_letter_sent: RFC3339DateTime | None = None,
        messenger_id: str | None = None,
        referred_by: str | None = None,
        salutation: str | None = None,
        job_title: str | None = None,
        ama_score: int | None = None,
        email_address: str | None = None,
        alt_email_address: str | None = None,
        personal_email_address: str | None = None,
        website: str | None = None,
        birthday: RFC3339DateTime | None = None,
        business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None,
        business_phone: str | None = None,
        business_extension: str | None = None,
        business_country_code: int | None = None,
        business_mask_format: str | None = None,
        mobile_phone: str | None = None,
        mobile_extension: str | None = None,
        mobile_country_code: int | None = None,
        mobile_mask_format: str | None = None,
        fax_phone: str | None = None,
        fax_extension: str | None = None,
        fax_country_code: int | None = None,
        fax_mask_format: str | None = None,
        home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None,
        home_phone: str | None = None,
        home_extension: str | None = None,
        home_country_code: int | None = None,
        home_mask_format: str | None = None,
        alternate_phone: str | None = None,
        alternate_extension: str | None = None,
        alternate_country_code: int | None = None,
        alternate_mask_format: str | None = None,
        pager_phone: str | None = None,
        pager_extension: str | None = None,
        pager_country_code: int | None = None,
        pager_mask_format: str | None = None,
        aem_opt_out: bool | None = None,
        aem_bounce_back: bool | None = None,
        record_manager_id: str | None = None,
        quickbooks_id: str | None = None,
        nylas_contact_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsPatchContact7296Ff7DErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
            id_: The unique identifier (id) for this contact.
            id_status: The relative social or professional position of an individual within a group or organization.
            is_user: An indicator if this contact is also a user within the system.
            company: The organization that this contact is associated with.
            department: An area of special expertise or responsibility.
            company_id: The unique identifier (companyID) for a given companies.
            contact_type: The type of contact: Contact, Secondary, or User.
            name_prefix: A patronymic prefix.
            first_name: A personal given name.
            middle_name: A name between one's first name and surname.
            last_name: The family name or surname.
            name_suffix: Provides additional information about the person that identifies an individual position,
                educational degree, accreditation, orffice, or honors.
            full_name: The first name, any middle names, and surname of a contact. This may also include name prefixes
                and sufixes that are defined within Act!
            is_favorite: Assign this contact as a favorite.
            is_imported: Identifies last communication or action with a contact.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            is_private: Identifies last communication or action with a contact.
            acl: Access Levels
            last_results: Identifies last communication or action with a contact.
            last_email: Value sent with the request.
            last_attempt: Value sent with the request.
            last_reach: Value sent with the request.
            last_meeting: Value sent with the request.
            last_letter_sent: Value sent with the request.
            messenger_id: An online identifier alias.
            referred_by: Indicates how this contact came about.
            salutation: A gesture or utterance made as a greeting or acknowledgment.
            job_title: The title or position this contact holds.
            ama_score: The contact's
            email_address: A unique electronic address that an individual can be contacted.
            alt_email_address: A unique electronic address that an individual can be contacted.
            personal_email_address: A unique electronic address that an individual can be contacted.
            website: The contact's web site.
            birthday: The anniversary of the day on which a person was born.
            business_address: The contact's business address.
            business_phone: The contact's business phone number.
            business_extension: The contact's business phone number extension.
            business_country_code: The contact's business phone country code.
            business_mask_format: The contact's business phone mask format.
            mobile_phone: The contact's mobile phone number.
            mobile_extension: The contact's mobile phone extension.
            mobile_country_code: The contact's mobile phone country code.
            mobile_mask_format: The contact's mobile phone mask format.
            fax_phone: The contact's fax phone number.
            fax_extension: The contact's fax phone number extension.
            fax_country_code: The contact's fax phone country code.
            fax_mask_format: The contact's fax phone mask format.
            home_address: The contact's home address.
            home_phone: The contact's home phone number.
            home_extension: The contact's home phone extension.
            home_country_code: The contact's home phone country code.
            home_mask_format: The contact's home phone mask format.
            alternate_phone: The contact's alternate phone number.
            alternate_extension: The contact's alternate phone number extension.
            alternate_country_code: The contact's alternate phone country code.
            alternate_mask_format: The contact's alternate phone mask.
            pager_phone: The contact's pager phone number.
            pager_extension: The contact's pager phone number extension
            pager_country_code: The contact's pager phone country code.
            pager_mask_format: The contact's pager phone mask.
            aem_opt_out: Value sent with the request.
            aem_bounce_back: Value sent with the request.
            record_manager_id: The record manager.
            quickbooks_id: Quickbooks external Id to match record with quickbooks contact
            nylas_contact_id: Nylas contact Id to match record with a contact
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
            url_template=self._server.default("/api/contacts/{contactId}"),
            path_params=[param[str]("contactId", contact_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("idStatus", id_status),
                param[bool | None]("isUser", is_user),
                param[str | None]("company", company),
                param[str | None]("department", department),
                param[str | None]("companyID", company_id),
                param[str | None]("contactType", contact_type),
                param[str | None]("namePrefix", name_prefix),
                param[str | None]("firstName", first_name),
                param[str | None]("middleName", middle_name),
                param[str | None]("lastName", last_name),
                param[str | None]("nameSuffix", name_suffix),
                param[str | None]("fullName", full_name),
                param[bool | None]("isFavorite", is_favorite),
                param[bool | None]("isImported", is_imported),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[str | None]("lastResults", last_results),
                param[RFC3339DateTime | None]("lastEmail", last_email),
                param[RFC3339DateTime | None]("lastAttempt", last_attempt),
                param[RFC3339DateTime | None]("lastReach", last_reach),
                param[RFC3339DateTime | None]("lastMeeting", last_meeting),
                param[RFC3339DateTime | None]("lastLetterSent", last_letter_sent),
                param[str | None]("messengerID", messenger_id),
                param[str | None]("referredBy", referred_by),
                param[str | None]("salutation", salutation),
                param[str | None]("jobTitle", job_title),
                param[int | None]("amaScore", ama_score),
                param[str | None]("emailAddress", email_address),
                param[str | None]("altEmailAddress", alt_email_address),
                param[str | None]("personalEmailAddress", personal_email_address),
                param[str | None]("website", website),
                param[RFC3339DateTime | None]("birthday", birthday),
                param[ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None](
                    "businessAddress", business_address
                ),
                param[str | None]("businessPhone", business_phone),
                param[str | None]("businessExtension", business_extension),
                param[int | None]("businessCountryCode", business_country_code),
                param[str | None]("businessMaskFormat", business_mask_format),
                param[str | None]("mobilePhone", mobile_phone),
                param[str | None]("mobileExtension", mobile_extension),
                param[int | None]("mobileCountryCode", mobile_country_code),
                param[str | None]("mobileMaskFormat", mobile_mask_format),
                param[str | None]("faxPhone", fax_phone),
                param[str | None]("faxExtension", fax_extension),
                param[int | None]("faxCountryCode", fax_country_code),
                param[str | None]("faxMaskFormat", fax_mask_format),
                param[ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None](
                    "homeAddress", home_address
                ),
                param[str | None]("homePhone", home_phone),
                param[str | None]("homeExtension", home_extension),
                param[int | None]("homeCountryCode", home_country_code),
                param[str | None]("homeMaskFormat", home_mask_format),
                param[str | None]("alternatePhone", alternate_phone),
                param[str | None]("alternateExtension", alternate_extension),
                param[int | None]("alternateCountryCode", alternate_country_code),
                param[str | None]("alternateMaskFormat", alternate_mask_format),
                param[str | None]("pagerPhone", pager_phone),
                param[str | None]("pagerExtension", pager_extension),
                param[int | None]("pagerCountryCode", pager_country_code),
                param[str | None]("pagerMaskFormat", pager_mask_format),
                param[bool | None]("aemOptOut", aem_opt_out),
                param[bool | None]("aemBounceBack", aem_bounce_back),
                param[str | None]("recordManagerID", record_manager_id),
                param[str | None]("quickbooksId", quickbooks_id),
                param[str | None]("nylasContactId", nylas_contact_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsContactsContactActWebApiContactsApi],
            error_mapper=contacts_patch_contact7296_ff7_d_error_mapper,
            request_options=request_options,
        )

    async def contacts_post_contact_03914590(
        self,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        id_: str | None = None,
        id_status: str | None = None,
        is_user: bool | None = None,
        company: str | None = None,
        department: str | None = None,
        company_id: str | None = None,
        contact_type: str | None = None,
        name_prefix: str | None = None,
        first_name: str | None = None,
        middle_name: str | None = None,
        last_name: str | None = None,
        name_suffix: str | None = None,
        full_name: str | None = None,
        is_favorite: bool | None = None,
        is_imported: bool | None = None,
        import_date: RFC3339DateTime | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        last_results: str | None = None,
        last_email: RFC3339DateTime | None = None,
        last_attempt: RFC3339DateTime | None = None,
        last_reach: RFC3339DateTime | None = None,
        last_meeting: RFC3339DateTime | None = None,
        last_letter_sent: RFC3339DateTime | None = None,
        messenger_id: str | None = None,
        referred_by: str | None = None,
        salutation: str | None = None,
        job_title: str | None = None,
        ama_score: int | None = None,
        email_address: str | None = None,
        alt_email_address: str | None = None,
        personal_email_address: str | None = None,
        website: str | None = None,
        birthday: RFC3339DateTime | None = None,
        business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None,
        business_phone: str | None = None,
        business_extension: str | None = None,
        business_country_code: int | None = None,
        business_mask_format: str | None = None,
        mobile_phone: str | None = None,
        mobile_extension: str | None = None,
        mobile_country_code: int | None = None,
        mobile_mask_format: str | None = None,
        fax_phone: str | None = None,
        fax_extension: str | None = None,
        fax_country_code: int | None = None,
        fax_mask_format: str | None = None,
        home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None,
        home_phone: str | None = None,
        home_extension: str | None = None,
        home_country_code: int | None = None,
        home_mask_format: str | None = None,
        alternate_phone: str | None = None,
        alternate_extension: str | None = None,
        alternate_country_code: int | None = None,
        alternate_mask_format: str | None = None,
        pager_phone: str | None = None,
        pager_extension: str | None = None,
        pager_country_code: int | None = None,
        pager_mask_format: str | None = None,
        aem_opt_out: bool | None = None,
        aem_bounce_back: bool | None = None,
        record_manager_id: str | None = None,
        quickbooks_id: str | None = None,
        nylas_contact_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsPostContact03914590ErrorBody]:
        """Send a ``POST`` request.

        Args:
            phone_format: Value sent with the request.
            id_: The unique identifier (id) for this contact.
            id_status: The relative social or professional position of an individual within a group or organization.
            is_user: An indicator if this contact is also a user within the system.
            company: The organization that this contact is associated with.
            department: An area of special expertise or responsibility.
            company_id: The unique identifier (companyID) for a given companies.
            contact_type: The type of contact: Contact, Secondary, or User.
            name_prefix: A patronymic prefix.
            first_name: A personal given name.
            middle_name: A name between one's first name and surname.
            last_name: The family name or surname.
            name_suffix: Provides additional information about the person that identifies an individual position,
                educational degree, accreditation, orffice, or honors.
            full_name: The first name, any middle names, and surname of a contact. This may also include name prefixes
                and sufixes that are defined within Act!
            is_favorite: Assign this contact as a favorite.
            is_imported: Identifies last communication or action with a contact.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            is_private: Identifies last communication or action with a contact.
            acl: Access Levels
            last_results: Identifies last communication or action with a contact.
            last_email: Value sent with the request.
            last_attempt: Value sent with the request.
            last_reach: Value sent with the request.
            last_meeting: Value sent with the request.
            last_letter_sent: Value sent with the request.
            messenger_id: An online identifier alias.
            referred_by: Indicates how this contact came about.
            salutation: A gesture or utterance made as a greeting or acknowledgment.
            job_title: The title or position this contact holds.
            ama_score: The contact's
            email_address: A unique electronic address that an individual can be contacted.
            alt_email_address: A unique electronic address that an individual can be contacted.
            personal_email_address: A unique electronic address that an individual can be contacted.
            website: The contact's web site.
            birthday: The anniversary of the day on which a person was born.
            business_address: The contact's business address.
            business_phone: The contact's business phone number.
            business_extension: The contact's business phone number extension.
            business_country_code: The contact's business phone country code.
            business_mask_format: The contact's business phone mask format.
            mobile_phone: The contact's mobile phone number.
            mobile_extension: The contact's mobile phone extension.
            mobile_country_code: The contact's mobile phone country code.
            mobile_mask_format: The contact's mobile phone mask format.
            fax_phone: The contact's fax phone number.
            fax_extension: The contact's fax phone number extension.
            fax_country_code: The contact's fax phone country code.
            fax_mask_format: The contact's fax phone mask format.
            home_address: The contact's home address.
            home_phone: The contact's home phone number.
            home_extension: The contact's home phone extension.
            home_country_code: The contact's home phone country code.
            home_mask_format: The contact's home phone mask format.
            alternate_phone: The contact's alternate phone number.
            alternate_extension: The contact's alternate phone number extension.
            alternate_country_code: The contact's alternate phone country code.
            alternate_mask_format: The contact's alternate phone mask.
            pager_phone: The contact's pager phone number.
            pager_extension: The contact's pager phone number extension
            pager_country_code: The contact's pager phone country code.
            pager_mask_format: The contact's pager phone mask.
            aem_opt_out: Value sent with the request.
            aem_bounce_back: Value sent with the request.
            record_manager_id: The record manager.
            quickbooks_id: Quickbooks external Id to match record with quickbooks contact
            nylas_contact_id: Nylas contact Id to match record with a contact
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
            url_template=self._server.default("/api/contacts"),
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("idStatus", id_status),
                param[bool | None]("isUser", is_user),
                param[str | None]("company", company),
                param[str | None]("department", department),
                param[str | None]("companyID", company_id),
                param[str | None]("contactType", contact_type),
                param[str | None]("namePrefix", name_prefix),
                param[str | None]("firstName", first_name),
                param[str | None]("middleName", middle_name),
                param[str | None]("lastName", last_name),
                param[str | None]("nameSuffix", name_suffix),
                param[str | None]("fullName", full_name),
                param[bool | None]("isFavorite", is_favorite),
                param[bool | None]("isImported", is_imported),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[str | None]("lastResults", last_results),
                param[RFC3339DateTime | None]("lastEmail", last_email),
                param[RFC3339DateTime | None]("lastAttempt", last_attempt),
                param[RFC3339DateTime | None]("lastReach", last_reach),
                param[RFC3339DateTime | None]("lastMeeting", last_meeting),
                param[RFC3339DateTime | None]("lastLetterSent", last_letter_sent),
                param[str | None]("messengerID", messenger_id),
                param[str | None]("referredBy", referred_by),
                param[str | None]("salutation", salutation),
                param[str | None]("jobTitle", job_title),
                param[int | None]("amaScore", ama_score),
                param[str | None]("emailAddress", email_address),
                param[str | None]("altEmailAddress", alt_email_address),
                param[str | None]("personalEmailAddress", personal_email_address),
                param[str | None]("website", website),
                param[RFC3339DateTime | None]("birthday", birthday),
                param[ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None](
                    "businessAddress", business_address
                ),
                param[str | None]("businessPhone", business_phone),
                param[str | None]("businessExtension", business_extension),
                param[int | None]("businessCountryCode", business_country_code),
                param[str | None]("businessMaskFormat", business_mask_format),
                param[str | None]("mobilePhone", mobile_phone),
                param[str | None]("mobileExtension", mobile_extension),
                param[int | None]("mobileCountryCode", mobile_country_code),
                param[str | None]("mobileMaskFormat", mobile_mask_format),
                param[str | None]("faxPhone", fax_phone),
                param[str | None]("faxExtension", fax_extension),
                param[int | None]("faxCountryCode", fax_country_code),
                param[str | None]("faxMaskFormat", fax_mask_format),
                param[ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None](
                    "homeAddress", home_address
                ),
                param[str | None]("homePhone", home_phone),
                param[str | None]("homeExtension", home_extension),
                param[int | None]("homeCountryCode", home_country_code),
                param[str | None]("homeMaskFormat", home_mask_format),
                param[str | None]("alternatePhone", alternate_phone),
                param[str | None]("alternateExtension", alternate_extension),
                param[int | None]("alternateCountryCode", alternate_country_code),
                param[str | None]("alternateMaskFormat", alternate_mask_format),
                param[str | None]("pagerPhone", pager_phone),
                param[str | None]("pagerExtension", pager_extension),
                param[int | None]("pagerCountryCode", pager_country_code),
                param[str | None]("pagerMaskFormat", pager_mask_format),
                param[bool | None]("aemOptOut", aem_opt_out),
                param[bool | None]("aemBounceBack", aem_bounce_back),
                param[str | None]("recordManagerID", record_manager_id),
                param[str | None]("quickbooksId", quickbooks_id),
                param[str | None]("nylasContactId", nylas_contact_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsContactsContactActWebApiContactsApi],
            error_mapper=contacts_post_contact03914590_error_mapper,
            request_options=request_options,
        )

    async def contacts_put_associated_contacts_to_company_621_af2_e3(
        self, company_id: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsPutAssociatedContactsToCompany621Af2E3ErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/companies/{companyId}/associated-contacts/{contactId}"),
            path_params=[param[str]("companyId", company_id), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_put_associated_contacts_to_company621_af2_e3_error_mapper,
            request_options=request_options,
        )

    async def contacts_put_associated_contacts_to_company_aff2_f533(
        self,
        company_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        contacts: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsPutAssociatedContactsToCompanyAff2F533ErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            phone_format: Value sent with the request.
            contacts: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/companies/{companyId}/associated-contacts"),
            path_params=[param[str]("companyId", company_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("contacts", contacts)),
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_put_associated_contacts_to_company_aff2_f533_error_mapper,
            request_options=request_options,
        )

    async def contacts_put_associated_contacts_to_group_4264268_c(
        self,
        group_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        contacts: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsPutAssociatedContactsToGroup4264268CErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            phone_format: Value sent with the request.
            contacts: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/groups/{groupId}/associated-contacts"),
            path_params=[param[str]("groupId", group_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("contacts", contacts)),
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_put_associated_contacts_to_group4264268_c_error_mapper,
            request_options=request_options,
        )

    async def contacts_put_associated_contacts_to_group_f1_ca97_f7(
        self, group_id: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsPutAssociatedContactsToGroupF1Ca97F7ErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/groups/{groupId}/associated-contacts/{contactId}"),
            path_params=[param[str]("groupId", group_id), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_put_associated_contacts_to_group_f1_ca97_f7_error_mapper,
            request_options=request_options,
        )

    async def contacts_put_associated_contacts_to_opportunity_098_f6405(
        self, opportunity_id: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsPutAssociatedContactsToOpportunity098F6405ErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-contacts/{contactId}"),
            path_params=[param[str]("opportunityId", opportunity_id), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_put_associated_contacts_to_opportunity098_f6405_error_mapper,
            request_options=request_options,
        )

    async def contacts_put_associated_contacts_to_opportunity_c1_b26508(
        self,
        opportunity_id: str,
        *,
        contacts: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi],
        ContactsPutAssociatedContactsToOpportunityC1B26508ErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            contacts: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-contacts"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("contacts", contacts)),
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_put_associated_contacts_to_opportunity_c1_b26508_error_mapper,
            request_options=request_options,
        )

    async def contacts_put_contact_accessors_626023_e8(
        self,
        contact_id: str,
        *,
        type_: TypeOrStr | None = None,
        accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, ContactsPutContactAccessors626023E8ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            type_: Defines the entity's access level.
            accessors: The accessors that have been selected for limited access.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/access"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[TypeOrStr | None]("type", type_),
                param[list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None](
                    "accessors", accessors
                ),
            ),
            decoder=async_json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=contacts_put_contact_accessors626023_e8_error_mapper,
            request_options=request_options,
        )

    async def contacts_put_contact_9_b5285_c5(
        self,
        contact_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        id_: str | None = None,
        id_status: str | None = None,
        is_user: bool | None = None,
        company: str | None = None,
        department: str | None = None,
        company_id: str | None = None,
        contact_type: str | None = None,
        name_prefix: str | None = None,
        first_name: str | None = None,
        middle_name: str | None = None,
        last_name: str | None = None,
        name_suffix: str | None = None,
        full_name: str | None = None,
        is_favorite: bool | None = None,
        is_imported: bool | None = None,
        import_date: RFC3339DateTime | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        last_results: str | None = None,
        last_email: RFC3339DateTime | None = None,
        last_attempt: RFC3339DateTime | None = None,
        last_reach: RFC3339DateTime | None = None,
        last_meeting: RFC3339DateTime | None = None,
        last_letter_sent: RFC3339DateTime | None = None,
        messenger_id: str | None = None,
        referred_by: str | None = None,
        salutation: str | None = None,
        job_title: str | None = None,
        ama_score: int | None = None,
        email_address: str | None = None,
        alt_email_address: str | None = None,
        personal_email_address: str | None = None,
        website: str | None = None,
        birthday: RFC3339DateTime | None = None,
        business_address: ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None = None,
        business_phone: str | None = None,
        business_extension: str | None = None,
        business_country_code: int | None = None,
        business_mask_format: str | None = None,
        mobile_phone: str | None = None,
        mobile_extension: str | None = None,
        mobile_country_code: int | None = None,
        mobile_mask_format: str | None = None,
        fax_phone: str | None = None,
        fax_extension: str | None = None,
        fax_country_code: int | None = None,
        fax_mask_format: str | None = None,
        home_address: ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None = None,
        home_phone: str | None = None,
        home_extension: str | None = None,
        home_country_code: int | None = None,
        home_mask_format: str | None = None,
        alternate_phone: str | None = None,
        alternate_extension: str | None = None,
        alternate_country_code: int | None = None,
        alternate_mask_format: str | None = None,
        pager_phone: str | None = None,
        pager_extension: str | None = None,
        pager_country_code: int | None = None,
        pager_mask_format: str | None = None,
        aem_opt_out: bool | None = None,
        aem_bounce_back: bool | None = None,
        record_manager_id: str | None = None,
        quickbooks_id: str | None = None,
        nylas_contact_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsPutContact9B5285C5ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
            id_: The unique identifier (id) for this contact.
            id_status: The relative social or professional position of an individual within a group or organization.
            is_user: An indicator if this contact is also a user within the system.
            company: The organization that this contact is associated with.
            department: An area of special expertise or responsibility.
            company_id: The unique identifier (companyID) for a given companies.
            contact_type: The type of contact: Contact, Secondary, or User.
            name_prefix: A patronymic prefix.
            first_name: A personal given name.
            middle_name: A name between one's first name and surname.
            last_name: The family name or surname.
            name_suffix: Provides additional information about the person that identifies an individual position,
                educational degree, accreditation, orffice, or honors.
            full_name: The first name, any middle names, and surname of a contact. This may also include name prefixes
                and sufixes that are defined within Act!
            is_favorite: Assign this contact as a favorite.
            is_imported: Identifies last communication or action with a contact.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            is_private: Identifies last communication or action with a contact.
            acl: Access Levels
            last_results: Identifies last communication or action with a contact.
            last_email: Value sent with the request.
            last_attempt: Value sent with the request.
            last_reach: Value sent with the request.
            last_meeting: Value sent with the request.
            last_letter_sent: Value sent with the request.
            messenger_id: An online identifier alias.
            referred_by: Indicates how this contact came about.
            salutation: A gesture or utterance made as a greeting or acknowledgment.
            job_title: The title or position this contact holds.
            ama_score: The contact's
            email_address: A unique electronic address that an individual can be contacted.
            alt_email_address: A unique electronic address that an individual can be contacted.
            personal_email_address: A unique electronic address that an individual can be contacted.
            website: The contact's web site.
            birthday: The anniversary of the day on which a person was born.
            business_address: The contact's business address.
            business_phone: The contact's business phone number.
            business_extension: The contact's business phone number extension.
            business_country_code: The contact's business phone country code.
            business_mask_format: The contact's business phone mask format.
            mobile_phone: The contact's mobile phone number.
            mobile_extension: The contact's mobile phone extension.
            mobile_country_code: The contact's mobile phone country code.
            mobile_mask_format: The contact's mobile phone mask format.
            fax_phone: The contact's fax phone number.
            fax_extension: The contact's fax phone number extension.
            fax_country_code: The contact's fax phone country code.
            fax_mask_format: The contact's fax phone mask format.
            home_address: The contact's home address.
            home_phone: The contact's home phone number.
            home_extension: The contact's home phone extension.
            home_country_code: The contact's home phone country code.
            home_mask_format: The contact's home phone mask format.
            alternate_phone: The contact's alternate phone number.
            alternate_extension: The contact's alternate phone number extension.
            alternate_country_code: The contact's alternate phone country code.
            alternate_mask_format: The contact's alternate phone mask.
            pager_phone: The contact's pager phone number.
            pager_extension: The contact's pager phone number extension
            pager_country_code: The contact's pager phone country code.
            pager_mask_format: The contact's pager phone mask.
            aem_opt_out: Value sent with the request.
            aem_bounce_back: Value sent with the request.
            record_manager_id: The record manager.
            quickbooks_id: Quickbooks external Id to match record with quickbooks contact
            nylas_contact_id: Nylas contact Id to match record with a contact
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
            url_template=self._server.default("/api/contacts/{contactId}"),
            path_params=[param[str]("contactId", contact_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("idStatus", id_status),
                param[bool | None]("isUser", is_user),
                param[str | None]("company", company),
                param[str | None]("department", department),
                param[str | None]("companyID", company_id),
                param[str | None]("contactType", contact_type),
                param[str | None]("namePrefix", name_prefix),
                param[str | None]("firstName", first_name),
                param[str | None]("middleName", middle_name),
                param[str | None]("lastName", last_name),
                param[str | None]("nameSuffix", name_suffix),
                param[str | None]("fullName", full_name),
                param[bool | None]("isFavorite", is_favorite),
                param[bool | None]("isImported", is_imported),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[str | None]("lastResults", last_results),
                param[RFC3339DateTime | None]("lastEmail", last_email),
                param[RFC3339DateTime | None]("lastAttempt", last_attempt),
                param[RFC3339DateTime | None]("lastReach", last_reach),
                param[RFC3339DateTime | None]("lastMeeting", last_meeting),
                param[RFC3339DateTime | None]("lastLetterSent", last_letter_sent),
                param[str | None]("messengerID", messenger_id),
                param[str | None]("referredBy", referred_by),
                param[str | None]("salutation", salutation),
                param[str | None]("jobTitle", job_title),
                param[int | None]("amaScore", ama_score),
                param[str | None]("emailAddress", email_address),
                param[str | None]("altEmailAddress", alt_email_address),
                param[str | None]("personalEmailAddress", personal_email_address),
                param[str | None]("website", website),
                param[RFC3339DateTime | None]("birthday", birthday),
                param[ActWebApiModelsAddressVariantHnjfvw | ActWebApiModelsAddressVariantHnjfvwDict | None](
                    "businessAddress", business_address
                ),
                param[str | None]("businessPhone", business_phone),
                param[str | None]("businessExtension", business_extension),
                param[int | None]("businessCountryCode", business_country_code),
                param[str | None]("businessMaskFormat", business_mask_format),
                param[str | None]("mobilePhone", mobile_phone),
                param[str | None]("mobileExtension", mobile_extension),
                param[int | None]("mobileCountryCode", mobile_country_code),
                param[str | None]("mobileMaskFormat", mobile_mask_format),
                param[str | None]("faxPhone", fax_phone),
                param[str | None]("faxExtension", fax_extension),
                param[int | None]("faxCountryCode", fax_country_code),
                param[str | None]("faxMaskFormat", fax_mask_format),
                param[ActWebApiModelsAddressVariantBhwthg | ActWebApiModelsAddressVariantBhwthgDict | None](
                    "homeAddress", home_address
                ),
                param[str | None]("homePhone", home_phone),
                param[str | None]("homeExtension", home_extension),
                param[int | None]("homeCountryCode", home_country_code),
                param[str | None]("homeMaskFormat", home_mask_format),
                param[str | None]("alternatePhone", alternate_phone),
                param[str | None]("alternateExtension", alternate_extension),
                param[int | None]("alternateCountryCode", alternate_country_code),
                param[str | None]("alternateMaskFormat", alternate_mask_format),
                param[str | None]("pagerPhone", pager_phone),
                param[str | None]("pagerExtension", pager_extension),
                param[int | None]("pagerCountryCode", pager_country_code),
                param[str | None]("pagerMaskFormat", pager_mask_format),
                param[bool | None]("aemOptOut", aem_opt_out),
                param[bool | None]("aemBounceBack", aem_bounce_back),
                param[str | None]("recordManagerID", record_manager_id),
                param[str | None]("quickbooksId", quickbooks_id),
                param[str | None]("nylasContactId", nylas_contact_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsContactsContactActWebApiContactsApi],
            error_mapper=contacts_put_contact9_b5285_c5_error_mapper,
            request_options=request_options,
        )

    async def contacts_put_duplicate_contacts_5_bfa5_e9_a(
        self,
        *,
        primary_fields: bool | None = None,
        contacts: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsPutDuplicateContacts5Bfa5E9AErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            primary_fields: Duplicate contact will only primary fields: {Primary Fields: True | All Fields: false
            contacts: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/duplicate"),
            query_params=[param[bool | None]("primaryFields", primary_fields)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("contacts", contacts)),
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_put_duplicate_contacts5_bfa5_e9_a_error_mapper,
            request_options=request_options,
        )

    async def contacts_put_duplicate_contacts_a9_b3_d92_a(
        self,
        contact_id: str,
        *,
        primary_fields: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiContactsApi], ContactsPutDuplicateContactsA9B3D92AErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            primary_fields: Duplicate contact will only primary fields: {Primary Fields: True | All Fields: false
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/duplicate"),
            path_params=[param[str]("contactId", contact_id)],
            query_params=[param[bool | None]("primaryFields", primary_fields)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiContactsApi]],
            error_mapper=contacts_put_duplicate_contacts_a9_b3_d92_a_error_mapper,
            request_options=request_options,
        )

    async def contacts_put_hot_lead_subscription_2249_f5_f4(
        self, contact_id: str, *, active: bool | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiContactsApi, ContactsPutHotLeadSubscription2249F5F4ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            active: If the contact will be subscribed to hot leads.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/hotlead-subscription"),
            path_params=[param[str]("contactId", contact_id)],
            query_params=[param[bool | None]("active", active)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[ActWebApiModelsContactsContactActWebApiContactsApi],
            error_mapper=contacts_put_hot_lead_subscription2249_f5_f4_error_mapper,
            request_options=request_options,
        )

    async def contacts_put_web_info_802_ba403(
        self,
        id_template: str,
        link_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        href: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, ContactsPutWebInfo802Ba403ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given WebInfo Group.
            link_id: The unique identifier (id) for a WebInfo Group HyperLink.
            id_: Value sent with the request.
            name: Name of the anchor link tag
            href: Specifies the URL of the page the link will redirect to.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/webinfo/{id}/HyperLink/{linkId}"),
            path_params=[param[str]("id", id_template), param[str]("linkId", link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_), param[str | None]("name", name), param[str | None]("href", href)
            ),
            decoder=async_json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=contacts_put_web_info802_ba403_error_mapper,
            request_options=request_options,
        )
