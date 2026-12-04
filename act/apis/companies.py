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
from ..errors.companies_delete_associated_companies_from_contact_e46_f5427_error import (
    CompaniesDeleteAssociatedCompaniesFromContactE46F5427ErrorBody,
    companies_delete_associated_companies_from_contact_e46_f5427_error_mapper,
)
from ..errors.companies_delete_associated_companies_from_contact_f2_baec23_error import (
    CompaniesDeleteAssociatedCompaniesFromContactF2Baec23ErrorBody,
    companies_delete_associated_companies_from_contact_f2_baec23_error_mapper,
)
from ..errors.companies_delete_associated_companies_from_opportunity5_a36_c037_error import (
    CompaniesDeleteAssociatedCompaniesFromOpportunity5A36C037ErrorBody,
    companies_delete_associated_companies_from_opportunity5_a36_c037_error_mapper,
)
from ..errors.companies_delete_associated_companies_from_opportunity_c7536000_error import (
    CompaniesDeleteAssociatedCompaniesFromOpportunityC7536000ErrorBody,
    companies_delete_associated_companies_from_opportunity_c7536000_error_mapper,
)
from ..errors.companies_delete_company_b5_d7_c6_b0_error import (
    CompaniesDeleteCompanyB5D7C6B0ErrorBody,
    companies_delete_company_b5_d7_c6_b0_error_mapper,
)
from ..errors.companies_get_associated_companies_by_contact87388_c7_a_error import (
    CompaniesGetAssociatedCompaniesByContact87388C7AErrorBody,
    companies_get_associated_companies_by_contact87388_c7_a_error_mapper,
)
from ..errors.companies_get_associated_companies_from_activity67_cdae40_error import (
    CompaniesGetAssociatedCompaniesFromActivity67Cdae40ErrorBody,
    companies_get_associated_companies_from_activity67_cdae40_error_mapper,
)
from ..errors.companies_get_associated_companies_from_custom_entity86_bb9475_error import (
    CompaniesGetAssociatedCompaniesFromCustomEntity86Bb9475ErrorBody,
    companies_get_associated_companies_from_custom_entity86_bb9475_error_mapper,
)
from ..errors.companies_get_associated_companies_from_opportunity2_e5_b3_f85_error import (
    CompaniesGetAssociatedCompaniesFromOpportunity2E5B3F85ErrorBody,
    companies_get_associated_companies_from_opportunity2_e5_b3_f85_error_mapper,
)
from ..errors.companies_get_companies_bf3259_e6_error import (
    CompaniesGetCompaniesBf3259E6ErrorBody,
    companies_get_companies_bf3259_e6_error_mapper,
)
from ..errors.companies_get_company_ac884_df5_error import (
    CompaniesGetCompanyAc884Df5ErrorBody,
    companies_get_company_ac884_df5_error_mapper,
)
from ..errors.companies_get_company_access_level_bbd21_bbe_error import (
    CompaniesGetCompanyAccessLevelBbd21BbeErrorBody,
    companies_get_company_access_level_bbd21_bbe_error_mapper,
)
from ..errors.companies_get_company_divisions_e369_e41_d_error import (
    CompaniesGetCompanyDivisionsE369E41DErrorBody,
    companies_get_company_divisions_e369_e41_d_error_mapper,
)
from ..errors.companies_get_company_web_info45513234_error import (
    CompaniesGetCompanyWebInfo45513234ErrorBody,
    companies_get_company_web_info45513234_error_mapper,
)
from ..errors.companies_patch_company316_d8304_error import (
    CompaniesPatchCompany316D8304ErrorBody,
    companies_patch_company316_d8304_error_mapper,
)
from ..errors.companies_post_company6941_acd1_error import (
    CompaniesPostCompany6941Acd1ErrorBody,
    companies_post_company6941_acd1_error_mapper,
)
from ..errors.companies_put_associated_companies_to_contact49_b35_db0_error import (
    CompaniesPutAssociatedCompaniesToContact49B35Db0ErrorBody,
    companies_put_associated_companies_to_contact49_b35_db0_error_mapper,
)
from ..errors.companies_put_associated_companies_to_contact_b13_f22_ef_error import (
    CompaniesPutAssociatedCompaniesToContactB13F22EfErrorBody,
    companies_put_associated_companies_to_contact_b13_f22_ef_error_mapper,
)
from ..errors.companies_put_associated_companies_to_opportunity_d1_eda1_d2_error import (
    CompaniesPutAssociatedCompaniesToOpportunityD1Eda1D2ErrorBody,
    companies_put_associated_companies_to_opportunity_d1_eda1_d2_error_mapper,
)
from ..errors.companies_put_associated_companies_to_opportunity_d9_f284_c2_error import (
    CompaniesPutAssociatedCompaniesToOpportunityD9F284C2ErrorBody,
    companies_put_associated_companies_to_opportunity_d9_f284_c2_error_mapper,
)
from ..errors.companies_put_company_a1350_c65_error import (
    CompaniesPutCompanyA1350C65ErrorBody,
    companies_put_company_a1350_c65_error_mapper,
)
from ..errors.companies_put_company_accessors_f48_f95_ca_error import (
    CompaniesPutCompanyAccessorsF48F95CaErrorBody,
    companies_put_company_accessors_f48_f95_ca_error_mapper,
)
from ..errors.companies_put_company_web_info3631_acf6_error import (
    CompaniesPutCompanyWebInfo3631Acf6ErrorBody,
    companies_put_company_web_info3631_acf6_error_mapper,
)
from ..models.act_web_api_models_address_variant_suwimi import (
    ActWebApiModelsAddressVariantSuwimi,
    ActWebApiModelsAddressVariantSuwimiDict,
)
from ..models.act_web_api_models_address_variant_ubgfaa import (
    ActWebApiModelsAddressVariantUbgfaa,
    ActWebApiModelsAddressVariantUbgfaaDict,
)
from ..models.act_web_api_models_address_variant_wxdvxv import (
    ActWebApiModelsAddressVariantWxdvxv,
    ActWebApiModelsAddressVariantWxdvxvDict,
)
from ..models.act_web_api_models_companies_company import ActWebApiModelsCompaniesCompany
from ..models.act_web_api_models_companies_sub_company import ActWebApiModelsCompaniesSubCompany
from ..models.act_web_api_models_contacts_access_level import ActWebApiModelsContactsAccessLevel
from ..models.act_web_api_models_contacts_contact import ActWebApiModelsContactsContact
from ..models.act_web_api_models_users_accessor import ActWebApiModelsUsersAccessor, ActWebApiModelsUsersAccessorDict
from ..models.act_web_api_models_users_web_info import ActWebApiModelsUsersWebInfo
from ..models.enums.type import TypeOrStr
from ..server.server import Server


class Companies:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = CompaniesWithRawResponse(client, server)

    def companies_delete_associated_companies_from_contact_e46_f5427(
        self,
        contact_id: str,
        *,
        companies: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            companies: List of contact identifiers.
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
            self._with_raw_response.companies_delete_associated_companies_from_contact_e46_f5427(
                contact_id, companies=companies, request_options=request_options
            ),
        )

    def companies_delete_associated_companies_from_contact_f2_baec23(
        self, contact_id: str, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            company_id: The unique identifier (id) for a given company.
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
            self._with_raw_response.companies_delete_associated_companies_from_contact_f2_baec23(
                contact_id, company_id, request_options=request_options
            ),
        )

    def companies_delete_associated_companies_from_opportunity_5_a36_c037(
        self, opportunity_id: str, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            company_id: The unique identifier (id) for a given company.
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
            self._with_raw_response.companies_delete_associated_companies_from_opportunity_5_a36_c037(
                opportunity_id, company_id, request_options=request_options
            ),
        )

    def companies_delete_associated_companies_from_opportunity_c7536000(
        self,
        opportunity_id: str,
        *,
        companies: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            companies: List of contact identifiers.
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
            self._with_raw_response.companies_delete_associated_companies_from_opportunity_c7536000(
                opportunity_id, companies=companies, request_options=request_options
            ),
        )

    def companies_delete_company_b5_d7_c6_b0(
        self, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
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
            self._with_raw_response.companies_delete_company_b5_d7_c6_b0(company_id, request_options=request_options)
        )

    def companies_get_associated_companies_by_contact_87388_c7_a(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsCompaniesCompany]:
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
            self._with_raw_response.companies_get_associated_companies_by_contact_87388_c7_a(
                contact_id, request_options=request_options
            ),
        )

    def companies_get_associated_companies_from_activity_67_cdae40(
        self, activity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsCompaniesCompany]:
        """Send a ``GET`` request.

        Args:
            activity_id: The unique identifier (id) for a given contact.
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
            self._with_raw_response.companies_get_associated_companies_from_activity_67_cdae40(
                activity_id, request_options=request_options
            ),
        )

    def companies_get_associated_companies_from_custom_entity_86_bb9475(
        self, entity_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsCompaniesCompany]:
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
            self._with_raw_response.companies_get_associated_companies_from_custom_entity_86_bb9475(
                entity_name, id_, request_options=request_options
            ),
        )

    def companies_get_associated_companies_from_opportunity_2_e5_b3_f85(
        self, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsCompaniesCompany]:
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
            self._with_raw_response.companies_get_associated_companies_from_opportunity_2_e5_b3_f85(
                opportunity_id, request_options=request_options
            ),
        )

    def companies_get_companies_bf3259_e6(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsCompaniesCompany]:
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
        return unwrap(self._with_raw_response.companies_get_companies_bf3259_e6(request_options=request_options))

    def companies_get_company_access_level_bbd21_bbe(
        self, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier for the company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.companies_get_company_access_level_bbd21_bbe(
                company_id, request_options=request_options
            ),
        )

    def companies_get_company_divisions_e369_e41_d(
        self, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsCompaniesSubCompany]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for the company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.companies_get_company_divisions_e369_e41_d(
                company_id, request_options=request_options
            ),
        )

    def companies_get_company_web_info_45513234(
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
        return unwrap(self._with_raw_response.companies_get_company_web_info_45513234(request_options=request_options))

    def companies_get_company_ac884_df5(
        self, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsCompaniesCompany:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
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
            self._with_raw_response.companies_get_company_ac884_df5(company_id, request_options=request_options)
        )

    def companies_patch_company_316_d8304(
        self,
        company_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        address: ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None = None,
        billing_address: ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None = None,
        description: str | None = None,
        division: str | None = None,
        fax: str | None = None,
        fax_extension: str | None = None,
        has_divisions: bool | None = None,
        hierarchy_level: int | None = None,
        id_status: str | None = None,
        import_date: RFC3339DateTime | None = None,
        industry: str | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        number_of_employees: int | None = None,
        root_parent_id: str | None = None,
        parent_id: str | None = None,
        phone: str | None = None,
        phone_extension: str | None = None,
        referred_by: str | None = None,
        region: str | None = None,
        revenue: float | None = None,
        shipping_address: ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None = None,
        sic_code: str | None = None,
        territory: str | None = None,
        ticker_symbol: str | None = None,
        toll_free_phone: str | None = None,
        toll_free_extension: str | None = None,
        website: str | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsCompaniesCompany:
        """Send a ``PATCH`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            id_: The unique identifier (id) for this company.
            name: The company's given name.
            address: The company's business address.
            billing_address: The company's billing address.
            description: A brief written representation or account of this company.
            division: The name of a smaller part of a parent company tasked with overseeing different types of products
                or services than those offered by the parent company.
            fax: The company's fax phone number.
            fax_extension: The company's fax phone number extension.
            has_divisions: This readonly property indicates that this company has divisions.
            hierarchy_level: The positional level of where this company lays within a company hierarchy.
            id_status: The relative social or professional position of an individual within a group or organization.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            industry: Economic activity concerned with the processing of raw materials and manufacture of goods in
                factories.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            number_of_employees: The total number of employees that this company operates with.
            root_parent_id: The unique identifier (id) of the parent company.
            parent_id: The unique identifier (id) of the parent company.
            phone: The company's phone number.
            phone_extension: The company's phone number extension.
            referred_by: Mention or allude to.
            region: A part of a country, of the world, etc., that is different or separate from other parts in some way.
            revenue: The amount of money that this company actually receives during a specific period, including
                discounts and deductions for returned merchandise.
            shipping_address: The company's shipping address.
            sic_code: Standard Industrial Classification (SIC) codes are four-digit numerical codes assigned by the U.S.
                government to business establishments to identify the primary business of the establishment.
            territory: Geographical area.
            ticker_symbol: An arrangement of characters (usually letters) representing a particular security listed on
                an exchange or otherwise traded publicly.
            toll_free_phone: The company's toll free phone number.
            toll_free_extension: The company's toll free phone number.
            website: The company's website.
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
            self._with_raw_response.companies_patch_company_316_d8304(
                company_id,
                id_=id_,
                name=name,
                address=address,
                billing_address=billing_address,
                description=description,
                division=division,
                fax=fax,
                fax_extension=fax_extension,
                has_divisions=has_divisions,
                hierarchy_level=hierarchy_level,
                id_status=id_status,
                import_date=import_date,
                industry=industry,
                is_private=is_private,
                acl=acl,
                number_of_employees=number_of_employees,
                root_parent_id=root_parent_id,
                parent_id=parent_id,
                phone=phone,
                phone_extension=phone_extension,
                referred_by=referred_by,
                region=region,
                revenue=revenue,
                shipping_address=shipping_address,
                sic_code=sic_code,
                territory=territory,
                ticker_symbol=ticker_symbol,
                toll_free_phone=toll_free_phone,
                toll_free_extension=toll_free_extension,
                website=website,
                record_manager_id=record_manager_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    def companies_post_company_6941_acd1(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        address: ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None = None,
        billing_address: ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None = None,
        description: str | None = None,
        division: str | None = None,
        fax: str | None = None,
        fax_extension: str | None = None,
        has_divisions: bool | None = None,
        hierarchy_level: int | None = None,
        id_status: str | None = None,
        import_date: RFC3339DateTime | None = None,
        industry: str | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        number_of_employees: int | None = None,
        root_parent_id: str | None = None,
        parent_id: str | None = None,
        phone: str | None = None,
        phone_extension: str | None = None,
        referred_by: str | None = None,
        region: str | None = None,
        revenue: float | None = None,
        shipping_address: ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None = None,
        sic_code: str | None = None,
        territory: str | None = None,
        ticker_symbol: str | None = None,
        toll_free_phone: str | None = None,
        toll_free_extension: str | None = None,
        website: str | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsCompaniesCompany:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for this company.
            name: The company's given name.
            address: The company's business address.
            billing_address: The company's billing address.
            description: A brief written representation or account of this company.
            division: The name of a smaller part of a parent company tasked with overseeing different types of products
                or services than those offered by the parent company.
            fax: The company's fax phone number.
            fax_extension: The company's fax phone number extension.
            has_divisions: This readonly property indicates that this company has divisions.
            hierarchy_level: The positional level of where this company lays within a company hierarchy.
            id_status: The relative social or professional position of an individual within a group or organization.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            industry: Economic activity concerned with the processing of raw materials and manufacture of goods in
                factories.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            number_of_employees: The total number of employees that this company operates with.
            root_parent_id: The unique identifier (id) of the parent company.
            parent_id: The unique identifier (id) of the parent company.
            phone: The company's phone number.
            phone_extension: The company's phone number extension.
            referred_by: Mention or allude to.
            region: A part of a country, of the world, etc., that is different or separate from other parts in some way.
            revenue: The amount of money that this company actually receives during a specific period, including
                discounts and deductions for returned merchandise.
            shipping_address: The company's shipping address.
            sic_code: Standard Industrial Classification (SIC) codes are four-digit numerical codes assigned by the U.S.
                government to business establishments to identify the primary business of the establishment.
            territory: Geographical area.
            ticker_symbol: An arrangement of characters (usually letters) representing a particular security listed on
                an exchange or otherwise traded publicly.
            toll_free_phone: The company's toll free phone number.
            toll_free_extension: The company's toll free phone number.
            website: The company's website.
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
            self._with_raw_response.companies_post_company_6941_acd1(
                id_=id_,
                name=name,
                address=address,
                billing_address=billing_address,
                description=description,
                division=division,
                fax=fax,
                fax_extension=fax_extension,
                has_divisions=has_divisions,
                hierarchy_level=hierarchy_level,
                id_status=id_status,
                import_date=import_date,
                industry=industry,
                is_private=is_private,
                acl=acl,
                number_of_employees=number_of_employees,
                root_parent_id=root_parent_id,
                parent_id=parent_id,
                phone=phone,
                phone_extension=phone_extension,
                referred_by=referred_by,
                region=region,
                revenue=revenue,
                shipping_address=shipping_address,
                sic_code=sic_code,
                territory=territory,
                ticker_symbol=ticker_symbol,
                toll_free_phone=toll_free_phone,
                toll_free_extension=toll_free_extension,
                website=website,
                record_manager_id=record_manager_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    def companies_put_associated_companies_to_contact_49_b35_db0(
        self, contact_id: str, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContact]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            company_id: The unique identifier (id) for a given contact.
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
            self._with_raw_response.companies_put_associated_companies_to_contact_49_b35_db0(
                contact_id, company_id, request_options=request_options
            ),
        )

    def companies_put_associated_companies_to_contact_b13_f22_ef(
        self,
        contact_id: str,
        *,
        companies: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContact]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            companies: List of contact identifiers.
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
            self._with_raw_response.companies_put_associated_companies_to_contact_b13_f22_ef(
                contact_id, companies=companies, request_options=request_options
            ),
        )

    def companies_put_associated_companies_to_opportunity_d1_eda1_d2(
        self,
        opportunity_id: str,
        *,
        companies: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContact]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            companies: List of contact identifiers.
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
            self._with_raw_response.companies_put_associated_companies_to_opportunity_d1_eda1_d2(
                opportunity_id, companies=companies, request_options=request_options
            ),
        )

    def companies_put_associated_companies_to_opportunity_d9_f284_c2(
        self, opportunity_id: str, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContact]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            company_id: The unique identifier (id) for a given company.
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
            self._with_raw_response.companies_put_associated_companies_to_opportunity_d9_f284_c2(
                opportunity_id, company_id, request_options=request_options
            ),
        )

    def companies_put_company_accessors_f48_f95_ca(
        self,
        company_id: str,
        *,
        type_: TypeOrStr | None = None,
        accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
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
            self._with_raw_response.companies_put_company_accessors_f48_f95_ca(
                company_id, type_=type_, accessors=accessors, request_options=request_options
            ),
        )

    def companies_put_company_web_info_3631_acf6(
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
            self._with_raw_response.companies_put_company_web_info_3631_acf6(
                id_template, link_id, id_=id_, name=name, href=href, request_options=request_options
            ),
        )

    def companies_put_company_a1350_c65(
        self,
        company_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        address: ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None = None,
        billing_address: ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None = None,
        description: str | None = None,
        division: str | None = None,
        fax: str | None = None,
        fax_extension: str | None = None,
        has_divisions: bool | None = None,
        hierarchy_level: int | None = None,
        id_status: str | None = None,
        import_date: RFC3339DateTime | None = None,
        industry: str | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        number_of_employees: int | None = None,
        root_parent_id: str | None = None,
        parent_id: str | None = None,
        phone: str | None = None,
        phone_extension: str | None = None,
        referred_by: str | None = None,
        region: str | None = None,
        revenue: float | None = None,
        shipping_address: ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None = None,
        sic_code: str | None = None,
        territory: str | None = None,
        ticker_symbol: str | None = None,
        toll_free_phone: str | None = None,
        toll_free_extension: str | None = None,
        website: str | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsCompaniesCompany:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            id_: The unique identifier (id) for this company.
            name: The company's given name.
            address: The company's business address.
            billing_address: The company's billing address.
            description: A brief written representation or account of this company.
            division: The name of a smaller part of a parent company tasked with overseeing different types of products
                or services than those offered by the parent company.
            fax: The company's fax phone number.
            fax_extension: The company's fax phone number extension.
            has_divisions: This readonly property indicates that this company has divisions.
            hierarchy_level: The positional level of where this company lays within a company hierarchy.
            id_status: The relative social or professional position of an individual within a group or organization.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            industry: Economic activity concerned with the processing of raw materials and manufacture of goods in
                factories.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            number_of_employees: The total number of employees that this company operates with.
            root_parent_id: The unique identifier (id) of the parent company.
            parent_id: The unique identifier (id) of the parent company.
            phone: The company's phone number.
            phone_extension: The company's phone number extension.
            referred_by: Mention or allude to.
            region: A part of a country, of the world, etc., that is different or separate from other parts in some way.
            revenue: The amount of money that this company actually receives during a specific period, including
                discounts and deductions for returned merchandise.
            shipping_address: The company's shipping address.
            sic_code: Standard Industrial Classification (SIC) codes are four-digit numerical codes assigned by the U.S.
                government to business establishments to identify the primary business of the establishment.
            territory: Geographical area.
            ticker_symbol: An arrangement of characters (usually letters) representing a particular security listed on
                an exchange or otherwise traded publicly.
            toll_free_phone: The company's toll free phone number.
            toll_free_extension: The company's toll free phone number.
            website: The company's website.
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
            self._with_raw_response.companies_put_company_a1350_c65(
                company_id,
                id_=id_,
                name=name,
                address=address,
                billing_address=billing_address,
                description=description,
                division=division,
                fax=fax,
                fax_extension=fax_extension,
                has_divisions=has_divisions,
                hierarchy_level=hierarchy_level,
                id_status=id_status,
                import_date=import_date,
                industry=industry,
                is_private=is_private,
                acl=acl,
                number_of_employees=number_of_employees,
                root_parent_id=root_parent_id,
                parent_id=parent_id,
                phone=phone,
                phone_extension=phone_extension,
                referred_by=referred_by,
                region=region,
                revenue=revenue,
                shipping_address=shipping_address,
                sic_code=sic_code,
                territory=territory,
                ticker_symbol=ticker_symbol,
                toll_free_phone=toll_free_phone,
                toll_free_extension=toll_free_extension,
                website=website,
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
    def with_raw_response(self) -> CompaniesWithRawResponse:
        return self._with_raw_response


class AsyncCompanies:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncCompaniesWithRawResponse(client, server)

    async def companies_delete_associated_companies_from_contact_e46_f5427(
        self,
        contact_id: str,
        *,
        companies: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            companies: List of contact identifiers.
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
            await self._with_raw_response.companies_delete_associated_companies_from_contact_e46_f5427(
                contact_id, companies=companies, request_options=request_options
            ),
        )

    async def companies_delete_associated_companies_from_contact_f2_baec23(
        self, contact_id: str, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            company_id: The unique identifier (id) for a given company.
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
            await self._with_raw_response.companies_delete_associated_companies_from_contact_f2_baec23(
                contact_id, company_id, request_options=request_options
            ),
        )

    async def companies_delete_associated_companies_from_opportunity_5_a36_c037(
        self, opportunity_id: str, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            company_id: The unique identifier (id) for a given company.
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
            await self._with_raw_response.companies_delete_associated_companies_from_opportunity_5_a36_c037(
                opportunity_id, company_id, request_options=request_options
            ),
        )

    async def companies_delete_associated_companies_from_opportunity_c7536000(
        self,
        opportunity_id: str,
        *,
        companies: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            companies: List of contact identifiers.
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
            await self._with_raw_response.companies_delete_associated_companies_from_opportunity_c7536000(
                opportunity_id, companies=companies, request_options=request_options
            ),
        )

    async def companies_delete_company_b5_d7_c6_b0(
        self, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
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
            await self._with_raw_response.companies_delete_company_b5_d7_c6_b0(
                company_id, request_options=request_options
            ),
        )

    async def companies_get_associated_companies_by_contact_87388_c7_a(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsCompaniesCompany]:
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
            await self._with_raw_response.companies_get_associated_companies_by_contact_87388_c7_a(
                contact_id, request_options=request_options
            ),
        )

    async def companies_get_associated_companies_from_activity_67_cdae40(
        self, activity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsCompaniesCompany]:
        """Send a ``GET`` request.

        Args:
            activity_id: The unique identifier (id) for a given contact.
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
            await self._with_raw_response.companies_get_associated_companies_from_activity_67_cdae40(
                activity_id, request_options=request_options
            ),
        )

    async def companies_get_associated_companies_from_custom_entity_86_bb9475(
        self, entity_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsCompaniesCompany]:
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
            await self._with_raw_response.companies_get_associated_companies_from_custom_entity_86_bb9475(
                entity_name, id_, request_options=request_options
            ),
        )

    async def companies_get_associated_companies_from_opportunity_2_e5_b3_f85(
        self, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsCompaniesCompany]:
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
            await self._with_raw_response.companies_get_associated_companies_from_opportunity_2_e5_b3_f85(
                opportunity_id, request_options=request_options
            ),
        )

    async def companies_get_companies_bf3259_e6(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsCompaniesCompany]:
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
        return unwrap(await self._with_raw_response.companies_get_companies_bf3259_e6(request_options=request_options))

    async def companies_get_company_access_level_bbd21_bbe(
        self, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier for the company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.companies_get_company_access_level_bbd21_bbe(
                company_id, request_options=request_options
            ),
        )

    async def companies_get_company_divisions_e369_e41_d(
        self, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsCompaniesSubCompany]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for the company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.companies_get_company_divisions_e369_e41_d(
                company_id, request_options=request_options
            ),
        )

    async def companies_get_company_web_info_45513234(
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
            await self._with_raw_response.companies_get_company_web_info_45513234(request_options=request_options)
        )

    async def companies_get_company_ac884_df5(
        self, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsCompaniesCompany:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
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
            await self._with_raw_response.companies_get_company_ac884_df5(company_id, request_options=request_options)
        )

    async def companies_patch_company_316_d8304(
        self,
        company_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        address: ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None = None,
        billing_address: ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None = None,
        description: str | None = None,
        division: str | None = None,
        fax: str | None = None,
        fax_extension: str | None = None,
        has_divisions: bool | None = None,
        hierarchy_level: int | None = None,
        id_status: str | None = None,
        import_date: RFC3339DateTime | None = None,
        industry: str | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        number_of_employees: int | None = None,
        root_parent_id: str | None = None,
        parent_id: str | None = None,
        phone: str | None = None,
        phone_extension: str | None = None,
        referred_by: str | None = None,
        region: str | None = None,
        revenue: float | None = None,
        shipping_address: ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None = None,
        sic_code: str | None = None,
        territory: str | None = None,
        ticker_symbol: str | None = None,
        toll_free_phone: str | None = None,
        toll_free_extension: str | None = None,
        website: str | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsCompaniesCompany:
        """Send a ``PATCH`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            id_: The unique identifier (id) for this company.
            name: The company's given name.
            address: The company's business address.
            billing_address: The company's billing address.
            description: A brief written representation or account of this company.
            division: The name of a smaller part of a parent company tasked with overseeing different types of products
                or services than those offered by the parent company.
            fax: The company's fax phone number.
            fax_extension: The company's fax phone number extension.
            has_divisions: This readonly property indicates that this company has divisions.
            hierarchy_level: The positional level of where this company lays within a company hierarchy.
            id_status: The relative social or professional position of an individual within a group or organization.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            industry: Economic activity concerned with the processing of raw materials and manufacture of goods in
                factories.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            number_of_employees: The total number of employees that this company operates with.
            root_parent_id: The unique identifier (id) of the parent company.
            parent_id: The unique identifier (id) of the parent company.
            phone: The company's phone number.
            phone_extension: The company's phone number extension.
            referred_by: Mention or allude to.
            region: A part of a country, of the world, etc., that is different or separate from other parts in some way.
            revenue: The amount of money that this company actually receives during a specific period, including
                discounts and deductions for returned merchandise.
            shipping_address: The company's shipping address.
            sic_code: Standard Industrial Classification (SIC) codes are four-digit numerical codes assigned by the U.S.
                government to business establishments to identify the primary business of the establishment.
            territory: Geographical area.
            ticker_symbol: An arrangement of characters (usually letters) representing a particular security listed on
                an exchange or otherwise traded publicly.
            toll_free_phone: The company's toll free phone number.
            toll_free_extension: The company's toll free phone number.
            website: The company's website.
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
            await self._with_raw_response.companies_patch_company_316_d8304(
                company_id,
                id_=id_,
                name=name,
                address=address,
                billing_address=billing_address,
                description=description,
                division=division,
                fax=fax,
                fax_extension=fax_extension,
                has_divisions=has_divisions,
                hierarchy_level=hierarchy_level,
                id_status=id_status,
                import_date=import_date,
                industry=industry,
                is_private=is_private,
                acl=acl,
                number_of_employees=number_of_employees,
                root_parent_id=root_parent_id,
                parent_id=parent_id,
                phone=phone,
                phone_extension=phone_extension,
                referred_by=referred_by,
                region=region,
                revenue=revenue,
                shipping_address=shipping_address,
                sic_code=sic_code,
                territory=territory,
                ticker_symbol=ticker_symbol,
                toll_free_phone=toll_free_phone,
                toll_free_extension=toll_free_extension,
                website=website,
                record_manager_id=record_manager_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    async def companies_post_company_6941_acd1(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        address: ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None = None,
        billing_address: ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None = None,
        description: str | None = None,
        division: str | None = None,
        fax: str | None = None,
        fax_extension: str | None = None,
        has_divisions: bool | None = None,
        hierarchy_level: int | None = None,
        id_status: str | None = None,
        import_date: RFC3339DateTime | None = None,
        industry: str | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        number_of_employees: int | None = None,
        root_parent_id: str | None = None,
        parent_id: str | None = None,
        phone: str | None = None,
        phone_extension: str | None = None,
        referred_by: str | None = None,
        region: str | None = None,
        revenue: float | None = None,
        shipping_address: ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None = None,
        sic_code: str | None = None,
        territory: str | None = None,
        ticker_symbol: str | None = None,
        toll_free_phone: str | None = None,
        toll_free_extension: str | None = None,
        website: str | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsCompaniesCompany:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for this company.
            name: The company's given name.
            address: The company's business address.
            billing_address: The company's billing address.
            description: A brief written representation or account of this company.
            division: The name of a smaller part of a parent company tasked with overseeing different types of products
                or services than those offered by the parent company.
            fax: The company's fax phone number.
            fax_extension: The company's fax phone number extension.
            has_divisions: This readonly property indicates that this company has divisions.
            hierarchy_level: The positional level of where this company lays within a company hierarchy.
            id_status: The relative social or professional position of an individual within a group or organization.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            industry: Economic activity concerned with the processing of raw materials and manufacture of goods in
                factories.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            number_of_employees: The total number of employees that this company operates with.
            root_parent_id: The unique identifier (id) of the parent company.
            parent_id: The unique identifier (id) of the parent company.
            phone: The company's phone number.
            phone_extension: The company's phone number extension.
            referred_by: Mention or allude to.
            region: A part of a country, of the world, etc., that is different or separate from other parts in some way.
            revenue: The amount of money that this company actually receives during a specific period, including
                discounts and deductions for returned merchandise.
            shipping_address: The company's shipping address.
            sic_code: Standard Industrial Classification (SIC) codes are four-digit numerical codes assigned by the U.S.
                government to business establishments to identify the primary business of the establishment.
            territory: Geographical area.
            ticker_symbol: An arrangement of characters (usually letters) representing a particular security listed on
                an exchange or otherwise traded publicly.
            toll_free_phone: The company's toll free phone number.
            toll_free_extension: The company's toll free phone number.
            website: The company's website.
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
            await self._with_raw_response.companies_post_company_6941_acd1(
                id_=id_,
                name=name,
                address=address,
                billing_address=billing_address,
                description=description,
                division=division,
                fax=fax,
                fax_extension=fax_extension,
                has_divisions=has_divisions,
                hierarchy_level=hierarchy_level,
                id_status=id_status,
                import_date=import_date,
                industry=industry,
                is_private=is_private,
                acl=acl,
                number_of_employees=number_of_employees,
                root_parent_id=root_parent_id,
                parent_id=parent_id,
                phone=phone,
                phone_extension=phone_extension,
                referred_by=referred_by,
                region=region,
                revenue=revenue,
                shipping_address=shipping_address,
                sic_code=sic_code,
                territory=territory,
                ticker_symbol=ticker_symbol,
                toll_free_phone=toll_free_phone,
                toll_free_extension=toll_free_extension,
                website=website,
                record_manager_id=record_manager_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    async def companies_put_associated_companies_to_contact_49_b35_db0(
        self, contact_id: str, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContact]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            company_id: The unique identifier (id) for a given contact.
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
            await self._with_raw_response.companies_put_associated_companies_to_contact_49_b35_db0(
                contact_id, company_id, request_options=request_options
            ),
        )

    async def companies_put_associated_companies_to_contact_b13_f22_ef(
        self,
        contact_id: str,
        *,
        companies: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContact]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            companies: List of contact identifiers.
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
            await self._with_raw_response.companies_put_associated_companies_to_contact_b13_f22_ef(
                contact_id, companies=companies, request_options=request_options
            ),
        )

    async def companies_put_associated_companies_to_opportunity_d1_eda1_d2(
        self,
        opportunity_id: str,
        *,
        companies: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContact]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            companies: List of contact identifiers.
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
            await self._with_raw_response.companies_put_associated_companies_to_opportunity_d1_eda1_d2(
                opportunity_id, companies=companies, request_options=request_options
            ),
        )

    async def companies_put_associated_companies_to_opportunity_d9_f284_c2(
        self, opportunity_id: str, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsContactsContact]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            company_id: The unique identifier (id) for a given company.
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
            await self._with_raw_response.companies_put_associated_companies_to_opportunity_d9_f284_c2(
                opportunity_id, company_id, request_options=request_options
            ),
        )

    async def companies_put_company_accessors_f48_f95_ca(
        self,
        company_id: str,
        *,
        type_: TypeOrStr | None = None,
        accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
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
            await self._with_raw_response.companies_put_company_accessors_f48_f95_ca(
                company_id, type_=type_, accessors=accessors, request_options=request_options
            ),
        )

    async def companies_put_company_web_info_3631_acf6(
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
            await self._with_raw_response.companies_put_company_web_info_3631_acf6(
                id_template, link_id, id_=id_, name=name, href=href, request_options=request_options
            ),
        )

    async def companies_put_company_a1350_c65(
        self,
        company_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        address: ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None = None,
        billing_address: ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None = None,
        description: str | None = None,
        division: str | None = None,
        fax: str | None = None,
        fax_extension: str | None = None,
        has_divisions: bool | None = None,
        hierarchy_level: int | None = None,
        id_status: str | None = None,
        import_date: RFC3339DateTime | None = None,
        industry: str | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        number_of_employees: int | None = None,
        root_parent_id: str | None = None,
        parent_id: str | None = None,
        phone: str | None = None,
        phone_extension: str | None = None,
        referred_by: str | None = None,
        region: str | None = None,
        revenue: float | None = None,
        shipping_address: ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None = None,
        sic_code: str | None = None,
        territory: str | None = None,
        ticker_symbol: str | None = None,
        toll_free_phone: str | None = None,
        toll_free_extension: str | None = None,
        website: str | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsCompaniesCompany:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            id_: The unique identifier (id) for this company.
            name: The company's given name.
            address: The company's business address.
            billing_address: The company's billing address.
            description: A brief written representation or account of this company.
            division: The name of a smaller part of a parent company tasked with overseeing different types of products
                or services than those offered by the parent company.
            fax: The company's fax phone number.
            fax_extension: The company's fax phone number extension.
            has_divisions: This readonly property indicates that this company has divisions.
            hierarchy_level: The positional level of where this company lays within a company hierarchy.
            id_status: The relative social or professional position of an individual within a group or organization.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            industry: Economic activity concerned with the processing of raw materials and manufacture of goods in
                factories.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            number_of_employees: The total number of employees that this company operates with.
            root_parent_id: The unique identifier (id) of the parent company.
            parent_id: The unique identifier (id) of the parent company.
            phone: The company's phone number.
            phone_extension: The company's phone number extension.
            referred_by: Mention or allude to.
            region: A part of a country, of the world, etc., that is different or separate from other parts in some way.
            revenue: The amount of money that this company actually receives during a specific period, including
                discounts and deductions for returned merchandise.
            shipping_address: The company's shipping address.
            sic_code: Standard Industrial Classification (SIC) codes are four-digit numerical codes assigned by the U.S.
                government to business establishments to identify the primary business of the establishment.
            territory: Geographical area.
            ticker_symbol: An arrangement of characters (usually letters) representing a particular security listed on
                an exchange or otherwise traded publicly.
            toll_free_phone: The company's toll free phone number.
            toll_free_extension: The company's toll free phone number.
            website: The company's website.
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
            await self._with_raw_response.companies_put_company_a1350_c65(
                company_id,
                id_=id_,
                name=name,
                address=address,
                billing_address=billing_address,
                description=description,
                division=division,
                fax=fax,
                fax_extension=fax_extension,
                has_divisions=has_divisions,
                hierarchy_level=hierarchy_level,
                id_status=id_status,
                import_date=import_date,
                industry=industry,
                is_private=is_private,
                acl=acl,
                number_of_employees=number_of_employees,
                root_parent_id=root_parent_id,
                parent_id=parent_id,
                phone=phone,
                phone_extension=phone_extension,
                referred_by=referred_by,
                region=region,
                revenue=revenue,
                shipping_address=shipping_address,
                sic_code=sic_code,
                territory=territory,
                ticker_symbol=ticker_symbol,
                toll_free_phone=toll_free_phone,
                toll_free_extension=toll_free_extension,
                website=website,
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
    def with_raw_response(self) -> AsyncCompaniesWithRawResponse:
        return self._with_raw_response


class CompaniesWithRawResponse(BaseRawResponse[RawClient, Server]):
    def companies_delete_associated_companies_from_contact_e46_f5427(
        self,
        contact_id: str,
        *,
        companies: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CompaniesDeleteAssociatedCompaniesFromContactE46F5427ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            companies: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/associated-companies"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("companies", companies)),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=companies_delete_associated_companies_from_contact_e46_f5427_error_mapper,
            request_options=request_options,
        )

    def companies_delete_associated_companies_from_contact_f2_baec23(
        self, contact_id: str, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CompaniesDeleteAssociatedCompaniesFromContactF2Baec23ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            company_id: The unique identifier (id) for a given company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/associated-companies/{companyId}"),
            path_params=[param[str]("contactId", contact_id), param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=companies_delete_associated_companies_from_contact_f2_baec23_error_mapper,
            request_options=request_options,
        )

    def companies_delete_associated_companies_from_opportunity_5_a36_c037(
        self, opportunity_id: str, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CompaniesDeleteAssociatedCompaniesFromOpportunity5A36C037ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            company_id: The unique identifier (id) for a given company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-companies/{companyId}"),
            path_params=[param[str]("opportunityId", opportunity_id), param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=companies_delete_associated_companies_from_opportunity5_a36_c037_error_mapper,
            request_options=request_options,
        )

    def companies_delete_associated_companies_from_opportunity_c7536000(
        self,
        opportunity_id: str,
        *,
        companies: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CompaniesDeleteAssociatedCompaniesFromOpportunityC7536000ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            companies: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-companies"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("companies", companies)),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=companies_delete_associated_companies_from_opportunity_c7536000_error_mapper,
            request_options=request_options,
        )

    def companies_delete_company_b5_d7_c6_b0(
        self, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CompaniesDeleteCompanyB5D7C6B0ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/companies/{companyId}"),
            path_params=[param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=companies_delete_company_b5_d7_c6_b0_error_mapper,
            request_options=request_options,
        )

    def companies_get_associated_companies_by_contact_87388_c7_a(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsCompaniesCompany], CompaniesGetAssociatedCompaniesByContact87388C7AErrorBody]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{contactId}/associated-companies"),
            path_params=[param[str]("contactId", contact_id)],
            decoder=json_decoder[list[ActWebApiModelsCompaniesCompany]],
            error_mapper=companies_get_associated_companies_by_contact87388_c7_a_error_mapper,
            request_options=request_options,
        )

    def companies_get_associated_companies_from_activity_67_cdae40(
        self, activity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsCompaniesCompany], CompaniesGetAssociatedCompaniesFromActivity67Cdae40ErrorBody]:
        """Send a ``GET`` request.

        Args:
            activity_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/activities/{activityId}/associated-companies"),
            path_params=[param[str]("activityId", activity_id)],
            decoder=json_decoder[list[ActWebApiModelsCompaniesCompany]],
            error_mapper=companies_get_associated_companies_from_activity67_cdae40_error_mapper,
            request_options=request_options,
        )

    def companies_get_associated_companies_from_custom_entity_86_bb9475(
        self, entity_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsCompaniesCompany], CompaniesGetAssociatedCompaniesFromCustomEntity86Bb9475ErrorBody
    ]:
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
            url_template=self._server.default("/api/{entityName}/{id}/associated-companies"),
            path_params=[param[str]("entityName", entity_name), param[str]("id", id_)],
            decoder=json_decoder[list[ActWebApiModelsCompaniesCompany]],
            error_mapper=companies_get_associated_companies_from_custom_entity86_bb9475_error_mapper,
            request_options=request_options,
        )

    def companies_get_associated_companies_from_opportunity_2_e5_b3_f85(
        self, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsCompaniesCompany], CompaniesGetAssociatedCompaniesFromOpportunity2E5B3F85ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-companies"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            decoder=json_decoder[list[ActWebApiModelsCompaniesCompany]],
            error_mapper=companies_get_associated_companies_from_opportunity2_e5_b3_f85_error_mapper,
            request_options=request_options,
        )

    def companies_get_companies_bf3259_e6(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsCompaniesCompany], CompaniesGetCompaniesBf3259E6ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies"),
            decoder=json_decoder[list[ActWebApiModelsCompaniesCompany]],
            error_mapper=companies_get_companies_bf3259_e6_error_mapper,
            request_options=request_options,
        )

    def companies_get_company_access_level_bbd21_bbe(
        self, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, CompaniesGetCompanyAccessLevelBbd21BbeErrorBody]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier for the company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/{companyId}/access"),
            path_params=[param[str]("companyId", company_id)],
            decoder=json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=companies_get_company_access_level_bbd21_bbe_error_mapper,
            request_options=request_options,
        )

    def companies_get_company_divisions_e369_e41_d(
        self, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsCompaniesSubCompany], CompaniesGetCompanyDivisionsE369E41DErrorBody]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for the company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/{companyId}/divisions"),
            path_params=[param[str]("companyId", company_id)],
            decoder=json_decoder[list[ActWebApiModelsCompaniesSubCompany]],
            error_mapper=companies_get_company_divisions_e369_e41_d_error_mapper,
            request_options=request_options,
        )

    def companies_get_company_web_info_45513234(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsUsersWebInfo], CompaniesGetCompanyWebInfo45513234ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/webinfo"),
            decoder=json_decoder[list[ActWebApiModelsUsersWebInfo]],
            error_mapper=companies_get_company_web_info45513234_error_mapper,
            request_options=request_options,
        )

    def companies_get_company_ac884_df5(
        self, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsCompaniesCompany, CompaniesGetCompanyAc884Df5ErrorBody]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/{companyId}"),
            path_params=[param[str]("companyId", company_id)],
            decoder=json_decoder[ActWebApiModelsCompaniesCompany],
            error_mapper=companies_get_company_ac884_df5_error_mapper,
            request_options=request_options,
        )

    def companies_patch_company_316_d8304(
        self,
        company_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        address: ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None = None,
        billing_address: ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None = None,
        description: str | None = None,
        division: str | None = None,
        fax: str | None = None,
        fax_extension: str | None = None,
        has_divisions: bool | None = None,
        hierarchy_level: int | None = None,
        id_status: str | None = None,
        import_date: RFC3339DateTime | None = None,
        industry: str | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        number_of_employees: int | None = None,
        root_parent_id: str | None = None,
        parent_id: str | None = None,
        phone: str | None = None,
        phone_extension: str | None = None,
        referred_by: str | None = None,
        region: str | None = None,
        revenue: float | None = None,
        shipping_address: ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None = None,
        sic_code: str | None = None,
        territory: str | None = None,
        ticker_symbol: str | None = None,
        toll_free_phone: str | None = None,
        toll_free_extension: str | None = None,
        website: str | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsCompaniesCompany, CompaniesPatchCompany316D8304ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            id_: The unique identifier (id) for this company.
            name: The company's given name.
            address: The company's business address.
            billing_address: The company's billing address.
            description: A brief written representation or account of this company.
            division: The name of a smaller part of a parent company tasked with overseeing different types of products
                or services than those offered by the parent company.
            fax: The company's fax phone number.
            fax_extension: The company's fax phone number extension.
            has_divisions: This readonly property indicates that this company has divisions.
            hierarchy_level: The positional level of where this company lays within a company hierarchy.
            id_status: The relative social or professional position of an individual within a group or organization.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            industry: Economic activity concerned with the processing of raw materials and manufacture of goods in
                factories.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            number_of_employees: The total number of employees that this company operates with.
            root_parent_id: The unique identifier (id) of the parent company.
            parent_id: The unique identifier (id) of the parent company.
            phone: The company's phone number.
            phone_extension: The company's phone number extension.
            referred_by: Mention or allude to.
            region: A part of a country, of the world, etc., that is different or separate from other parts in some way.
            revenue: The amount of money that this company actually receives during a specific period, including
                discounts and deductions for returned merchandise.
            shipping_address: The company's shipping address.
            sic_code: Standard Industrial Classification (SIC) codes are four-digit numerical codes assigned by the U.S.
                government to business establishments to identify the primary business of the establishment.
            territory: Geographical area.
            ticker_symbol: An arrangement of characters (usually letters) representing a particular security listed on
                an exchange or otherwise traded publicly.
            toll_free_phone: The company's toll free phone number.
            toll_free_extension: The company's toll free phone number.
            website: The company's website.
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
            url_template=self._server.default("/api/companies/{companyId}"),
            path_params=[param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None](
                    "address", address
                ),
                param[ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None](
                    "billingAddress", billing_address
                ),
                param[str | None]("description", description),
                param[str | None]("division", division),
                param[str | None]("fax", fax),
                param[str | None]("faxExtension", fax_extension),
                param[bool | None]("hasDivisions", has_divisions),
                param[int | None]("hierarchyLevel", hierarchy_level),
                param[str | None]("idStatus", id_status),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[str | None]("industry", industry),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[int | None]("numberOfEmployees", number_of_employees),
                param[str | None]("rootParentID", root_parent_id),
                param[str | None]("parentID", parent_id),
                param[str | None]("phone", phone),
                param[str | None]("phoneExtension", phone_extension),
                param[str | None]("referredBy", referred_by),
                param[str | None]("region", region),
                param[float | None]("revenue", revenue),
                param[ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None](
                    "shippingAddress", shipping_address
                ),
                param[str | None]("sicCode", sic_code),
                param[str | None]("territory", territory),
                param[str | None]("tickerSymbol", ticker_symbol),
                param[str | None]("tollFreePhone", toll_free_phone),
                param[str | None]("tollFreeExtension", toll_free_extension),
                param[str | None]("website", website),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsCompaniesCompany],
            error_mapper=companies_patch_company316_d8304_error_mapper,
            request_options=request_options,
        )

    def companies_post_company_6941_acd1(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        address: ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None = None,
        billing_address: ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None = None,
        description: str | None = None,
        division: str | None = None,
        fax: str | None = None,
        fax_extension: str | None = None,
        has_divisions: bool | None = None,
        hierarchy_level: int | None = None,
        id_status: str | None = None,
        import_date: RFC3339DateTime | None = None,
        industry: str | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        number_of_employees: int | None = None,
        root_parent_id: str | None = None,
        parent_id: str | None = None,
        phone: str | None = None,
        phone_extension: str | None = None,
        referred_by: str | None = None,
        region: str | None = None,
        revenue: float | None = None,
        shipping_address: ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None = None,
        sic_code: str | None = None,
        territory: str | None = None,
        ticker_symbol: str | None = None,
        toll_free_phone: str | None = None,
        toll_free_extension: str | None = None,
        website: str | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsCompaniesCompany, CompaniesPostCompany6941Acd1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for this company.
            name: The company's given name.
            address: The company's business address.
            billing_address: The company's billing address.
            description: A brief written representation or account of this company.
            division: The name of a smaller part of a parent company tasked with overseeing different types of products
                or services than those offered by the parent company.
            fax: The company's fax phone number.
            fax_extension: The company's fax phone number extension.
            has_divisions: This readonly property indicates that this company has divisions.
            hierarchy_level: The positional level of where this company lays within a company hierarchy.
            id_status: The relative social or professional position of an individual within a group or organization.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            industry: Economic activity concerned with the processing of raw materials and manufacture of goods in
                factories.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            number_of_employees: The total number of employees that this company operates with.
            root_parent_id: The unique identifier (id) of the parent company.
            parent_id: The unique identifier (id) of the parent company.
            phone: The company's phone number.
            phone_extension: The company's phone number extension.
            referred_by: Mention or allude to.
            region: A part of a country, of the world, etc., that is different or separate from other parts in some way.
            revenue: The amount of money that this company actually receives during a specific period, including
                discounts and deductions for returned merchandise.
            shipping_address: The company's shipping address.
            sic_code: Standard Industrial Classification (SIC) codes are four-digit numerical codes assigned by the U.S.
                government to business establishments to identify the primary business of the establishment.
            territory: Geographical area.
            ticker_symbol: An arrangement of characters (usually letters) representing a particular security listed on
                an exchange or otherwise traded publicly.
            toll_free_phone: The company's toll free phone number.
            toll_free_extension: The company's toll free phone number.
            website: The company's website.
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
            url_template=self._server.default("/api/companies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None](
                    "address", address
                ),
                param[ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None](
                    "billingAddress", billing_address
                ),
                param[str | None]("description", description),
                param[str | None]("division", division),
                param[str | None]("fax", fax),
                param[str | None]("faxExtension", fax_extension),
                param[bool | None]("hasDivisions", has_divisions),
                param[int | None]("hierarchyLevel", hierarchy_level),
                param[str | None]("idStatus", id_status),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[str | None]("industry", industry),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[int | None]("numberOfEmployees", number_of_employees),
                param[str | None]("rootParentID", root_parent_id),
                param[str | None]("parentID", parent_id),
                param[str | None]("phone", phone),
                param[str | None]("phoneExtension", phone_extension),
                param[str | None]("referredBy", referred_by),
                param[str | None]("region", region),
                param[float | None]("revenue", revenue),
                param[ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None](
                    "shippingAddress", shipping_address
                ),
                param[str | None]("sicCode", sic_code),
                param[str | None]("territory", territory),
                param[str | None]("tickerSymbol", ticker_symbol),
                param[str | None]("tollFreePhone", toll_free_phone),
                param[str | None]("tollFreeExtension", toll_free_extension),
                param[str | None]("website", website),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsCompaniesCompany],
            error_mapper=companies_post_company6941_acd1_error_mapper,
            request_options=request_options,
        )

    def companies_put_associated_companies_to_contact_49_b35_db0(
        self, contact_id: str, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsContactsContact], CompaniesPutAssociatedCompaniesToContact49B35Db0ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            company_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/associated-companies/{companyId}"),
            path_params=[param[str]("contactId", contact_id), param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsContactsContact]],
            error_mapper=companies_put_associated_companies_to_contact49_b35_db0_error_mapper,
            request_options=request_options,
        )

    def companies_put_associated_companies_to_contact_b13_f22_ef(
        self,
        contact_id: str,
        *,
        companies: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsContactsContact], CompaniesPutAssociatedCompaniesToContactB13F22EfErrorBody]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            companies: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/associated-companies"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("companies", companies)),
            decoder=json_decoder[list[ActWebApiModelsContactsContact]],
            error_mapper=companies_put_associated_companies_to_contact_b13_f22_ef_error_mapper,
            request_options=request_options,
        )

    def companies_put_associated_companies_to_opportunity_d1_eda1_d2(
        self,
        opportunity_id: str,
        *,
        companies: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsContactsContact], CompaniesPutAssociatedCompaniesToOpportunityD1Eda1D2ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            companies: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-companies"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("companies", companies)),
            decoder=json_decoder[list[ActWebApiModelsContactsContact]],
            error_mapper=companies_put_associated_companies_to_opportunity_d1_eda1_d2_error_mapper,
            request_options=request_options,
        )

    def companies_put_associated_companies_to_opportunity_d9_f284_c2(
        self, opportunity_id: str, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsContactsContact], CompaniesPutAssociatedCompaniesToOpportunityD9F284C2ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            company_id: The unique identifier (id) for a given company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-companies/{companyId}"),
            path_params=[param[str]("opportunityId", opportunity_id), param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsContactsContact]],
            error_mapper=companies_put_associated_companies_to_opportunity_d9_f284_c2_error_mapper,
            request_options=request_options,
        )

    def companies_put_company_accessors_f48_f95_ca(
        self,
        company_id: str,
        *,
        type_: TypeOrStr | None = None,
        accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, CompaniesPutCompanyAccessorsF48F95CaErrorBody]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            type_: Defines the entity's access level.
            accessors: The accessors that have been selected for limited access.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/companies/{companyId}/access"),
            path_params=[param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[TypeOrStr | None]("type", type_),
                param[list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None](
                    "accessors", accessors
                ),
            ),
            decoder=json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=companies_put_company_accessors_f48_f95_ca_error_mapper,
            request_options=request_options,
        )

    def companies_put_company_web_info_3631_acf6(
        self,
        id_template: str,
        link_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        href: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, CompaniesPutCompanyWebInfo3631Acf6ErrorBody]:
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
            url_template=self._server.default("/api/companies/webinfo/{id}/HyperLink/{linkId}"),
            path_params=[param[str]("id", id_template), param[str]("linkId", link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_), param[str | None]("name", name), param[str | None]("href", href)
            ),
            decoder=json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=companies_put_company_web_info3631_acf6_error_mapper,
            request_options=request_options,
        )

    def companies_put_company_a1350_c65(
        self,
        company_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        address: ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None = None,
        billing_address: ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None = None,
        description: str | None = None,
        division: str | None = None,
        fax: str | None = None,
        fax_extension: str | None = None,
        has_divisions: bool | None = None,
        hierarchy_level: int | None = None,
        id_status: str | None = None,
        import_date: RFC3339DateTime | None = None,
        industry: str | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        number_of_employees: int | None = None,
        root_parent_id: str | None = None,
        parent_id: str | None = None,
        phone: str | None = None,
        phone_extension: str | None = None,
        referred_by: str | None = None,
        region: str | None = None,
        revenue: float | None = None,
        shipping_address: ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None = None,
        sic_code: str | None = None,
        territory: str | None = None,
        ticker_symbol: str | None = None,
        toll_free_phone: str | None = None,
        toll_free_extension: str | None = None,
        website: str | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsCompaniesCompany, CompaniesPutCompanyA1350C65ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            id_: The unique identifier (id) for this company.
            name: The company's given name.
            address: The company's business address.
            billing_address: The company's billing address.
            description: A brief written representation or account of this company.
            division: The name of a smaller part of a parent company tasked with overseeing different types of products
                or services than those offered by the parent company.
            fax: The company's fax phone number.
            fax_extension: The company's fax phone number extension.
            has_divisions: This readonly property indicates that this company has divisions.
            hierarchy_level: The positional level of where this company lays within a company hierarchy.
            id_status: The relative social or professional position of an individual within a group or organization.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            industry: Economic activity concerned with the processing of raw materials and manufacture of goods in
                factories.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            number_of_employees: The total number of employees that this company operates with.
            root_parent_id: The unique identifier (id) of the parent company.
            parent_id: The unique identifier (id) of the parent company.
            phone: The company's phone number.
            phone_extension: The company's phone number extension.
            referred_by: Mention or allude to.
            region: A part of a country, of the world, etc., that is different or separate from other parts in some way.
            revenue: The amount of money that this company actually receives during a specific period, including
                discounts and deductions for returned merchandise.
            shipping_address: The company's shipping address.
            sic_code: Standard Industrial Classification (SIC) codes are four-digit numerical codes assigned by the U.S.
                government to business establishments to identify the primary business of the establishment.
            territory: Geographical area.
            ticker_symbol: An arrangement of characters (usually letters) representing a particular security listed on
                an exchange or otherwise traded publicly.
            toll_free_phone: The company's toll free phone number.
            toll_free_extension: The company's toll free phone number.
            website: The company's website.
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
            url_template=self._server.default("/api/companies/{companyId}"),
            path_params=[param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None](
                    "address", address
                ),
                param[ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None](
                    "billingAddress", billing_address
                ),
                param[str | None]("description", description),
                param[str | None]("division", division),
                param[str | None]("fax", fax),
                param[str | None]("faxExtension", fax_extension),
                param[bool | None]("hasDivisions", has_divisions),
                param[int | None]("hierarchyLevel", hierarchy_level),
                param[str | None]("idStatus", id_status),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[str | None]("industry", industry),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[int | None]("numberOfEmployees", number_of_employees),
                param[str | None]("rootParentID", root_parent_id),
                param[str | None]("parentID", parent_id),
                param[str | None]("phone", phone),
                param[str | None]("phoneExtension", phone_extension),
                param[str | None]("referredBy", referred_by),
                param[str | None]("region", region),
                param[float | None]("revenue", revenue),
                param[ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None](
                    "shippingAddress", shipping_address
                ),
                param[str | None]("sicCode", sic_code),
                param[str | None]("territory", territory),
                param[str | None]("tickerSymbol", ticker_symbol),
                param[str | None]("tollFreePhone", toll_free_phone),
                param[str | None]("tollFreeExtension", toll_free_extension),
                param[str | None]("website", website),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsCompaniesCompany],
            error_mapper=companies_put_company_a1350_c65_error_mapper,
            request_options=request_options,
        )


class AsyncCompaniesWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def companies_delete_associated_companies_from_contact_e46_f5427(
        self,
        contact_id: str,
        *,
        companies: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CompaniesDeleteAssociatedCompaniesFromContactE46F5427ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            companies: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/associated-companies"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("companies", companies)),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=companies_delete_associated_companies_from_contact_e46_f5427_error_mapper,
            request_options=request_options,
        )

    async def companies_delete_associated_companies_from_contact_f2_baec23(
        self, contact_id: str, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CompaniesDeleteAssociatedCompaniesFromContactF2Baec23ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            company_id: The unique identifier (id) for a given company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/associated-companies/{companyId}"),
            path_params=[param[str]("contactId", contact_id), param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=companies_delete_associated_companies_from_contact_f2_baec23_error_mapper,
            request_options=request_options,
        )

    async def companies_delete_associated_companies_from_opportunity_5_a36_c037(
        self, opportunity_id: str, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CompaniesDeleteAssociatedCompaniesFromOpportunity5A36C037ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            company_id: The unique identifier (id) for a given company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-companies/{companyId}"),
            path_params=[param[str]("opportunityId", opportunity_id), param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=companies_delete_associated_companies_from_opportunity5_a36_c037_error_mapper,
            request_options=request_options,
        )

    async def companies_delete_associated_companies_from_opportunity_c7536000(
        self,
        opportunity_id: str,
        *,
        companies: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], CompaniesDeleteAssociatedCompaniesFromOpportunityC7536000ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            companies: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-companies"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("companies", companies)),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=companies_delete_associated_companies_from_opportunity_c7536000_error_mapper,
            request_options=request_options,
        )

    async def companies_delete_company_b5_d7_c6_b0(
        self, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], CompaniesDeleteCompanyB5D7C6B0ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/companies/{companyId}"),
            path_params=[param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=companies_delete_company_b5_d7_c6_b0_error_mapper,
            request_options=request_options,
        )

    async def companies_get_associated_companies_by_contact_87388_c7_a(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsCompaniesCompany], CompaniesGetAssociatedCompaniesByContact87388C7AErrorBody]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{contactId}/associated-companies"),
            path_params=[param[str]("contactId", contact_id)],
            decoder=async_json_decoder[list[ActWebApiModelsCompaniesCompany]],
            error_mapper=companies_get_associated_companies_by_contact87388_c7_a_error_mapper,
            request_options=request_options,
        )

    async def companies_get_associated_companies_from_activity_67_cdae40(
        self, activity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsCompaniesCompany], CompaniesGetAssociatedCompaniesFromActivity67Cdae40ErrorBody]:
        """Send a ``GET`` request.

        Args:
            activity_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/activities/{activityId}/associated-companies"),
            path_params=[param[str]("activityId", activity_id)],
            decoder=async_json_decoder[list[ActWebApiModelsCompaniesCompany]],
            error_mapper=companies_get_associated_companies_from_activity67_cdae40_error_mapper,
            request_options=request_options,
        )

    async def companies_get_associated_companies_from_custom_entity_86_bb9475(
        self, entity_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsCompaniesCompany], CompaniesGetAssociatedCompaniesFromCustomEntity86Bb9475ErrorBody
    ]:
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
            url_template=self._server.default("/api/{entityName}/{id}/associated-companies"),
            path_params=[param[str]("entityName", entity_name), param[str]("id", id_)],
            decoder=async_json_decoder[list[ActWebApiModelsCompaniesCompany]],
            error_mapper=companies_get_associated_companies_from_custom_entity86_bb9475_error_mapper,
            request_options=request_options,
        )

    async def companies_get_associated_companies_from_opportunity_2_e5_b3_f85(
        self, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsCompaniesCompany], CompaniesGetAssociatedCompaniesFromOpportunity2E5B3F85ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-companies"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            decoder=async_json_decoder[list[ActWebApiModelsCompaniesCompany]],
            error_mapper=companies_get_associated_companies_from_opportunity2_e5_b3_f85_error_mapper,
            request_options=request_options,
        )

    async def companies_get_companies_bf3259_e6(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsCompaniesCompany], CompaniesGetCompaniesBf3259E6ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies"),
            decoder=async_json_decoder[list[ActWebApiModelsCompaniesCompany]],
            error_mapper=companies_get_companies_bf3259_e6_error_mapper,
            request_options=request_options,
        )

    async def companies_get_company_access_level_bbd21_bbe(
        self, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, CompaniesGetCompanyAccessLevelBbd21BbeErrorBody]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier for the company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/{companyId}/access"),
            path_params=[param[str]("companyId", company_id)],
            decoder=async_json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=companies_get_company_access_level_bbd21_bbe_error_mapper,
            request_options=request_options,
        )

    async def companies_get_company_divisions_e369_e41_d(
        self, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsCompaniesSubCompany], CompaniesGetCompanyDivisionsE369E41DErrorBody]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for the company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/{companyId}/divisions"),
            path_params=[param[str]("companyId", company_id)],
            decoder=async_json_decoder[list[ActWebApiModelsCompaniesSubCompany]],
            error_mapper=companies_get_company_divisions_e369_e41_d_error_mapper,
            request_options=request_options,
        )

    async def companies_get_company_web_info_45513234(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsUsersWebInfo], CompaniesGetCompanyWebInfo45513234ErrorBody]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/webinfo"),
            decoder=async_json_decoder[list[ActWebApiModelsUsersWebInfo]],
            error_mapper=companies_get_company_web_info45513234_error_mapper,
            request_options=request_options,
        )

    async def companies_get_company_ac884_df5(
        self, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsCompaniesCompany, CompaniesGetCompanyAc884Df5ErrorBody]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/{companyId}"),
            path_params=[param[str]("companyId", company_id)],
            decoder=async_json_decoder[ActWebApiModelsCompaniesCompany],
            error_mapper=companies_get_company_ac884_df5_error_mapper,
            request_options=request_options,
        )

    async def companies_patch_company_316_d8304(
        self,
        company_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        address: ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None = None,
        billing_address: ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None = None,
        description: str | None = None,
        division: str | None = None,
        fax: str | None = None,
        fax_extension: str | None = None,
        has_divisions: bool | None = None,
        hierarchy_level: int | None = None,
        id_status: str | None = None,
        import_date: RFC3339DateTime | None = None,
        industry: str | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        number_of_employees: int | None = None,
        root_parent_id: str | None = None,
        parent_id: str | None = None,
        phone: str | None = None,
        phone_extension: str | None = None,
        referred_by: str | None = None,
        region: str | None = None,
        revenue: float | None = None,
        shipping_address: ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None = None,
        sic_code: str | None = None,
        territory: str | None = None,
        ticker_symbol: str | None = None,
        toll_free_phone: str | None = None,
        toll_free_extension: str | None = None,
        website: str | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsCompaniesCompany, CompaniesPatchCompany316D8304ErrorBody]:
        """Send a ``PATCH`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            id_: The unique identifier (id) for this company.
            name: The company's given name.
            address: The company's business address.
            billing_address: The company's billing address.
            description: A brief written representation or account of this company.
            division: The name of a smaller part of a parent company tasked with overseeing different types of products
                or services than those offered by the parent company.
            fax: The company's fax phone number.
            fax_extension: The company's fax phone number extension.
            has_divisions: This readonly property indicates that this company has divisions.
            hierarchy_level: The positional level of where this company lays within a company hierarchy.
            id_status: The relative social or professional position of an individual within a group or organization.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            industry: Economic activity concerned with the processing of raw materials and manufacture of goods in
                factories.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            number_of_employees: The total number of employees that this company operates with.
            root_parent_id: The unique identifier (id) of the parent company.
            parent_id: The unique identifier (id) of the parent company.
            phone: The company's phone number.
            phone_extension: The company's phone number extension.
            referred_by: Mention or allude to.
            region: A part of a country, of the world, etc., that is different or separate from other parts in some way.
            revenue: The amount of money that this company actually receives during a specific period, including
                discounts and deductions for returned merchandise.
            shipping_address: The company's shipping address.
            sic_code: Standard Industrial Classification (SIC) codes are four-digit numerical codes assigned by the U.S.
                government to business establishments to identify the primary business of the establishment.
            territory: Geographical area.
            ticker_symbol: An arrangement of characters (usually letters) representing a particular security listed on
                an exchange or otherwise traded publicly.
            toll_free_phone: The company's toll free phone number.
            toll_free_extension: The company's toll free phone number.
            website: The company's website.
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
            url_template=self._server.default("/api/companies/{companyId}"),
            path_params=[param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None](
                    "address", address
                ),
                param[ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None](
                    "billingAddress", billing_address
                ),
                param[str | None]("description", description),
                param[str | None]("division", division),
                param[str | None]("fax", fax),
                param[str | None]("faxExtension", fax_extension),
                param[bool | None]("hasDivisions", has_divisions),
                param[int | None]("hierarchyLevel", hierarchy_level),
                param[str | None]("idStatus", id_status),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[str | None]("industry", industry),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[int | None]("numberOfEmployees", number_of_employees),
                param[str | None]("rootParentID", root_parent_id),
                param[str | None]("parentID", parent_id),
                param[str | None]("phone", phone),
                param[str | None]("phoneExtension", phone_extension),
                param[str | None]("referredBy", referred_by),
                param[str | None]("region", region),
                param[float | None]("revenue", revenue),
                param[ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None](
                    "shippingAddress", shipping_address
                ),
                param[str | None]("sicCode", sic_code),
                param[str | None]("territory", territory),
                param[str | None]("tickerSymbol", ticker_symbol),
                param[str | None]("tollFreePhone", toll_free_phone),
                param[str | None]("tollFreeExtension", toll_free_extension),
                param[str | None]("website", website),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsCompaniesCompany],
            error_mapper=companies_patch_company316_d8304_error_mapper,
            request_options=request_options,
        )

    async def companies_post_company_6941_acd1(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        address: ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None = None,
        billing_address: ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None = None,
        description: str | None = None,
        division: str | None = None,
        fax: str | None = None,
        fax_extension: str | None = None,
        has_divisions: bool | None = None,
        hierarchy_level: int | None = None,
        id_status: str | None = None,
        import_date: RFC3339DateTime | None = None,
        industry: str | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        number_of_employees: int | None = None,
        root_parent_id: str | None = None,
        parent_id: str | None = None,
        phone: str | None = None,
        phone_extension: str | None = None,
        referred_by: str | None = None,
        region: str | None = None,
        revenue: float | None = None,
        shipping_address: ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None = None,
        sic_code: str | None = None,
        territory: str | None = None,
        ticker_symbol: str | None = None,
        toll_free_phone: str | None = None,
        toll_free_extension: str | None = None,
        website: str | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsCompaniesCompany, CompaniesPostCompany6941Acd1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for this company.
            name: The company's given name.
            address: The company's business address.
            billing_address: The company's billing address.
            description: A brief written representation or account of this company.
            division: The name of a smaller part of a parent company tasked with overseeing different types of products
                or services than those offered by the parent company.
            fax: The company's fax phone number.
            fax_extension: The company's fax phone number extension.
            has_divisions: This readonly property indicates that this company has divisions.
            hierarchy_level: The positional level of where this company lays within a company hierarchy.
            id_status: The relative social or professional position of an individual within a group or organization.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            industry: Economic activity concerned with the processing of raw materials and manufacture of goods in
                factories.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            number_of_employees: The total number of employees that this company operates with.
            root_parent_id: The unique identifier (id) of the parent company.
            parent_id: The unique identifier (id) of the parent company.
            phone: The company's phone number.
            phone_extension: The company's phone number extension.
            referred_by: Mention or allude to.
            region: A part of a country, of the world, etc., that is different or separate from other parts in some way.
            revenue: The amount of money that this company actually receives during a specific period, including
                discounts and deductions for returned merchandise.
            shipping_address: The company's shipping address.
            sic_code: Standard Industrial Classification (SIC) codes are four-digit numerical codes assigned by the U.S.
                government to business establishments to identify the primary business of the establishment.
            territory: Geographical area.
            ticker_symbol: An arrangement of characters (usually letters) representing a particular security listed on
                an exchange or otherwise traded publicly.
            toll_free_phone: The company's toll free phone number.
            toll_free_extension: The company's toll free phone number.
            website: The company's website.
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
            url_template=self._server.default("/api/companies"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None](
                    "address", address
                ),
                param[ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None](
                    "billingAddress", billing_address
                ),
                param[str | None]("description", description),
                param[str | None]("division", division),
                param[str | None]("fax", fax),
                param[str | None]("faxExtension", fax_extension),
                param[bool | None]("hasDivisions", has_divisions),
                param[int | None]("hierarchyLevel", hierarchy_level),
                param[str | None]("idStatus", id_status),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[str | None]("industry", industry),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[int | None]("numberOfEmployees", number_of_employees),
                param[str | None]("rootParentID", root_parent_id),
                param[str | None]("parentID", parent_id),
                param[str | None]("phone", phone),
                param[str | None]("phoneExtension", phone_extension),
                param[str | None]("referredBy", referred_by),
                param[str | None]("region", region),
                param[float | None]("revenue", revenue),
                param[ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None](
                    "shippingAddress", shipping_address
                ),
                param[str | None]("sicCode", sic_code),
                param[str | None]("territory", territory),
                param[str | None]("tickerSymbol", ticker_symbol),
                param[str | None]("tollFreePhone", toll_free_phone),
                param[str | None]("tollFreeExtension", toll_free_extension),
                param[str | None]("website", website),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsCompaniesCompany],
            error_mapper=companies_post_company6941_acd1_error_mapper,
            request_options=request_options,
        )

    async def companies_put_associated_companies_to_contact_49_b35_db0(
        self, contact_id: str, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsContactsContact], CompaniesPutAssociatedCompaniesToContact49B35Db0ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            company_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/associated-companies/{companyId}"),
            path_params=[param[str]("contactId", contact_id), param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContact]],
            error_mapper=companies_put_associated_companies_to_contact49_b35_db0_error_mapper,
            request_options=request_options,
        )

    async def companies_put_associated_companies_to_contact_b13_f22_ef(
        self,
        contact_id: str,
        *,
        companies: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsContactsContact], CompaniesPutAssociatedCompaniesToContactB13F22EfErrorBody]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            companies: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/associated-companies"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("companies", companies)),
            decoder=async_json_decoder[list[ActWebApiModelsContactsContact]],
            error_mapper=companies_put_associated_companies_to_contact_b13_f22_ef_error_mapper,
            request_options=request_options,
        )

    async def companies_put_associated_companies_to_opportunity_d1_eda1_d2(
        self,
        opportunity_id: str,
        *,
        companies: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsContactsContact], CompaniesPutAssociatedCompaniesToOpportunityD1Eda1D2ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            companies: List of contact identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-companies"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("companies", companies)),
            decoder=async_json_decoder[list[ActWebApiModelsContactsContact]],
            error_mapper=companies_put_associated_companies_to_opportunity_d1_eda1_d2_error_mapper,
            request_options=request_options,
        )

    async def companies_put_associated_companies_to_opportunity_d9_f284_c2(
        self, opportunity_id: str, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsContactsContact], CompaniesPutAssociatedCompaniesToOpportunityD9F284C2ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            company_id: The unique identifier (id) for a given company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/{opportunityId}/associated-companies/{companyId}"),
            path_params=[param[str]("opportunityId", opportunity_id), param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContact]],
            error_mapper=companies_put_associated_companies_to_opportunity_d9_f284_c2_error_mapper,
            request_options=request_options,
        )

    async def companies_put_company_accessors_f48_f95_ca(
        self,
        company_id: str,
        *,
        type_: TypeOrStr | None = None,
        accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, CompaniesPutCompanyAccessorsF48F95CaErrorBody]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            type_: Defines the entity's access level.
            accessors: The accessors that have been selected for limited access.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/companies/{companyId}/access"),
            path_params=[param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[TypeOrStr | None]("type", type_),
                param[list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None](
                    "accessors", accessors
                ),
            ),
            decoder=async_json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=companies_put_company_accessors_f48_f95_ca_error_mapper,
            request_options=request_options,
        )

    async def companies_put_company_web_info_3631_acf6(
        self,
        id_template: str,
        link_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        href: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, CompaniesPutCompanyWebInfo3631Acf6ErrorBody]:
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
            url_template=self._server.default("/api/companies/webinfo/{id}/HyperLink/{linkId}"),
            path_params=[param[str]("id", id_template), param[str]("linkId", link_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_), param[str | None]("name", name), param[str | None]("href", href)
            ),
            decoder=async_json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=companies_put_company_web_info3631_acf6_error_mapper,
            request_options=request_options,
        )

    async def companies_put_company_a1350_c65(
        self,
        company_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        address: ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None = None,
        billing_address: ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None = None,
        description: str | None = None,
        division: str | None = None,
        fax: str | None = None,
        fax_extension: str | None = None,
        has_divisions: bool | None = None,
        hierarchy_level: int | None = None,
        id_status: str | None = None,
        import_date: RFC3339DateTime | None = None,
        industry: str | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        number_of_employees: int | None = None,
        root_parent_id: str | None = None,
        parent_id: str | None = None,
        phone: str | None = None,
        phone_extension: str | None = None,
        referred_by: str | None = None,
        region: str | None = None,
        revenue: float | None = None,
        shipping_address: ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None = None,
        sic_code: str | None = None,
        territory: str | None = None,
        ticker_symbol: str | None = None,
        toll_free_phone: str | None = None,
        toll_free_extension: str | None = None,
        website: str | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsCompaniesCompany, CompaniesPutCompanyA1350C65ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            id_: The unique identifier (id) for this company.
            name: The company's given name.
            address: The company's business address.
            billing_address: The company's billing address.
            description: A brief written representation or account of this company.
            division: The name of a smaller part of a parent company tasked with overseeing different types of products
                or services than those offered by the parent company.
            fax: The company's fax phone number.
            fax_extension: The company's fax phone number extension.
            has_divisions: This readonly property indicates that this company has divisions.
            hierarchy_level: The positional level of where this company lays within a company hierarchy.
            id_status: The relative social or professional position of an individual within a group or organization.
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            industry: Economic activity concerned with the processing of raw materials and manufacture of goods in
                factories.
            is_private: Indicates elevated security that only the creator/owner has access to this company.
            acl: Access Levels
            number_of_employees: The total number of employees that this company operates with.
            root_parent_id: The unique identifier (id) of the parent company.
            parent_id: The unique identifier (id) of the parent company.
            phone: The company's phone number.
            phone_extension: The company's phone number extension.
            referred_by: Mention or allude to.
            region: A part of a country, of the world, etc., that is different or separate from other parts in some way.
            revenue: The amount of money that this company actually receives during a specific period, including
                discounts and deductions for returned merchandise.
            shipping_address: The company's shipping address.
            sic_code: Standard Industrial Classification (SIC) codes are four-digit numerical codes assigned by the U.S.
                government to business establishments to identify the primary business of the establishment.
            territory: Geographical area.
            ticker_symbol: An arrangement of characters (usually letters) representing a particular security listed on
                an exchange or otherwise traded publicly.
            toll_free_phone: The company's toll free phone number.
            toll_free_extension: The company's toll free phone number.
            website: The company's website.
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
            url_template=self._server.default("/api/companies/{companyId}"),
            path_params=[param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[ActWebApiModelsAddressVariantSuwimi | ActWebApiModelsAddressVariantSuwimiDict | None](
                    "address", address
                ),
                param[ActWebApiModelsAddressVariantWxdvxv | ActWebApiModelsAddressVariantWxdvxvDict | None](
                    "billingAddress", billing_address
                ),
                param[str | None]("description", description),
                param[str | None]("division", division),
                param[str | None]("fax", fax),
                param[str | None]("faxExtension", fax_extension),
                param[bool | None]("hasDivisions", has_divisions),
                param[int | None]("hierarchyLevel", hierarchy_level),
                param[str | None]("idStatus", id_status),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[str | None]("industry", industry),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[int | None]("numberOfEmployees", number_of_employees),
                param[str | None]("rootParentID", root_parent_id),
                param[str | None]("parentID", parent_id),
                param[str | None]("phone", phone),
                param[str | None]("phoneExtension", phone_extension),
                param[str | None]("referredBy", referred_by),
                param[str | None]("region", region),
                param[float | None]("revenue", revenue),
                param[ActWebApiModelsAddressVariantUbgfaa | ActWebApiModelsAddressVariantUbgfaaDict | None](
                    "shippingAddress", shipping_address
                ),
                param[str | None]("sicCode", sic_code),
                param[str | None]("territory", territory),
                param[str | None]("tickerSymbol", ticker_symbol),
                param[str | None]("tollFreePhone", toll_free_phone),
                param[str | None]("tollFreeExtension", toll_free_extension),
                param[str | None]("website", website),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsCompaniesCompany],
            error_mapper=companies_put_company_a1350_c65_error_mapper,
            request_options=request_options,
        )
