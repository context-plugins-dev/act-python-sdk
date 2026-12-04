from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    BaseRawResponse,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    RFC3339DateTime,
    async_json_decoder,
    form_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.opportunities_delete_associated_opportunities_from_company041429_a2_error import (
    OpportunitiesDeleteAssociatedOpportunitiesFromCompany041429A2ErrorBody,
    opportunities_delete_associated_opportunities_from_company041429_a2_error_mapper,
)
from ..errors.opportunities_delete_associated_opportunities_from_company_dbeae28_f_error import (
    OpportunitiesDeleteAssociatedOpportunitiesFromCompanyDbeae28FErrorBody,
    opportunities_delete_associated_opportunities_from_company_dbeae28_f_error_mapper,
)
from ..errors.opportunities_delete_associated_opportunities_from_contact5_c2_f219_c_error import (
    OpportunitiesDeleteAssociatedOpportunitiesFromContact5C2F219CErrorBody,
    opportunities_delete_associated_opportunities_from_contact5_c2_f219_c_error_mapper,
)
from ..errors.opportunities_delete_associated_opportunities_from_contact73_bca205_error import (
    OpportunitiesDeleteAssociatedOpportunitiesFromContact73Bca205ErrorBody,
    opportunities_delete_associated_opportunities_from_contact73_bca205_error_mapper,
)
from ..errors.opportunities_delete_associated_opportunities_from_group83_f48409_error import (
    OpportunitiesDeleteAssociatedOpportunitiesFromGroup83F48409ErrorBody,
    opportunities_delete_associated_opportunities_from_group83_f48409_error_mapper,
)
from ..errors.opportunities_delete_associated_opportunities_from_group_fdc315_ea_error import (
    OpportunitiesDeleteAssociatedOpportunitiesFromGroupFdc315EaErrorBody,
    opportunities_delete_associated_opportunities_from_group_fdc315_ea_error_mapper,
)
from ..errors.opportunities_delete_opportunity_c205_c3_a0_error import (
    OpportunitiesDeleteOpportunityC205C3A0ErrorBody,
    opportunities_delete_opportunity_c205_c3_a0_error_mapper,
)
from ..errors.opportunities_delete_opportunity_process97684_f2_c_error import (
    OpportunitiesDeleteOpportunityProcess97684F2CErrorBody,
    opportunities_delete_opportunity_process97684_f2_c_error_mapper,
)
from ..errors.opportunities_delete_opportunity_product82_b0765_d_error import (
    OpportunitiesDeleteOpportunityProduct82B0765DErrorBody,
    opportunities_delete_opportunity_product82_b0765_d_error_mapper,
)
from ..errors.opportunities_delete_opportunity_stage_fbc359_ae_error import (
    OpportunitiesDeleteOpportunityStageFbc359AeErrorBody,
    opportunities_delete_opportunity_stage_fbc359_ae_error_mapper,
)
from ..errors.opportunities_get_associated_opportunities_from_company_d898_e4_cf_error import (
    OpportunitiesGetAssociatedOpportunitiesFromCompanyD898E4CfErrorBody,
    opportunities_get_associated_opportunities_from_company_d898_e4_cf_error_mapper,
)
from ..errors.opportunities_get_associated_opportunities_from_contact_dfc33_eae_error import (
    OpportunitiesGetAssociatedOpportunitiesFromContactDfc33EaeErrorBody,
    opportunities_get_associated_opportunities_from_contact_dfc33_eae_error_mapper,
)
from ..errors.opportunities_get_associated_opportunities_from_custom_entity_caf7_b8_d5_error import (
    OpportunitiesGetAssociatedOpportunitiesFromCustomEntityCaf7B8D5ErrorBody,
    opportunities_get_associated_opportunities_from_custom_entity_caf7_b8_d5_error_mapper,
)
from ..errors.opportunities_get_associated_opportunities_from_group_fdd26_ab8_error import (
    OpportunitiesGetAssociatedOpportunitiesFromGroupFdd26Ab8ErrorBody,
    opportunities_get_associated_opportunities_from_group_fdd26_ab8_error_mapper,
)
from ..errors.opportunities_get_opportunities_dc941_a41_error import (
    OpportunitiesGetOpportunitiesDc941A41ErrorBody,
    opportunities_get_opportunities_dc941_a41_error_mapper,
)
from ..errors.opportunities_get_opportunity_access_level8_d67555_d_error import (
    OpportunitiesGetOpportunityAccessLevel8D67555DErrorBody,
    opportunities_get_opportunity_access_level8_d67555_d_error_mapper,
)
from ..errors.opportunities_get_opportunity_e0756909_error import (
    OpportunitiesGetOpportunityE0756909ErrorBody,
    opportunities_get_opportunity_e0756909_error_mapper,
)
from ..errors.opportunities_get_opportunity_list_cda0_cd53_error import (
    OpportunitiesGetOpportunityListCda0Cd53ErrorBody,
    opportunities_get_opportunity_list_cda0_cd53_error_mapper,
)
from ..errors.opportunities_get_opportunity_process_d2_caf9_ee_error import (
    OpportunitiesGetOpportunityProcessD2Caf9EeErrorBody,
    opportunities_get_opportunity_process_d2_caf9_ee_error_mapper,
)
from ..errors.opportunities_get_opportunity_processes5865_e751_error import (
    OpportunitiesGetOpportunityProcesses5865E751ErrorBody,
    opportunities_get_opportunity_processes5865_e751_error_mapper,
)
from ..errors.opportunities_get_opportunity_product_b07_eb976_error import (
    OpportunitiesGetOpportunityProductB07Eb976ErrorBody,
    opportunities_get_opportunity_product_b07_eb976_error_mapper,
)
from ..errors.opportunities_get_opportunity_products8_e133_cee_error import (
    OpportunitiesGetOpportunityProducts8E133CeeErrorBody,
    opportunities_get_opportunity_products8_e133_cee_error_mapper,
)
from ..errors.opportunities_get_opportunity_stage_acc53_b3_a_error import (
    OpportunitiesGetOpportunityStageAcc53B3AErrorBody,
    opportunities_get_opportunity_stage_acc53_b3_a_error_mapper,
)
from ..errors.opportunities_get_opportunity_stages6_d9_c2133_error import (
    OpportunitiesGetOpportunityStages6D9C2133ErrorBody,
    opportunities_get_opportunity_stages6_d9_c2133_error_mapper,
)
from ..errors.opportunities_get_opportunity_stages_by_process_b86_a73_fe_error import (
    OpportunitiesGetOpportunityStagesByProcessB86A73FeErrorBody,
    opportunities_get_opportunity_stages_by_process_b86_a73_fe_error_mapper,
)
from ..errors.opportunities_patch_opportunity254_e3997_error import (
    OpportunitiesPatchOpportunity254E3997ErrorBody,
    opportunities_patch_opportunity254_e3997_error_mapper,
)
from ..errors.opportunities_patch_opportunity_process06_a5_ec19_error import (
    OpportunitiesPatchOpportunityProcess06A5Ec19ErrorBody,
    opportunities_patch_opportunity_process06_a5_ec19_error_mapper,
)
from ..errors.opportunities_patch_opportunity_product647_e55_bb_error import (
    OpportunitiesPatchOpportunityProduct647E55BbErrorBody,
    opportunities_patch_opportunity_product647_e55_bb_error_mapper,
)
from ..errors.opportunities_patch_opportunity_stage33_fd1_f55_error import (
    OpportunitiesPatchOpportunityStage33Fd1F55ErrorBody,
    opportunities_patch_opportunity_stage33_fd1_f55_error_mapper,
)
from ..errors.opportunities_post_opportunity_a5_efcd6_e_error import (
    OpportunitiesPostOpportunityA5Efcd6EErrorBody,
    opportunities_post_opportunity_a5_efcd6_e_error_mapper,
)
from ..errors.opportunities_post_opportunity_process4_f592_a0_c_error import (
    OpportunitiesPostOpportunityProcess4F592A0CErrorBody,
    opportunities_post_opportunity_process4_f592_a0_c_error_mapper,
)
from ..errors.opportunities_post_opportunity_product128_dc173_error import (
    OpportunitiesPostOpportunityProduct128Dc173ErrorBody,
    opportunities_post_opportunity_product128_dc173_error_mapper,
)
from ..errors.opportunities_post_opportunity_stage_b14_f6438_error import (
    OpportunitiesPostOpportunityStageB14F6438ErrorBody,
    opportunities_post_opportunity_stage_b14_f6438_error_mapper,
)
from ..errors.opportunities_put_associated_opportunities_to_company9_e6_c3979_error import (
    OpportunitiesPutAssociatedOpportunitiesToCompany9E6C3979ErrorBody,
    opportunities_put_associated_opportunities_to_company9_e6_c3979_error_mapper,
)
from ..errors.opportunities_put_associated_opportunities_to_company_b42852_b2_error import (
    OpportunitiesPutAssociatedOpportunitiesToCompanyB42852B2ErrorBody,
    opportunities_put_associated_opportunities_to_company_b42852_b2_error_mapper,
)
from ..errors.opportunities_put_associated_opportunities_to_contact11_f1253_c_error import (
    OpportunitiesPutAssociatedOpportunitiesToContact11F1253CErrorBody,
    opportunities_put_associated_opportunities_to_contact11_f1253_c_error_mapper,
)
from ..errors.opportunities_put_associated_opportunities_to_contact_a692_e128_error import (
    OpportunitiesPutAssociatedOpportunitiesToContactA692E128ErrorBody,
    opportunities_put_associated_opportunities_to_contact_a692_e128_error_mapper,
)
from ..errors.opportunities_put_associated_opportunities_to_group1_af6_f015_error import (
    OpportunitiesPutAssociatedOpportunitiesToGroup1Af6F015ErrorBody,
    opportunities_put_associated_opportunities_to_group1_af6_f015_error_mapper,
)
from ..errors.opportunities_put_associated_opportunities_to_group5_bc8251_d_error import (
    OpportunitiesPutAssociatedOpportunitiesToGroup5Bc8251DErrorBody,
    opportunities_put_associated_opportunities_to_group5_bc8251_d_error_mapper,
)
from ..errors.opportunities_put_opportunity_a7_a0_ec30_error import (
    OpportunitiesPutOpportunityA7A0Ec30ErrorBody,
    opportunities_put_opportunity_a7_a0_ec30_error_mapper,
)
from ..errors.opportunities_put_opportunity_accessors9206_d7_e6_error import (
    OpportunitiesPutOpportunityAccessors9206D7E6ErrorBody,
    opportunities_put_opportunity_accessors9206_d7_e6_error_mapper,
)
from ..errors.opportunities_put_opportunity_process2391_cbff_error import (
    OpportunitiesPutOpportunityProcess2391CbffErrorBody,
    opportunities_put_opportunity_process2391_cbff_error_mapper,
)
from ..errors.opportunities_put_opportunity_product9_e7_ea7_c6_error import (
    OpportunitiesPutOpportunityProduct9E7Ea7C6ErrorBody,
    opportunities_put_opportunity_product9_e7_ea7_c6_error_mapper,
)
from ..errors.opportunities_put_opportunity_stage_c1_a3196_d_error import (
    OpportunitiesPutOpportunityStageC1A3196DErrorBody,
    opportunities_put_opportunity_stage_c1_a3196_d_error_mapper,
)
from ..models.act_web_api_models_companies_embedded_company import (
    ActWebApiModelsCompaniesEmbeddedCompany,
    ActWebApiModelsCompaniesEmbeddedCompanyDict,
)
from ..models.act_web_api_models_contacts_access_level import ActWebApiModelsContactsAccessLevel
from ..models.act_web_api_models_contacts_embedded_contact import (
    ActWebApiModelsContactsEmbeddedContact,
    ActWebApiModelsContactsEmbeddedContactDict,
)
from ..models.act_web_api_models_groups_embedded_group import (
    ActWebApiModelsGroupsEmbeddedGroup,
    ActWebApiModelsGroupsEmbeddedGroupDict,
)
from ..models.act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api import (
    ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi,
)
from ..models.act_web_api_models_opportunities_opportunity_product import ActWebApiModelsOpportunitiesOpportunityProduct
from ..models.act_web_api_models_opportunities_process_act_web_api_opportunities_api import (
    ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi,
)
from ..models.act_web_api_models_opportunities_process_request import ActWebApiModelsOpportunitiesProcessRequest
from ..models.act_web_api_models_opportunities_process_variant_aziqqt import (
    ActWebApiModelsOpportunitiesProcessVariantAziqqt,
    ActWebApiModelsOpportunitiesProcessVariantAziqqtDict,
)
from ..models.act_web_api_models_opportunities_stage_act_web_api_opportunities_api import (
    ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi,
    ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict,
)
from ..models.act_web_api_models_opportunities_stage_info import (
    ActWebApiModelsOpportunitiesStageInfo,
    ActWebApiModelsOpportunitiesStageInfoDict,
)
from ..models.act_web_api_models_opportunities_stage_variant_vthvwc import (
    ActWebApiModelsOpportunitiesStageVariantVthvwc,
    ActWebApiModelsOpportunitiesStageVariantVthvwcDict,
)
from ..models.act_web_api_models_users_accessor import ActWebApiModelsUsersAccessor, ActWebApiModelsUsersAccessorDict
from ..models.enums.phone_format import PhoneFormatOrStr
from ..models.enums.status_act_web_api_groups_api import StatusActWebApiGroupsApiOrStr
from ..models.enums.status_open import StatusOpenOrStr
from ..models.enums.status_variant_hzilgy import StatusVariantHzilgyOrStr
from ..models.enums.type import TypeOrStr
from ..server.server import Server


class Opportunities:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = OpportunitiesWithRawResponse(client, server)

    def opportunities_delete_associated_opportunities_from_company_041429_a2(
        self,
        company_id: str,
        *,
        opportunities: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            opportunities: List of opportunity identifiers.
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
            self._with_raw_response.opportunities_delete_associated_opportunities_from_company_041429_a2(
                company_id, opportunities=opportunities, request_options=request_options
            ),
        )

    def opportunities_delete_associated_opportunities_from_company_dbeae28_f(
        self, company_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            self._with_raw_response.opportunities_delete_associated_opportunities_from_company_dbeae28_f(
                company_id, opportunity_id, request_options=request_options
            ),
        )

    def opportunities_delete_associated_opportunities_from_contact_5_c2_f219_c(
        self, contact_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            self._with_raw_response.opportunities_delete_associated_opportunities_from_contact_5_c2_f219_c(
                contact_id, opportunity_id, request_options=request_options
            ),
        )

    def opportunities_delete_associated_opportunities_from_contact_73_bca205(
        self,
        contact_id: str,
        *,
        opportunities: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            opportunities: List of opportunity identifiers.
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
            self._with_raw_response.opportunities_delete_associated_opportunities_from_contact_73_bca205(
                contact_id, opportunities=opportunities, request_options=request_options
            ),
        )

    def opportunities_delete_associated_opportunities_from_group_83_f48409(
        self,
        group_id: str,
        *,
        opportunities: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            opportunities: List of opportunity identifiers.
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
            self._with_raw_response.opportunities_delete_associated_opportunities_from_group_83_f48409(
                group_id, opportunities=opportunities, request_options=request_options
            ),
        )

    def opportunities_delete_associated_opportunities_from_group_fdc315_ea(
        self, group_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            self._with_raw_response.opportunities_delete_associated_opportunities_from_group_fdc315_ea(
                group_id, opportunity_id, request_options=request_options
            ),
        )

    def opportunities_delete_opportunity_process_97684_f2_c(
        self, process_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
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
            self._with_raw_response.opportunities_delete_opportunity_process_97684_f2_c(
                process_id, request_options=request_options
            ),
        )

    def opportunities_delete_opportunity_product_82_b0765_d(
        self, opportunity_id: str, product_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            product_id: The unique identifier (id) for a given product that is associated with a opportunity.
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
            self._with_raw_response.opportunities_delete_opportunity_product_82_b0765_d(
                opportunity_id, product_id, request_options=request_options
            ),
        )

    def opportunities_delete_opportunity_stage_fbc359_ae(
        self, stage_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            stage_id: The unique identifier (id) for a given stage.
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
            self._with_raw_response.opportunities_delete_opportunity_stage_fbc359_ae(
                stage_id, request_options=request_options
            ),
        )

    def opportunities_delete_opportunity_c205_c3_a0(
        self, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            self._with_raw_response.opportunities_delete_opportunity_c205_c3_a0(
                opportunity_id, request_options=request_options
            ),
        )

    def opportunities_get_associated_opportunities_from_company_d898_e4_cf(
        self, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.opportunities_get_associated_opportunities_from_company_d898_e4_cf(
                company_id, request_options=request_options
            ),
        )

    def opportunities_get_associated_opportunities_from_contact_dfc33_eae(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.opportunities_get_associated_opportunities_from_contact_dfc33_eae(
                contact_id, request_options=request_options
            ),
        )

    def opportunities_get_associated_opportunities_from_custom_entity_caf7_b8_d5(
        self, entity_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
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
            self._with_raw_response.opportunities_get_associated_opportunities_from_custom_entity_caf7_b8_d5(
                entity_name, id_, request_options=request_options
            ),
        )

    def opportunities_get_associated_opportunities_from_group_fdd26_ab8(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.opportunities_get_associated_opportunities_from_group_fdd26_ab8(
                group_id, request_options=request_options
            ),
        )

    def opportunities_get_lookup_bee648_b9(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.opportunities_get_lookup_bee648_b9(request_options=request_options))

    def opportunities_get_opportunities_dc941_a41(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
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
            self._with_raw_response.opportunities_get_opportunities_dc941_a41(request_options=request_options)
        )

    def opportunities_get_opportunity_access_level_8_d67555_d(
        self, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier for the opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.opportunities_get_opportunity_access_level_8_d67555_d(
                opportunity_id, request_options=request_options
            ),
        )

    def opportunities_get_opportunity_list_cda0_cd53(
        self, ids: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``GET`` request.

        Args:
            ids: An array of unique identifier (id) for a given tasks.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.opportunities_get_opportunity_list_cda0_cd53(ids, request_options=request_options)
        )

    def opportunities_get_opportunity_process_d2_caf9_ee(
        self, process_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi:
        """Send a ``GET`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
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
            self._with_raw_response.opportunities_get_opportunity_process_d2_caf9_ee(
                process_id, request_options=request_options
            ),
        )

    def opportunities_get_opportunity_processes_5865_e751(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi]:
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
            self._with_raw_response.opportunities_get_opportunity_processes_5865_e751(request_options=request_options)
        )

    def opportunities_get_opportunity_product_b07_eb976(
        self, opportunity_id: str, product_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsOpportunitiesOpportunityProduct:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            product_id: The unique identifier (id) for a given opportunity product.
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
            self._with_raw_response.opportunities_get_opportunity_product_b07_eb976(
                opportunity_id, product_id, request_options=request_options
            ),
        )

    def opportunities_get_opportunity_products_8_e133_cee(
        self, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityProduct]:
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
            self._with_raw_response.opportunities_get_opportunity_products_8_e133_cee(
                opportunity_id, request_options=request_options
            ),
        )

    def opportunities_get_opportunity_stage_acc53_b3_a(
        self, stage_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi:
        """Send a ``GET`` request.

        Args:
            stage_id: The unique identifier (id) for a given stage.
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
            self._with_raw_response.opportunities_get_opportunity_stage_acc53_b3_a(
                stage_id, request_options=request_options
            ),
        )

    def opportunities_get_opportunity_stages_by_process_b86_a73_fe(
        self, process_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi]:
        """Send a ``GET`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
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
            self._with_raw_response.opportunities_get_opportunity_stages_by_process_b86_a73_fe(
                process_id, request_options=request_options
            ),
        )

    def opportunities_get_opportunity_stages_6_d9_c2133(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi]:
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
            self._with_raw_response.opportunities_get_opportunity_stages_6_d9_c2133(request_options=request_options)
        )

    def opportunities_get_opportunity_e0756909(
        self, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi:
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
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.opportunities_get_opportunity_e0756909(
                opportunity_id, request_options=request_options
            ),
        )

    def opportunities_patch_opportunity_process_06_a5_ec19(
        self,
        process_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        status: StatusActWebApiGroupsApiOrStr | None = None,
        stages_count: int | None = None,
        stages: (
            list[
                (
                    ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi
                    | ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict
                )
            ]
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi:
        """Send a ``PATCH`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            id_: Gets the unique identifier of the process.
            name: The name of the process.
            description: The description of the process.
            status: The description of the process.
            stages_count: Count of stages of current process
            stages: Customized stages for the new process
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
            self._with_raw_response.opportunities_patch_opportunity_process_06_a5_ec19(
                process_id,
                id_=id_,
                name=name,
                description=description,
                status=status,
                stages_count=stages_count,
                stages=stages,
                request_options=request_options,
            ),
        )

    def opportunities_patch_opportunity_product_647_e55_bb(
        self,
        opportunity_id_template: str,
        product_id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        discount: float | None = None,
        discount_price: float | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        opportunity_id: str | None = None,
        price: float | None = None,
        product_id: str | None = None,
        quantity: float | None = None,
        type_: str | None = None,
        total: float | None = None,
        is_quickbooks_product: bool | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesOpportunityProduct:
        """Send a ``PATCH`` request.

        Args:
            opportunity_id_template: The unique identifier (id) for a given opportunity.
            product_id_template: The unique identifier (id) for a given opportunity product.
            id_: A unique identifier (id) for a given opportunity product.
            name: The name of the opportunity product.
            cost: The cost of the opportunity product.
            create_date: The date that the opportunity product was created.
            discount: The opportunity product's discounted percentage (ignore on updates).
            discount_price: The discounted price of the opportunity product.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            opportunity_id: A unique identifier (id) for a given opportunity.
            price: The price of the opportunity product.
            product_id: A unique identifier (id) for a given product.
            quantity: The quantity of opportunity products.
            type_: The quantity of opportunity products.
            total: The total pricie of the opportunity product (adjusted price * quantity).
            is_quickbooks_product: Define is product linked with Quickbooks Product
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
            self._with_raw_response.opportunities_patch_opportunity_product_647_e55_bb(
                opportunity_id_template,
                product_id_template,
                id_=id_,
                name=name,
                cost=cost,
                create_date=create_date,
                discount=discount,
                discount_price=discount_price,
                edit_date=edit_date,
                item_number=item_number,
                opportunity_id=opportunity_id,
                price=price,
                product_id=product_id,
                quantity=quantity,
                type_=type_,
                total=total,
                is_quickbooks_product=is_quickbooks_product,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    def opportunities_patch_opportunity_stage_33_fd1_f55(
        self,
        stage_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        probability: int | None = None,
        number: int | None = None,
        process: (
            ActWebApiModelsOpportunitiesProcessVariantAziqqt
            | ActWebApiModelsOpportunitiesProcessVariantAziqqtDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi:
        """Send a ``PATCH`` request.

        Args:
            stage_id: The unique identifier (id) for a given stage.
            id_: Gets the unique identifier of the stage.
            name: Gets/Sets the name of the stage.
            description: Gets/Sets the description of the stage.
            probability: Gets/Sets the probability of the stage.
            number: The order of the stage progresses throw the process lifecycle.
            process: Represents the current process for a given opportunity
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
            self._with_raw_response.opportunities_patch_opportunity_stage_33_fd1_f55(
                stage_id,
                id_=id_,
                name=name,
                description=description,
                probability=probability,
                number=number,
                process=process,
                request_options=request_options,
            ),
        )

    def opportunities_patch_opportunity_254_e3997(
        self,
        opportunity_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        actual_close_date: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        competitor: str | None = None,
        contact_names: str | None = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        creator: str | None = None,
        days_open: int | None = None,
        days_in_stage: int | None = None,
        estimated_close_date: RFC3339DateTime | None = None,
        stage_start_date: RFC3339DateTime | None = None,
        gross_margin: float | None = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        open_date: RFC3339DateTime | None = None,
        probability: int | None = None,
        product_total: float | None = None,
        product: str | None = None,
        reason: str | None = None,
        source: str | None = None,
        source_id: str | None = None,
        stage: (
            ActWebApiModelsOpportunitiesStageVariantVthvwc | ActWebApiModelsOpportunitiesStageVariantVthvwcDict | None
        ) = None,
        status: StatusOpenOrStr | None = None,
        status_name: str | None = None,
        import_date: RFC3339DateTime | None = None,
        total_per_company: float | None = None,
        total_per_contact: float | None = None,
        total_per_group: float | None = None,
        weighted_total: float | None = None,
        quickbooks_invoice_id: str | None = None,
        related_entities_resolver: bool | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi:
        """Send a ``PATCH`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            id_: A unique identifier that represents a potential piece of business.
            name: The name of an opportunity.
            actual_close_date: The date that the opportunity as closed.
            companies: List of companies that are associated to this opportunity entity.
            competitor: Gets the name of the competitor for this opportunity.
            contact_names: The names of the contacts associated with this opportunity.
            contacts: List of contacts that are associated to this opportunity entity.
            creator: The name of the creator of this opportunity.
            days_open: The number of days this opportunity has been opened.
            days_in_stage: the number of days this opportunity has been in a given stage.
            estimated_close_date: The date the opportunity is expected to be closed.
            stage_start_date: The date the opportunity stage started.
            gross_margin: Represents the net sales less the cost of goods and services sold.
            groups: List of groups that are associated to this opportunity entity.
            is_private: Indicates whether this opportunity is private
            acl: Access Levels
            open_date: The date the opportunity was opened.
            probability: The likelihood this opportunity will will be won by the close date.
            product_total: The total cost of the product or services.
            product: Comma-delimited list of product names.
            reason: Describes why the opportunity status changed.
            source: Describes the source of the opportunity.
            source_id: The external source id for the opportunity
            stage: The stage of the opportunity.
            status: This gets/sets the opportunity status (0 = Open, 1 = Won, 2 = Lost, or 3 = inactive).
            status_name: This displays the opportunity status name (Open, Won, Lost, or inactive).
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            total_per_company: The average total per associated company.
            total_per_contact: The average total per associated contact.
            total_per_group: The average total per associated group.
            weighted_total: The weight of the product.
            quickbooks_invoice_id: Quickbooks external Id to match record with quickbooks contact
            related_entities_resolver: If true: prevents related entities from serializing.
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
            self._with_raw_response.opportunities_patch_opportunity_254_e3997(
                opportunity_id,
                id_=id_,
                name=name,
                actual_close_date=actual_close_date,
                companies=companies,
                competitor=competitor,
                contact_names=contact_names,
                contacts=contacts,
                creator=creator,
                days_open=days_open,
                days_in_stage=days_in_stage,
                estimated_close_date=estimated_close_date,
                stage_start_date=stage_start_date,
                gross_margin=gross_margin,
                groups=groups,
                is_private=is_private,
                acl=acl,
                open_date=open_date,
                probability=probability,
                product_total=product_total,
                product=product,
                reason=reason,
                source=source,
                source_id=source_id,
                stage=stage,
                status=status,
                status_name=status_name,
                import_date=import_date,
                total_per_company=total_per_company,
                total_per_contact=total_per_contact,
                total_per_group=total_per_group,
                weighted_total=weighted_total,
                quickbooks_invoice_id=quickbooks_invoice_id,
                related_entities_resolver=related_entities_resolver,
                record_manager_id=record_manager_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    def opportunities_post_opportunity_process_4_f592_a0_c(
        self,
        *,
        name: str | None = None,
        status: StatusVariantHzilgyOrStr | None = None,
        description: str | None = None,
        stages: list[ActWebApiModelsOpportunitiesStageInfo | ActWebApiModelsOpportunitiesStageInfoDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesProcessRequest:
        """Send a ``POST`` request.

        Args:
            name: The name of the process.
            status: Value sent with the request.
            description: The description of the process.
            stages: Customized stages for the new process.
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
            self._with_raw_response.opportunities_post_opportunity_process_4_f592_a0_c(
                name=name, status=status, description=description, stages=stages, request_options=request_options
            ),
        )

    def opportunities_post_opportunity_product_128_dc173(
        self,
        opportunity_id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        discount: float | None = None,
        discount_price: float | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        opportunity_id: str | None = None,
        price: float | None = None,
        product_id: str | None = None,
        quantity: float | None = None,
        type_: str | None = None,
        total: float | None = None,
        is_quickbooks_product: bool | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesOpportunityProduct:
        """Send a ``POST`` request.

        Args:
            opportunity_id_template: The unique identifier (id) for a given opportunity.
            id_: A unique identifier (id) for a given opportunity product.
            name: The name of the opportunity product.
            cost: The cost of the opportunity product.
            create_date: The date that the opportunity product was created.
            discount: The opportunity product's discounted percentage (ignore on updates).
            discount_price: The discounted price of the opportunity product.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            opportunity_id: A unique identifier (id) for a given opportunity.
            price: The price of the opportunity product.
            product_id: A unique identifier (id) for a given product.
            quantity: The quantity of opportunity products.
            type_: The quantity of opportunity products.
            total: The total pricie of the opportunity product (adjusted price * quantity).
            is_quickbooks_product: Define is product linked with Quickbooks Product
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
            self._with_raw_response.opportunities_post_opportunity_product_128_dc173(
                opportunity_id_template,
                id_=id_,
                name=name,
                cost=cost,
                create_date=create_date,
                discount=discount,
                discount_price=discount_price,
                edit_date=edit_date,
                item_number=item_number,
                opportunity_id=opportunity_id,
                price=price,
                product_id=product_id,
                quantity=quantity,
                type_=type_,
                total=total,
                is_quickbooks_product=is_quickbooks_product,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    def opportunities_post_opportunity_stage_b14_f6438(
        self,
        process_id: str,
        *,
        name: str | None = None,
        description: str | None = None,
        probability: int | None = None,
        number: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi:
        """Send a ``POST`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            name: The name of the stage.
            description: The description of the stage.
            probability: The probability of the stage.
            number: The order of the stage progresses throw the process lifecycle.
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
            self._with_raw_response.opportunities_post_opportunity_stage_b14_f6438(
                process_id,
                name=name,
                description=description,
                probability=probability,
                number=number,
                request_options=request_options,
            ),
        )

    def opportunities_post_opportunity_a5_efcd6_e(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        actual_close_date: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        competitor: str | None = None,
        contact_names: str | None = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        creator: str | None = None,
        days_open: int | None = None,
        days_in_stage: int | None = None,
        estimated_close_date: RFC3339DateTime | None = None,
        stage_start_date: RFC3339DateTime | None = None,
        gross_margin: float | None = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        open_date: RFC3339DateTime | None = None,
        probability: int | None = None,
        product_total: float | None = None,
        product: str | None = None,
        reason: str | None = None,
        source: str | None = None,
        source_id: str | None = None,
        stage: (
            ActWebApiModelsOpportunitiesStageVariantVthvwc | ActWebApiModelsOpportunitiesStageVariantVthvwcDict | None
        ) = None,
        status: StatusOpenOrStr | None = None,
        status_name: str | None = None,
        import_date: RFC3339DateTime | None = None,
        total_per_company: float | None = None,
        total_per_contact: float | None = None,
        total_per_group: float | None = None,
        weighted_total: float | None = None,
        quickbooks_invoice_id: str | None = None,
        related_entities_resolver: bool | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi:
        """Send a ``POST`` request.

        Args:
            id_: A unique identifier that represents a potential piece of business.
            name: The name of an opportunity.
            actual_close_date: The date that the opportunity as closed.
            companies: List of companies that are associated to this opportunity entity.
            competitor: Gets the name of the competitor for this opportunity.
            contact_names: The names of the contacts associated with this opportunity.
            contacts: List of contacts that are associated to this opportunity entity.
            creator: The name of the creator of this opportunity.
            days_open: The number of days this opportunity has been opened.
            days_in_stage: the number of days this opportunity has been in a given stage.
            estimated_close_date: The date the opportunity is expected to be closed.
            stage_start_date: The date the opportunity stage started.
            gross_margin: Represents the net sales less the cost of goods and services sold.
            groups: List of groups that are associated to this opportunity entity.
            is_private: Indicates whether this opportunity is private
            acl: Access Levels
            open_date: The date the opportunity was opened.
            probability: The likelihood this opportunity will will be won by the close date.
            product_total: The total cost of the product or services.
            product: Comma-delimited list of product names.
            reason: Describes why the opportunity status changed.
            source: Describes the source of the opportunity.
            source_id: The external source id for the opportunity
            stage: The stage of the opportunity.
            status: This gets/sets the opportunity status (0 = Open, 1 = Won, 2 = Lost, or 3 = inactive).
            status_name: This displays the opportunity status name (Open, Won, Lost, or inactive).
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            total_per_company: The average total per associated company.
            total_per_contact: The average total per associated contact.
            total_per_group: The average total per associated group.
            weighted_total: The weight of the product.
            quickbooks_invoice_id: Quickbooks external Id to match record with quickbooks contact
            related_entities_resolver: If true: prevents related entities from serializing.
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
            self._with_raw_response.opportunities_post_opportunity_a5_efcd6_e(
                id_=id_,
                name=name,
                actual_close_date=actual_close_date,
                companies=companies,
                competitor=competitor,
                contact_names=contact_names,
                contacts=contacts,
                creator=creator,
                days_open=days_open,
                days_in_stage=days_in_stage,
                estimated_close_date=estimated_close_date,
                stage_start_date=stage_start_date,
                gross_margin=gross_margin,
                groups=groups,
                is_private=is_private,
                acl=acl,
                open_date=open_date,
                probability=probability,
                product_total=product_total,
                product=product,
                reason=reason,
                source=source,
                source_id=source_id,
                stage=stage,
                status=status,
                status_name=status_name,
                import_date=import_date,
                total_per_company=total_per_company,
                total_per_contact=total_per_contact,
                total_per_group=total_per_group,
                weighted_total=weighted_total,
                quickbooks_invoice_id=quickbooks_invoice_id,
                related_entities_resolver=related_entities_resolver,
                record_manager_id=record_manager_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    def opportunities_put_associated_opportunities_to_company_9_e6_c3979(
        self,
        company_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        opportunities: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            phone_format: Phone formats: None: APC Local Format, E164: Internation Format
            opportunities: List of opportunity identifiers.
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
            self._with_raw_response.opportunities_put_associated_opportunities_to_company_9_e6_c3979(
                company_id, phone_format=phone_format, opportunities=opportunities, request_options=request_options
            ),
        )

    def opportunities_put_associated_opportunities_to_company_b42852_b2(
        self, company_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            self._with_raw_response.opportunities_put_associated_opportunities_to_company_b42852_b2(
                company_id, opportunity_id, request_options=request_options
            ),
        )

    def opportunities_put_associated_opportunities_to_contact_11_f1253_c(
        self, contact_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            self._with_raw_response.opportunities_put_associated_opportunities_to_contact_11_f1253_c(
                contact_id, opportunity_id, request_options=request_options
            ),
        )

    def opportunities_put_associated_opportunities_to_contact_a692_e128(
        self,
        contact_id: str,
        *,
        opportunities: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            opportunities: List of opportunity identifiers.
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
            self._with_raw_response.opportunities_put_associated_opportunities_to_contact_a692_e128(
                contact_id, opportunities=opportunities, request_options=request_options
            ),
        )

    def opportunities_put_associated_opportunities_to_group_1_af6_f015(
        self,
        group_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        opportunities: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            phone_format: Value sent with the request.
            opportunities: List of opportunity identifiers.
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
            self._with_raw_response.opportunities_put_associated_opportunities_to_group_1_af6_f015(
                group_id, phone_format=phone_format, opportunities=opportunities, request_options=request_options
            ),
        )

    def opportunities_put_associated_opportunities_to_group_5_bc8251_d(
        self, group_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            self._with_raw_response.opportunities_put_associated_opportunities_to_group_5_bc8251_d(
                group_id, opportunity_id, request_options=request_options
            ),
        )

    def opportunities_put_opportunity_accessors_9206_d7_e6(
        self,
        opportunity_id: str,
        *,
        type_: TypeOrStr | None = None,
        accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            self._with_raw_response.opportunities_put_opportunity_accessors_9206_d7_e6(
                opportunity_id, type_=type_, accessors=accessors, request_options=request_options
            ),
        )

    def opportunities_put_opportunity_process_2391_cbff(
        self,
        process_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        status: StatusActWebApiGroupsApiOrStr | None = None,
        stages_count: int | None = None,
        stages: (
            list[
                (
                    ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi
                    | ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict
                )
            ]
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi:
        """Send a ``PUT`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            id_: Gets the unique identifier of the process.
            name: The name of the process.
            description: The description of the process.
            status: The description of the process.
            stages_count: Count of stages of current process
            stages: Customized stages for the new process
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
            self._with_raw_response.opportunities_put_opportunity_process_2391_cbff(
                process_id,
                id_=id_,
                name=name,
                description=description,
                status=status,
                stages_count=stages_count,
                stages=stages,
                request_options=request_options,
            ),
        )

    def opportunities_put_opportunity_product_9_e7_ea7_c6(
        self,
        opportunity_id_template: str,
        product_id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        discount: float | None = None,
        discount_price: float | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        opportunity_id: str | None = None,
        price: float | None = None,
        product_id: str | None = None,
        quantity: float | None = None,
        type_: str | None = None,
        total: float | None = None,
        is_quickbooks_product: bool | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesOpportunityProduct:
        """Send a ``PUT`` request.

        Args:
            opportunity_id_template: The unique identifier (id) for a given opportunity.
            product_id_template: The unique identifier (id) for a given opportunity product.
            id_: A unique identifier (id) for a given opportunity product.
            name: The name of the opportunity product.
            cost: The cost of the opportunity product.
            create_date: The date that the opportunity product was created.
            discount: The opportunity product's discounted percentage (ignore on updates).
            discount_price: The discounted price of the opportunity product.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            opportunity_id: A unique identifier (id) for a given opportunity.
            price: The price of the opportunity product.
            product_id: A unique identifier (id) for a given product.
            quantity: The quantity of opportunity products.
            type_: The quantity of opportunity products.
            total: The total pricie of the opportunity product (adjusted price * quantity).
            is_quickbooks_product: Define is product linked with Quickbooks Product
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
            self._with_raw_response.opportunities_put_opportunity_product_9_e7_ea7_c6(
                opportunity_id_template,
                product_id_template,
                id_=id_,
                name=name,
                cost=cost,
                create_date=create_date,
                discount=discount,
                discount_price=discount_price,
                edit_date=edit_date,
                item_number=item_number,
                opportunity_id=opportunity_id,
                price=price,
                product_id=product_id,
                quantity=quantity,
                type_=type_,
                total=total,
                is_quickbooks_product=is_quickbooks_product,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    def opportunities_put_opportunity_stage_c1_a3196_d(
        self,
        stage_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        probability: int | None = None,
        number: int | None = None,
        process: (
            ActWebApiModelsOpportunitiesProcessVariantAziqqt
            | ActWebApiModelsOpportunitiesProcessVariantAziqqtDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi:
        """Send a ``PUT`` request.

        Args:
            stage_id: The unique identifier (id) for a given process.
            id_: Gets the unique identifier of the stage.
            name: Gets/Sets the name of the stage.
            description: Gets/Sets the description of the stage.
            probability: Gets/Sets the probability of the stage.
            number: The order of the stage progresses throw the process lifecycle.
            process: Represents the current process for a given opportunity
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
            self._with_raw_response.opportunities_put_opportunity_stage_c1_a3196_d(
                stage_id,
                id_=id_,
                name=name,
                description=description,
                probability=probability,
                number=number,
                process=process,
                request_options=request_options,
            ),
        )

    def opportunities_put_opportunity_a7_a0_ec30(
        self,
        opportunity_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        actual_close_date: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        competitor: str | None = None,
        contact_names: str | None = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        creator: str | None = None,
        days_open: int | None = None,
        days_in_stage: int | None = None,
        estimated_close_date: RFC3339DateTime | None = None,
        stage_start_date: RFC3339DateTime | None = None,
        gross_margin: float | None = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        open_date: RFC3339DateTime | None = None,
        probability: int | None = None,
        product_total: float | None = None,
        product: str | None = None,
        reason: str | None = None,
        source: str | None = None,
        source_id: str | None = None,
        stage: (
            ActWebApiModelsOpportunitiesStageVariantVthvwc | ActWebApiModelsOpportunitiesStageVariantVthvwcDict | None
        ) = None,
        status: StatusOpenOrStr | None = None,
        status_name: str | None = None,
        import_date: RFC3339DateTime | None = None,
        total_per_company: float | None = None,
        total_per_contact: float | None = None,
        total_per_group: float | None = None,
        weighted_total: float | None = None,
        quickbooks_invoice_id: str | None = None,
        related_entities_resolver: bool | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            id_: A unique identifier that represents a potential piece of business.
            name: The name of an opportunity.
            actual_close_date: The date that the opportunity as closed.
            companies: List of companies that are associated to this opportunity entity.
            competitor: Gets the name of the competitor for this opportunity.
            contact_names: The names of the contacts associated with this opportunity.
            contacts: List of contacts that are associated to this opportunity entity.
            creator: The name of the creator of this opportunity.
            days_open: The number of days this opportunity has been opened.
            days_in_stage: the number of days this opportunity has been in a given stage.
            estimated_close_date: The date the opportunity is expected to be closed.
            stage_start_date: The date the opportunity stage started.
            gross_margin: Represents the net sales less the cost of goods and services sold.
            groups: List of groups that are associated to this opportunity entity.
            is_private: Indicates whether this opportunity is private
            acl: Access Levels
            open_date: The date the opportunity was opened.
            probability: The likelihood this opportunity will will be won by the close date.
            product_total: The total cost of the product or services.
            product: Comma-delimited list of product names.
            reason: Describes why the opportunity status changed.
            source: Describes the source of the opportunity.
            source_id: The external source id for the opportunity
            stage: The stage of the opportunity.
            status: This gets/sets the opportunity status (0 = Open, 1 = Won, 2 = Lost, or 3 = inactive).
            status_name: This displays the opportunity status name (Open, Won, Lost, or inactive).
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            total_per_company: The average total per associated company.
            total_per_contact: The average total per associated contact.
            total_per_group: The average total per associated group.
            weighted_total: The weight of the product.
            quickbooks_invoice_id: Quickbooks external Id to match record with quickbooks contact
            related_entities_resolver: If true: prevents related entities from serializing.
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
            self._with_raw_response.opportunities_put_opportunity_a7_a0_ec30(
                opportunity_id,
                id_=id_,
                name=name,
                actual_close_date=actual_close_date,
                companies=companies,
                competitor=competitor,
                contact_names=contact_names,
                contacts=contacts,
                creator=creator,
                days_open=days_open,
                days_in_stage=days_in_stage,
                estimated_close_date=estimated_close_date,
                stage_start_date=stage_start_date,
                gross_margin=gross_margin,
                groups=groups,
                is_private=is_private,
                acl=acl,
                open_date=open_date,
                probability=probability,
                product_total=product_total,
                product=product,
                reason=reason,
                source=source,
                source_id=source_id,
                stage=stage,
                status=status,
                status_name=status_name,
                import_date=import_date,
                total_per_company=total_per_company,
                total_per_contact=total_per_contact,
                total_per_group=total_per_group,
                weighted_total=weighted_total,
                quickbooks_invoice_id=quickbooks_invoice_id,
                related_entities_resolver=related_entities_resolver,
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
    def with_raw_response(self) -> OpportunitiesWithRawResponse:
        return self._with_raw_response


class AsyncOpportunities:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncOpportunitiesWithRawResponse(client, server)

    async def opportunities_delete_associated_opportunities_from_company_041429_a2(
        self,
        company_id: str,
        *,
        opportunities: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            opportunities: List of opportunity identifiers.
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
            await self._with_raw_response.opportunities_delete_associated_opportunities_from_company_041429_a2(
                company_id, opportunities=opportunities, request_options=request_options
            ),
        )

    async def opportunities_delete_associated_opportunities_from_company_dbeae28_f(
        self, company_id: str, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            await self._with_raw_response.opportunities_delete_associated_opportunities_from_company_dbeae28_f(
                company_id, opportunity_id, request_options=request_options
            ),
        )

    async def opportunities_delete_associated_opportunities_from_contact_5_c2_f219_c(
        self, contact_id: str, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            await self._with_raw_response.opportunities_delete_associated_opportunities_from_contact_5_c2_f219_c(
                contact_id, opportunity_id, request_options=request_options
            ),
        )

    async def opportunities_delete_associated_opportunities_from_contact_73_bca205(
        self,
        contact_id: str,
        *,
        opportunities: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            opportunities: List of opportunity identifiers.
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
            await self._with_raw_response.opportunities_delete_associated_opportunities_from_contact_73_bca205(
                contact_id, opportunities=opportunities, request_options=request_options
            ),
        )

    async def opportunities_delete_associated_opportunities_from_group_83_f48409(
        self,
        group_id: str,
        *,
        opportunities: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            opportunities: List of opportunity identifiers.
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
            await self._with_raw_response.opportunities_delete_associated_opportunities_from_group_83_f48409(
                group_id, opportunities=opportunities, request_options=request_options
            ),
        )

    async def opportunities_delete_associated_opportunities_from_group_fdc315_ea(
        self, group_id: str, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            await self._with_raw_response.opportunities_delete_associated_opportunities_from_group_fdc315_ea(
                group_id, opportunity_id, request_options=request_options
            ),
        )

    async def opportunities_delete_opportunity_process_97684_f2_c(
        self, process_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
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
            await self._with_raw_response.opportunities_delete_opportunity_process_97684_f2_c(
                process_id, request_options=request_options
            ),
        )

    async def opportunities_delete_opportunity_product_82_b0765_d(
        self, opportunity_id: str, product_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            product_id: The unique identifier (id) for a given product that is associated with a opportunity.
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
            await self._with_raw_response.opportunities_delete_opportunity_product_82_b0765_d(
                opportunity_id, product_id, request_options=request_options
            ),
        )

    async def opportunities_delete_opportunity_stage_fbc359_ae(
        self, stage_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            stage_id: The unique identifier (id) for a given stage.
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
            await self._with_raw_response.opportunities_delete_opportunity_stage_fbc359_ae(
                stage_id, request_options=request_options
            ),
        )

    async def opportunities_delete_opportunity_c205_c3_a0(
        self, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            await self._with_raw_response.opportunities_delete_opportunity_c205_c3_a0(
                opportunity_id, request_options=request_options
            ),
        )

    async def opportunities_get_associated_opportunities_from_company_d898_e4_cf(
        self, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.opportunities_get_associated_opportunities_from_company_d898_e4_cf(
                company_id, request_options=request_options
            ),
        )

    async def opportunities_get_associated_opportunities_from_contact_dfc33_eae(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.opportunities_get_associated_opportunities_from_contact_dfc33_eae(
                contact_id, request_options=request_options
            ),
        )

    async def opportunities_get_associated_opportunities_from_custom_entity_caf7_b8_d5(
        self, entity_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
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
            await self._with_raw_response.opportunities_get_associated_opportunities_from_custom_entity_caf7_b8_d5(
                entity_name, id_, request_options=request_options
            ),
        )

    async def opportunities_get_associated_opportunities_from_group_fdd26_ab8(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.opportunities_get_associated_opportunities_from_group_fdd26_ab8(
                group_id, request_options=request_options
            ),
        )

    async def opportunities_get_lookup_bee648_b9(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.opportunities_get_lookup_bee648_b9(request_options=request_options))

    async def opportunities_get_opportunities_dc941_a41(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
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
            await self._with_raw_response.opportunities_get_opportunities_dc941_a41(request_options=request_options)
        )

    async def opportunities_get_opportunity_access_level_8_d67555_d(
        self, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier for the opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.opportunities_get_opportunity_access_level_8_d67555_d(
                opportunity_id, request_options=request_options
            ),
        )

    async def opportunities_get_opportunity_list_cda0_cd53(
        self, ids: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``GET`` request.

        Args:
            ids: An array of unique identifier (id) for a given tasks.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.opportunities_get_opportunity_list_cda0_cd53(
                ids, request_options=request_options
            ),
        )

    async def opportunities_get_opportunity_process_d2_caf9_ee(
        self, process_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi:
        """Send a ``GET`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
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
            await self._with_raw_response.opportunities_get_opportunity_process_d2_caf9_ee(
                process_id, request_options=request_options
            ),
        )

    async def opportunities_get_opportunity_processes_5865_e751(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi]:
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
            await self._with_raw_response.opportunities_get_opportunity_processes_5865_e751(
                request_options=request_options
            ),
        )

    async def opportunities_get_opportunity_product_b07_eb976(
        self, opportunity_id: str, product_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsOpportunitiesOpportunityProduct:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            product_id: The unique identifier (id) for a given opportunity product.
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
            await self._with_raw_response.opportunities_get_opportunity_product_b07_eb976(
                opportunity_id, product_id, request_options=request_options
            ),
        )

    async def opportunities_get_opportunity_products_8_e133_cee(
        self, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityProduct]:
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
            await self._with_raw_response.opportunities_get_opportunity_products_8_e133_cee(
                opportunity_id, request_options=request_options
            ),
        )

    async def opportunities_get_opportunity_stage_acc53_b3_a(
        self, stage_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi:
        """Send a ``GET`` request.

        Args:
            stage_id: The unique identifier (id) for a given stage.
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
            await self._with_raw_response.opportunities_get_opportunity_stage_acc53_b3_a(
                stage_id, request_options=request_options
            ),
        )

    async def opportunities_get_opportunity_stages_by_process_b86_a73_fe(
        self, process_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi]:
        """Send a ``GET`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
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
            await self._with_raw_response.opportunities_get_opportunity_stages_by_process_b86_a73_fe(
                process_id, request_options=request_options
            ),
        )

    async def opportunities_get_opportunity_stages_6_d9_c2133(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi]:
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
            await self._with_raw_response.opportunities_get_opportunity_stages_6_d9_c2133(
                request_options=request_options
            ),
        )

    async def opportunities_get_opportunity_e0756909(
        self, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi:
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
                contains the details of how to perform the authentication. NotFound indicates that the requested
                resource does not exist on the server. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.opportunities_get_opportunity_e0756909(
                opportunity_id, request_options=request_options
            ),
        )

    async def opportunities_patch_opportunity_process_06_a5_ec19(
        self,
        process_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        status: StatusActWebApiGroupsApiOrStr | None = None,
        stages_count: int | None = None,
        stages: (
            list[
                (
                    ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi
                    | ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict
                )
            ]
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi:
        """Send a ``PATCH`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            id_: Gets the unique identifier of the process.
            name: The name of the process.
            description: The description of the process.
            status: The description of the process.
            stages_count: Count of stages of current process
            stages: Customized stages for the new process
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
            await self._with_raw_response.opportunities_patch_opportunity_process_06_a5_ec19(
                process_id,
                id_=id_,
                name=name,
                description=description,
                status=status,
                stages_count=stages_count,
                stages=stages,
                request_options=request_options,
            ),
        )

    async def opportunities_patch_opportunity_product_647_e55_bb(
        self,
        opportunity_id_template: str,
        product_id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        discount: float | None = None,
        discount_price: float | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        opportunity_id: str | None = None,
        price: float | None = None,
        product_id: str | None = None,
        quantity: float | None = None,
        type_: str | None = None,
        total: float | None = None,
        is_quickbooks_product: bool | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesOpportunityProduct:
        """Send a ``PATCH`` request.

        Args:
            opportunity_id_template: The unique identifier (id) for a given opportunity.
            product_id_template: The unique identifier (id) for a given opportunity product.
            id_: A unique identifier (id) for a given opportunity product.
            name: The name of the opportunity product.
            cost: The cost of the opportunity product.
            create_date: The date that the opportunity product was created.
            discount: The opportunity product's discounted percentage (ignore on updates).
            discount_price: The discounted price of the opportunity product.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            opportunity_id: A unique identifier (id) for a given opportunity.
            price: The price of the opportunity product.
            product_id: A unique identifier (id) for a given product.
            quantity: The quantity of opportunity products.
            type_: The quantity of opportunity products.
            total: The total pricie of the opportunity product (adjusted price * quantity).
            is_quickbooks_product: Define is product linked with Quickbooks Product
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
            await self._with_raw_response.opportunities_patch_opportunity_product_647_e55_bb(
                opportunity_id_template,
                product_id_template,
                id_=id_,
                name=name,
                cost=cost,
                create_date=create_date,
                discount=discount,
                discount_price=discount_price,
                edit_date=edit_date,
                item_number=item_number,
                opportunity_id=opportunity_id,
                price=price,
                product_id=product_id,
                quantity=quantity,
                type_=type_,
                total=total,
                is_quickbooks_product=is_quickbooks_product,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    async def opportunities_patch_opportunity_stage_33_fd1_f55(
        self,
        stage_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        probability: int | None = None,
        number: int | None = None,
        process: (
            ActWebApiModelsOpportunitiesProcessVariantAziqqt
            | ActWebApiModelsOpportunitiesProcessVariantAziqqtDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi:
        """Send a ``PATCH`` request.

        Args:
            stage_id: The unique identifier (id) for a given stage.
            id_: Gets the unique identifier of the stage.
            name: Gets/Sets the name of the stage.
            description: Gets/Sets the description of the stage.
            probability: Gets/Sets the probability of the stage.
            number: The order of the stage progresses throw the process lifecycle.
            process: Represents the current process for a given opportunity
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
            await self._with_raw_response.opportunities_patch_opportunity_stage_33_fd1_f55(
                stage_id,
                id_=id_,
                name=name,
                description=description,
                probability=probability,
                number=number,
                process=process,
                request_options=request_options,
            ),
        )

    async def opportunities_patch_opportunity_254_e3997(
        self,
        opportunity_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        actual_close_date: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        competitor: str | None = None,
        contact_names: str | None = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        creator: str | None = None,
        days_open: int | None = None,
        days_in_stage: int | None = None,
        estimated_close_date: RFC3339DateTime | None = None,
        stage_start_date: RFC3339DateTime | None = None,
        gross_margin: float | None = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        open_date: RFC3339DateTime | None = None,
        probability: int | None = None,
        product_total: float | None = None,
        product: str | None = None,
        reason: str | None = None,
        source: str | None = None,
        source_id: str | None = None,
        stage: (
            ActWebApiModelsOpportunitiesStageVariantVthvwc | ActWebApiModelsOpportunitiesStageVariantVthvwcDict | None
        ) = None,
        status: StatusOpenOrStr | None = None,
        status_name: str | None = None,
        import_date: RFC3339DateTime | None = None,
        total_per_company: float | None = None,
        total_per_contact: float | None = None,
        total_per_group: float | None = None,
        weighted_total: float | None = None,
        quickbooks_invoice_id: str | None = None,
        related_entities_resolver: bool | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi:
        """Send a ``PATCH`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            id_: A unique identifier that represents a potential piece of business.
            name: The name of an opportunity.
            actual_close_date: The date that the opportunity as closed.
            companies: List of companies that are associated to this opportunity entity.
            competitor: Gets the name of the competitor for this opportunity.
            contact_names: The names of the contacts associated with this opportunity.
            contacts: List of contacts that are associated to this opportunity entity.
            creator: The name of the creator of this opportunity.
            days_open: The number of days this opportunity has been opened.
            days_in_stage: the number of days this opportunity has been in a given stage.
            estimated_close_date: The date the opportunity is expected to be closed.
            stage_start_date: The date the opportunity stage started.
            gross_margin: Represents the net sales less the cost of goods and services sold.
            groups: List of groups that are associated to this opportunity entity.
            is_private: Indicates whether this opportunity is private
            acl: Access Levels
            open_date: The date the opportunity was opened.
            probability: The likelihood this opportunity will will be won by the close date.
            product_total: The total cost of the product or services.
            product: Comma-delimited list of product names.
            reason: Describes why the opportunity status changed.
            source: Describes the source of the opportunity.
            source_id: The external source id for the opportunity
            stage: The stage of the opportunity.
            status: This gets/sets the opportunity status (0 = Open, 1 = Won, 2 = Lost, or 3 = inactive).
            status_name: This displays the opportunity status name (Open, Won, Lost, or inactive).
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            total_per_company: The average total per associated company.
            total_per_contact: The average total per associated contact.
            total_per_group: The average total per associated group.
            weighted_total: The weight of the product.
            quickbooks_invoice_id: Quickbooks external Id to match record with quickbooks contact
            related_entities_resolver: If true: prevents related entities from serializing.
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
            await self._with_raw_response.opportunities_patch_opportunity_254_e3997(
                opportunity_id,
                id_=id_,
                name=name,
                actual_close_date=actual_close_date,
                companies=companies,
                competitor=competitor,
                contact_names=contact_names,
                contacts=contacts,
                creator=creator,
                days_open=days_open,
                days_in_stage=days_in_stage,
                estimated_close_date=estimated_close_date,
                stage_start_date=stage_start_date,
                gross_margin=gross_margin,
                groups=groups,
                is_private=is_private,
                acl=acl,
                open_date=open_date,
                probability=probability,
                product_total=product_total,
                product=product,
                reason=reason,
                source=source,
                source_id=source_id,
                stage=stage,
                status=status,
                status_name=status_name,
                import_date=import_date,
                total_per_company=total_per_company,
                total_per_contact=total_per_contact,
                total_per_group=total_per_group,
                weighted_total=weighted_total,
                quickbooks_invoice_id=quickbooks_invoice_id,
                related_entities_resolver=related_entities_resolver,
                record_manager_id=record_manager_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    async def opportunities_post_opportunity_process_4_f592_a0_c(
        self,
        *,
        name: str | None = None,
        status: StatusVariantHzilgyOrStr | None = None,
        description: str | None = None,
        stages: list[ActWebApiModelsOpportunitiesStageInfo | ActWebApiModelsOpportunitiesStageInfoDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesProcessRequest:
        """Send a ``POST`` request.

        Args:
            name: The name of the process.
            status: Value sent with the request.
            description: The description of the process.
            stages: Customized stages for the new process.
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
            await self._with_raw_response.opportunities_post_opportunity_process_4_f592_a0_c(
                name=name, status=status, description=description, stages=stages, request_options=request_options
            ),
        )

    async def opportunities_post_opportunity_product_128_dc173(
        self,
        opportunity_id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        discount: float | None = None,
        discount_price: float | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        opportunity_id: str | None = None,
        price: float | None = None,
        product_id: str | None = None,
        quantity: float | None = None,
        type_: str | None = None,
        total: float | None = None,
        is_quickbooks_product: bool | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesOpportunityProduct:
        """Send a ``POST`` request.

        Args:
            opportunity_id_template: The unique identifier (id) for a given opportunity.
            id_: A unique identifier (id) for a given opportunity product.
            name: The name of the opportunity product.
            cost: The cost of the opportunity product.
            create_date: The date that the opportunity product was created.
            discount: The opportunity product's discounted percentage (ignore on updates).
            discount_price: The discounted price of the opportunity product.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            opportunity_id: A unique identifier (id) for a given opportunity.
            price: The price of the opportunity product.
            product_id: A unique identifier (id) for a given product.
            quantity: The quantity of opportunity products.
            type_: The quantity of opportunity products.
            total: The total pricie of the opportunity product (adjusted price * quantity).
            is_quickbooks_product: Define is product linked with Quickbooks Product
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
            await self._with_raw_response.opportunities_post_opportunity_product_128_dc173(
                opportunity_id_template,
                id_=id_,
                name=name,
                cost=cost,
                create_date=create_date,
                discount=discount,
                discount_price=discount_price,
                edit_date=edit_date,
                item_number=item_number,
                opportunity_id=opportunity_id,
                price=price,
                product_id=product_id,
                quantity=quantity,
                type_=type_,
                total=total,
                is_quickbooks_product=is_quickbooks_product,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    async def opportunities_post_opportunity_stage_b14_f6438(
        self,
        process_id: str,
        *,
        name: str | None = None,
        description: str | None = None,
        probability: int | None = None,
        number: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi:
        """Send a ``POST`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            name: The name of the stage.
            description: The description of the stage.
            probability: The probability of the stage.
            number: The order of the stage progresses throw the process lifecycle.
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
            await self._with_raw_response.opportunities_post_opportunity_stage_b14_f6438(
                process_id,
                name=name,
                description=description,
                probability=probability,
                number=number,
                request_options=request_options,
            ),
        )

    async def opportunities_post_opportunity_a5_efcd6_e(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        actual_close_date: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        competitor: str | None = None,
        contact_names: str | None = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        creator: str | None = None,
        days_open: int | None = None,
        days_in_stage: int | None = None,
        estimated_close_date: RFC3339DateTime | None = None,
        stage_start_date: RFC3339DateTime | None = None,
        gross_margin: float | None = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        open_date: RFC3339DateTime | None = None,
        probability: int | None = None,
        product_total: float | None = None,
        product: str | None = None,
        reason: str | None = None,
        source: str | None = None,
        source_id: str | None = None,
        stage: (
            ActWebApiModelsOpportunitiesStageVariantVthvwc | ActWebApiModelsOpportunitiesStageVariantVthvwcDict | None
        ) = None,
        status: StatusOpenOrStr | None = None,
        status_name: str | None = None,
        import_date: RFC3339DateTime | None = None,
        total_per_company: float | None = None,
        total_per_contact: float | None = None,
        total_per_group: float | None = None,
        weighted_total: float | None = None,
        quickbooks_invoice_id: str | None = None,
        related_entities_resolver: bool | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi:
        """Send a ``POST`` request.

        Args:
            id_: A unique identifier that represents a potential piece of business.
            name: The name of an opportunity.
            actual_close_date: The date that the opportunity as closed.
            companies: List of companies that are associated to this opportunity entity.
            competitor: Gets the name of the competitor for this opportunity.
            contact_names: The names of the contacts associated with this opportunity.
            contacts: List of contacts that are associated to this opportunity entity.
            creator: The name of the creator of this opportunity.
            days_open: The number of days this opportunity has been opened.
            days_in_stage: the number of days this opportunity has been in a given stage.
            estimated_close_date: The date the opportunity is expected to be closed.
            stage_start_date: The date the opportunity stage started.
            gross_margin: Represents the net sales less the cost of goods and services sold.
            groups: List of groups that are associated to this opportunity entity.
            is_private: Indicates whether this opportunity is private
            acl: Access Levels
            open_date: The date the opportunity was opened.
            probability: The likelihood this opportunity will will be won by the close date.
            product_total: The total cost of the product or services.
            product: Comma-delimited list of product names.
            reason: Describes why the opportunity status changed.
            source: Describes the source of the opportunity.
            source_id: The external source id for the opportunity
            stage: The stage of the opportunity.
            status: This gets/sets the opportunity status (0 = Open, 1 = Won, 2 = Lost, or 3 = inactive).
            status_name: This displays the opportunity status name (Open, Won, Lost, or inactive).
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            total_per_company: The average total per associated company.
            total_per_contact: The average total per associated contact.
            total_per_group: The average total per associated group.
            weighted_total: The weight of the product.
            quickbooks_invoice_id: Quickbooks external Id to match record with quickbooks contact
            related_entities_resolver: If true: prevents related entities from serializing.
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
            await self._with_raw_response.opportunities_post_opportunity_a5_efcd6_e(
                id_=id_,
                name=name,
                actual_close_date=actual_close_date,
                companies=companies,
                competitor=competitor,
                contact_names=contact_names,
                contacts=contacts,
                creator=creator,
                days_open=days_open,
                days_in_stage=days_in_stage,
                estimated_close_date=estimated_close_date,
                stage_start_date=stage_start_date,
                gross_margin=gross_margin,
                groups=groups,
                is_private=is_private,
                acl=acl,
                open_date=open_date,
                probability=probability,
                product_total=product_total,
                product=product,
                reason=reason,
                source=source,
                source_id=source_id,
                stage=stage,
                status=status,
                status_name=status_name,
                import_date=import_date,
                total_per_company=total_per_company,
                total_per_contact=total_per_contact,
                total_per_group=total_per_group,
                weighted_total=weighted_total,
                quickbooks_invoice_id=quickbooks_invoice_id,
                related_entities_resolver=related_entities_resolver,
                record_manager_id=record_manager_id,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    async def opportunities_put_associated_opportunities_to_company_9_e6_c3979(
        self,
        company_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        opportunities: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            phone_format: Phone formats: None: APC Local Format, E164: Internation Format
            opportunities: List of opportunity identifiers.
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
            await self._with_raw_response.opportunities_put_associated_opportunities_to_company_9_e6_c3979(
                company_id, phone_format=phone_format, opportunities=opportunities, request_options=request_options
            ),
        )

    async def opportunities_put_associated_opportunities_to_company_b42852_b2(
        self, company_id: str, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            await self._with_raw_response.opportunities_put_associated_opportunities_to_company_b42852_b2(
                company_id, opportunity_id, request_options=request_options
            ),
        )

    async def opportunities_put_associated_opportunities_to_contact_11_f1253_c(
        self, contact_id: str, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            await self._with_raw_response.opportunities_put_associated_opportunities_to_contact_11_f1253_c(
                contact_id, opportunity_id, request_options=request_options
            ),
        )

    async def opportunities_put_associated_opportunities_to_contact_a692_e128(
        self,
        contact_id: str,
        *,
        opportunities: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            opportunities: List of opportunity identifiers.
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
            await self._with_raw_response.opportunities_put_associated_opportunities_to_contact_a692_e128(
                contact_id, opportunities=opportunities, request_options=request_options
            ),
        )

    async def opportunities_put_associated_opportunities_to_group_1_af6_f015(
        self,
        group_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        opportunities: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            phone_format: Value sent with the request.
            opportunities: List of opportunity identifiers.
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
            await self._with_raw_response.opportunities_put_associated_opportunities_to_group_1_af6_f015(
                group_id, phone_format=phone_format, opportunities=opportunities, request_options=request_options
            ),
        )

    async def opportunities_put_associated_opportunities_to_group_5_bc8251_d(
        self, group_id: str, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            await self._with_raw_response.opportunities_put_associated_opportunities_to_group_5_bc8251_d(
                group_id, opportunity_id, request_options=request_options
            ),
        )

    async def opportunities_put_opportunity_accessors_9206_d7_e6(
        self,
        opportunity_id: str,
        *,
        type_: TypeOrStr | None = None,
        accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsAccessLevel:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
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
            await self._with_raw_response.opportunities_put_opportunity_accessors_9206_d7_e6(
                opportunity_id, type_=type_, accessors=accessors, request_options=request_options
            ),
        )

    async def opportunities_put_opportunity_process_2391_cbff(
        self,
        process_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        status: StatusActWebApiGroupsApiOrStr | None = None,
        stages_count: int | None = None,
        stages: (
            list[
                (
                    ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi
                    | ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict
                )
            ]
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi:
        """Send a ``PUT`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            id_: Gets the unique identifier of the process.
            name: The name of the process.
            description: The description of the process.
            status: The description of the process.
            stages_count: Count of stages of current process
            stages: Customized stages for the new process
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
            await self._with_raw_response.opportunities_put_opportunity_process_2391_cbff(
                process_id,
                id_=id_,
                name=name,
                description=description,
                status=status,
                stages_count=stages_count,
                stages=stages,
                request_options=request_options,
            ),
        )

    async def opportunities_put_opportunity_product_9_e7_ea7_c6(
        self,
        opportunity_id_template: str,
        product_id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        discount: float | None = None,
        discount_price: float | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        opportunity_id: str | None = None,
        price: float | None = None,
        product_id: str | None = None,
        quantity: float | None = None,
        type_: str | None = None,
        total: float | None = None,
        is_quickbooks_product: bool | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesOpportunityProduct:
        """Send a ``PUT`` request.

        Args:
            opportunity_id_template: The unique identifier (id) for a given opportunity.
            product_id_template: The unique identifier (id) for a given opportunity product.
            id_: A unique identifier (id) for a given opportunity product.
            name: The name of the opportunity product.
            cost: The cost of the opportunity product.
            create_date: The date that the opportunity product was created.
            discount: The opportunity product's discounted percentage (ignore on updates).
            discount_price: The discounted price of the opportunity product.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            opportunity_id: A unique identifier (id) for a given opportunity.
            price: The price of the opportunity product.
            product_id: A unique identifier (id) for a given product.
            quantity: The quantity of opportunity products.
            type_: The quantity of opportunity products.
            total: The total pricie of the opportunity product (adjusted price * quantity).
            is_quickbooks_product: Define is product linked with Quickbooks Product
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
            await self._with_raw_response.opportunities_put_opportunity_product_9_e7_ea7_c6(
                opportunity_id_template,
                product_id_template,
                id_=id_,
                name=name,
                cost=cost,
                create_date=create_date,
                discount=discount,
                discount_price=discount_price,
                edit_date=edit_date,
                item_number=item_number,
                opportunity_id=opportunity_id,
                price=price,
                product_id=product_id,
                quantity=quantity,
                type_=type_,
                total=total,
                is_quickbooks_product=is_quickbooks_product,
                custom_fields=custom_fields,
                created=created,
                edited=edited,
                edited_by=edited_by,
                record_manager=record_manager,
                request_options=request_options,
            ),
        )

    async def opportunities_put_opportunity_stage_c1_a3196_d(
        self,
        stage_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        probability: int | None = None,
        number: int | None = None,
        process: (
            ActWebApiModelsOpportunitiesProcessVariantAziqqt
            | ActWebApiModelsOpportunitiesProcessVariantAziqqtDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi:
        """Send a ``PUT`` request.

        Args:
            stage_id: The unique identifier (id) for a given process.
            id_: Gets the unique identifier of the stage.
            name: Gets/Sets the name of the stage.
            description: Gets/Sets the description of the stage.
            probability: Gets/Sets the probability of the stage.
            number: The order of the stage progresses throw the process lifecycle.
            process: Represents the current process for a given opportunity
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
            await self._with_raw_response.opportunities_put_opportunity_stage_c1_a3196_d(
                stage_id,
                id_=id_,
                name=name,
                description=description,
                probability=probability,
                number=number,
                process=process,
                request_options=request_options,
            ),
        )

    async def opportunities_put_opportunity_a7_a0_ec30(
        self,
        opportunity_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        actual_close_date: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        competitor: str | None = None,
        contact_names: str | None = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        creator: str | None = None,
        days_open: int | None = None,
        days_in_stage: int | None = None,
        estimated_close_date: RFC3339DateTime | None = None,
        stage_start_date: RFC3339DateTime | None = None,
        gross_margin: float | None = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        open_date: RFC3339DateTime | None = None,
        probability: int | None = None,
        product_total: float | None = None,
        product: str | None = None,
        reason: str | None = None,
        source: str | None = None,
        source_id: str | None = None,
        stage: (
            ActWebApiModelsOpportunitiesStageVariantVthvwc | ActWebApiModelsOpportunitiesStageVariantVthvwcDict | None
        ) = None,
        status: StatusOpenOrStr | None = None,
        status_name: str | None = None,
        import_date: RFC3339DateTime | None = None,
        total_per_company: float | None = None,
        total_per_contact: float | None = None,
        total_per_group: float | None = None,
        weighted_total: float | None = None,
        quickbooks_invoice_id: str | None = None,
        related_entities_resolver: bool | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            id_: A unique identifier that represents a potential piece of business.
            name: The name of an opportunity.
            actual_close_date: The date that the opportunity as closed.
            companies: List of companies that are associated to this opportunity entity.
            competitor: Gets the name of the competitor for this opportunity.
            contact_names: The names of the contacts associated with this opportunity.
            contacts: List of contacts that are associated to this opportunity entity.
            creator: The name of the creator of this opportunity.
            days_open: The number of days this opportunity has been opened.
            days_in_stage: the number of days this opportunity has been in a given stage.
            estimated_close_date: The date the opportunity is expected to be closed.
            stage_start_date: The date the opportunity stage started.
            gross_margin: Represents the net sales less the cost of goods and services sold.
            groups: List of groups that are associated to this opportunity entity.
            is_private: Indicates whether this opportunity is private
            acl: Access Levels
            open_date: The date the opportunity was opened.
            probability: The likelihood this opportunity will will be won by the close date.
            product_total: The total cost of the product or services.
            product: Comma-delimited list of product names.
            reason: Describes why the opportunity status changed.
            source: Describes the source of the opportunity.
            source_id: The external source id for the opportunity
            stage: The stage of the opportunity.
            status: This gets/sets the opportunity status (0 = Open, 1 = Won, 2 = Lost, or 3 = inactive).
            status_name: This displays the opportunity status name (Open, Won, Lost, or inactive).
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            total_per_company: The average total per associated company.
            total_per_contact: The average total per associated contact.
            total_per_group: The average total per associated group.
            weighted_total: The weight of the product.
            quickbooks_invoice_id: Quickbooks external Id to match record with quickbooks contact
            related_entities_resolver: If true: prevents related entities from serializing.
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
            await self._with_raw_response.opportunities_put_opportunity_a7_a0_ec30(
                opportunity_id,
                id_=id_,
                name=name,
                actual_close_date=actual_close_date,
                companies=companies,
                competitor=competitor,
                contact_names=contact_names,
                contacts=contacts,
                creator=creator,
                days_open=days_open,
                days_in_stage=days_in_stage,
                estimated_close_date=estimated_close_date,
                stage_start_date=stage_start_date,
                gross_margin=gross_margin,
                groups=groups,
                is_private=is_private,
                acl=acl,
                open_date=open_date,
                probability=probability,
                product_total=product_total,
                product=product,
                reason=reason,
                source=source,
                source_id=source_id,
                stage=stage,
                status=status,
                status_name=status_name,
                import_date=import_date,
                total_per_company=total_per_company,
                total_per_contact=total_per_contact,
                total_per_group=total_per_group,
                weighted_total=weighted_total,
                quickbooks_invoice_id=quickbooks_invoice_id,
                related_entities_resolver=related_entities_resolver,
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
    def with_raw_response(self) -> AsyncOpportunitiesWithRawResponse:
        return self._with_raw_response


class OpportunitiesWithRawResponse(BaseRawResponse[RawClient, Server]):
    def opportunities_delete_associated_opportunities_from_company_041429_a2(
        self,
        company_id: str,
        *,
        opportunities: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], OpportunitiesDeleteAssociatedOpportunitiesFromCompany041429A2ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            opportunities: List of opportunity identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/companies/{companyId}/associated-opportunities"),
            path_params=[param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("opportunities", opportunities)),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=opportunities_delete_associated_opportunities_from_company041429_a2_error_mapper,
            request_options=request_options,
        )

    def opportunities_delete_associated_opportunities_from_company_dbeae28_f(
        self, company_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], OpportunitiesDeleteAssociatedOpportunitiesFromCompanyDbeae28FErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/companies/{companyId}/associated-opportunities/{opportunityId}"),
            path_params=[param[str]("companyId", company_id), param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=opportunities_delete_associated_opportunities_from_company_dbeae28_f_error_mapper,
            request_options=request_options,
        )

    def opportunities_delete_associated_opportunities_from_contact_5_c2_f219_c(
        self, contact_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], OpportunitiesDeleteAssociatedOpportunitiesFromContact5C2F219CErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/associated-opportunities/{opportunityId}"),
            path_params=[param[str]("contactId", contact_id), param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=opportunities_delete_associated_opportunities_from_contact5_c2_f219_c_error_mapper,
            request_options=request_options,
        )

    def opportunities_delete_associated_opportunities_from_contact_73_bca205(
        self,
        contact_id: str,
        *,
        opportunities: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], OpportunitiesDeleteAssociatedOpportunitiesFromContact73Bca205ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            opportunities: List of opportunity identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/associated-opportunities"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("opportunities", opportunities)),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=opportunities_delete_associated_opportunities_from_contact73_bca205_error_mapper,
            request_options=request_options,
        )

    def opportunities_delete_associated_opportunities_from_group_83_f48409(
        self,
        group_id: str,
        *,
        opportunities: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesDeleteAssociatedOpportunitiesFromGroup83F48409ErrorBody,
    ]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            opportunities: List of opportunity identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/groups/{groupId}/associated-opportunities"),
            path_params=[param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("opportunities", opportunities)),
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_delete_associated_opportunities_from_group83_f48409_error_mapper,
            request_options=request_options,
        )

    def opportunities_delete_associated_opportunities_from_group_fdc315_ea(
        self, group_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesDeleteAssociatedOpportunitiesFromGroupFdc315EaErrorBody,
    ]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/groups/{groupId}/associated-opportunities/{opportunityId}"),
            path_params=[param[str]("groupId", group_id), param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_delete_associated_opportunities_from_group_fdc315_ea_error_mapper,
            request_options=request_options,
        )

    def opportunities_delete_opportunity_process_97684_f2_c(
        self, process_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], OpportunitiesDeleteOpportunityProcess97684F2CErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/processes/{processId}"),
            path_params=[param[str]("processId", process_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=opportunities_delete_opportunity_process97684_f2_c_error_mapper,
            request_options=request_options,
        )

    def opportunities_delete_opportunity_product_82_b0765_d(
        self, opportunity_id: str, product_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], OpportunitiesDeleteOpportunityProduct82B0765DErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            product_id: The unique identifier (id) for a given product that is associated with a opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/{opportunityId}/products/{productId}"),
            path_params=[param[str]("opportunityId", opportunity_id), param[str]("productId", product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=opportunities_delete_opportunity_product82_b0765_d_error_mapper,
            request_options=request_options,
        )

    def opportunities_delete_opportunity_stage_fbc359_ae(
        self, stage_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], OpportunitiesDeleteOpportunityStageFbc359AeErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            stage_id: The unique identifier (id) for a given stage.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/stages/{stageId}"),
            path_params=[param[str]("stageId", stage_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=opportunities_delete_opportunity_stage_fbc359_ae_error_mapper,
            request_options=request_options,
        )

    def opportunities_delete_opportunity_c205_c3_a0(
        self, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], OpportunitiesDeleteOpportunityC205C3A0ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/{opportunityId}"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=opportunities_delete_opportunity_c205_c3_a0_error_mapper,
            request_options=request_options,
        )

    def opportunities_get_associated_opportunities_from_company_d898_e4_cf(
        self, company_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesGetAssociatedOpportunitiesFromCompanyD898E4CfErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/{companyId}/associated-opportunities"),
            path_params=[param[str]("companyId", company_id)],
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_associated_opportunities_from_company_d898_e4_cf_error_mapper,
            request_options=request_options,
        )

    def opportunities_get_associated_opportunities_from_contact_dfc33_eae(
        self, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesGetAssociatedOpportunitiesFromContactDfc33EaeErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{contactId}/associated-opportunities"),
            path_params=[param[str]("contactId", contact_id)],
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_associated_opportunities_from_contact_dfc33_eae_error_mapper,
            request_options=request_options,
        )

    def opportunities_get_associated_opportunities_from_custom_entity_caf7_b8_d5(
        self, entity_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesGetAssociatedOpportunitiesFromCustomEntityCaf7B8D5ErrorBody,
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
            url_template=self._server.default("/api/{entityName}/{id}/associated-opportunities"),
            path_params=[param[str]("entityName", entity_name), param[str]("id", id_)],
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_associated_opportunities_from_custom_entity_caf7_b8_d5_error_mapper,
            request_options=request_options,
        )

    def opportunities_get_associated_opportunities_from_group_fdd26_ab8(
        self, group_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesGetAssociatedOpportunitiesFromGroupFdd26Ab8ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups/{groupId}/associated-opportunities"),
            path_params=[param[str]("groupId", group_id)],
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_associated_opportunities_from_group_fdd26_ab8_error_mapper,
            request_options=request_options,
        )

    def opportunities_get_lookup_bee648_b9(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/lookup"),
            decoder=json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def opportunities_get_opportunities_dc941_a41(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesGetOpportunitiesDc941A41ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities"),
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_opportunities_dc941_a41_error_mapper,
            request_options=request_options,
        )

    def opportunities_get_opportunity_access_level_8_d67555_d(
        self, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, OpportunitiesGetOpportunityAccessLevel8D67555DErrorBody]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier for the opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{opportunityId}/access"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            decoder=json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=opportunities_get_opportunity_access_level8_d67555_d_error_mapper,
            request_options=request_options,
        )

    def opportunities_get_opportunity_list_cda0_cd53(
        self, ids: list[str], *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesGetOpportunityListCda0Cd53ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            ids: An array of unique identifier (id) for a given tasks.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity-lists"),
            query_params=[param[list[str]]("ids", ids)],
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_opportunity_list_cda0_cd53_error_mapper,
            request_options=request_options,
        )

    def opportunities_get_opportunity_process_d2_caf9_ee(
        self, process_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi,
        OpportunitiesGetOpportunityProcessD2Caf9EeErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/processes/{processId}"),
            path_params=[param[str]("processId", process_id)],
            decoder=json_decoder[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi],
            error_mapper=opportunities_get_opportunity_process_d2_caf9_ee_error_mapper,
            request_options=request_options,
        )

    def opportunities_get_opportunity_processes_5865_e751(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi],
        OpportunitiesGetOpportunityProcesses5865E751ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/processes"),
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_opportunity_processes5865_e751_error_mapper,
            request_options=request_options,
        )

    def opportunities_get_opportunity_product_b07_eb976(
        self, opportunity_id: str, product_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsOpportunitiesOpportunityProduct, OpportunitiesGetOpportunityProductB07Eb976ErrorBody]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            product_id: The unique identifier (id) for a given opportunity product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{opportunityId}/products/{productId}"),
            path_params=[param[str]("opportunityId", opportunity_id), param[str]("productId", product_id)],
            decoder=json_decoder[ActWebApiModelsOpportunitiesOpportunityProduct],
            error_mapper=opportunities_get_opportunity_product_b07_eb976_error_mapper,
            request_options=request_options,
        )

    def opportunities_get_opportunity_products_8_e133_cee(
        self, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityProduct], OpportunitiesGetOpportunityProducts8E133CeeErrorBody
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
            url_template=self._server.default("/api/opportunities/{opportunityId}/products"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesOpportunityProduct]],
            error_mapper=opportunities_get_opportunity_products8_e133_cee_error_mapper,
            request_options=request_options,
        )

    def opportunities_get_opportunity_stage_acc53_b3_a(
        self, stage_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi, OpportunitiesGetOpportunityStageAcc53B3AErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            stage_id: The unique identifier (id) for a given stage.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/stages/{stageId}"),
            path_params=[param[str]("stageId", stage_id)],
            decoder=json_decoder[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi],
            error_mapper=opportunities_get_opportunity_stage_acc53_b3_a_error_mapper,
            request_options=request_options,
        )

    def opportunities_get_opportunity_stages_by_process_b86_a73_fe(
        self, process_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi],
        OpportunitiesGetOpportunityStagesByProcessB86A73FeErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/processes/{processId}/stages"),
            path_params=[param[str]("processId", process_id)],
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_opportunity_stages_by_process_b86_a73_fe_error_mapper,
            request_options=request_options,
        )

    def opportunities_get_opportunity_stages_6_d9_c2133(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi],
        OpportunitiesGetOpportunityStages6D9C2133ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/stages"),
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_opportunity_stages6_d9_c2133_error_mapper,
            request_options=request_options,
        )

    def opportunities_get_opportunity_e0756909(
        self, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi, OpportunitiesGetOpportunityE0756909ErrorBody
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
            url_template=self._server.default("/api/opportunities/{opportunityId}"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            decoder=json_decoder[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
            error_mapper=opportunities_get_opportunity_e0756909_error_mapper,
            request_options=request_options,
        )

    def opportunities_patch_opportunity_process_06_a5_ec19(
        self,
        process_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        status: StatusActWebApiGroupsApiOrStr | None = None,
        stages_count: int | None = None,
        stages: (
            list[
                (
                    ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi
                    | ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict
                )
            ]
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi,
        OpportunitiesPatchOpportunityProcess06A5Ec19ErrorBody,
    ]:
        """Send a ``PATCH`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            id_: Gets the unique identifier of the process.
            name: The name of the process.
            description: The description of the process.
            status: The description of the process.
            stages_count: Count of stages of current process
            stages: Customized stages for the new process
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/opportunities/processes/{processId}"),
            path_params=[param[str]("processId", process_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[StatusActWebApiGroupsApiOrStr | None]("status", status),
                param[int | None]("stagesCount", stages_count),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi
                                | ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict
                            )
                        ]
                        | None
                    )
                ]("stages", stages),
            ),
            decoder=json_decoder[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi],
            error_mapper=opportunities_patch_opportunity_process06_a5_ec19_error_mapper,
            request_options=request_options,
        )

    def opportunities_patch_opportunity_product_647_e55_bb(
        self,
        opportunity_id_template: str,
        product_id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        discount: float | None = None,
        discount_price: float | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        opportunity_id: str | None = None,
        price: float | None = None,
        product_id: str | None = None,
        quantity: float | None = None,
        type_: str | None = None,
        total: float | None = None,
        is_quickbooks_product: bool | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesOpportunityProduct, OpportunitiesPatchOpportunityProduct647E55BbErrorBody
    ]:
        """Send a ``PATCH`` request.

        Args:
            opportunity_id_template: The unique identifier (id) for a given opportunity.
            product_id_template: The unique identifier (id) for a given opportunity product.
            id_: A unique identifier (id) for a given opportunity product.
            name: The name of the opportunity product.
            cost: The cost of the opportunity product.
            create_date: The date that the opportunity product was created.
            discount: The opportunity product's discounted percentage (ignore on updates).
            discount_price: The discounted price of the opportunity product.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            opportunity_id: A unique identifier (id) for a given opportunity.
            price: The price of the opportunity product.
            product_id: A unique identifier (id) for a given product.
            quantity: The quantity of opportunity products.
            type_: The quantity of opportunity products.
            total: The total pricie of the opportunity product (adjusted price * quantity).
            is_quickbooks_product: Define is product linked with Quickbooks Product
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
            url_template=self._server.default("/api/opportunities/{opportunityId}/products/{productId}"),
            path_params=[
                param[str]("opportunityId", opportunity_id_template),
                param[str]("productId", product_id_template),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[float | None]("cost", cost),
                param[RFC3339DateTime | None]("createDate", create_date),
                param[float | None]("discount", discount),
                param[float | None]("discountPrice", discount_price),
                param[RFC3339DateTime | None]("editDate", edit_date),
                param[str | None]("itemNumber", item_number),
                param[str | None]("opportunityID", opportunity_id),
                param[float | None]("price", price),
                param[str | None]("productID", product_id),
                param[float | None]("quantity", quantity),
                param[str | None]("type", type_),
                param[float | None]("total", total),
                param[bool | None]("isQuickbooksProduct", is_quickbooks_product),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsOpportunitiesOpportunityProduct],
            error_mapper=opportunities_patch_opportunity_product647_e55_bb_error_mapper,
            request_options=request_options,
        )

    def opportunities_patch_opportunity_stage_33_fd1_f55(
        self,
        stage_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        probability: int | None = None,
        number: int | None = None,
        process: (
            ActWebApiModelsOpportunitiesProcessVariantAziqqt
            | ActWebApiModelsOpportunitiesProcessVariantAziqqtDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi, OpportunitiesPatchOpportunityStage33Fd1F55ErrorBody
    ]:
        """Send a ``PATCH`` request.

        Args:
            stage_id: The unique identifier (id) for a given stage.
            id_: Gets the unique identifier of the stage.
            name: Gets/Sets the name of the stage.
            description: Gets/Sets the description of the stage.
            probability: Gets/Sets the probability of the stage.
            number: The order of the stage progresses throw the process lifecycle.
            process: Represents the current process for a given opportunity
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/opportunities/stages/{stageId}"),
            path_params=[param[str]("stageId", stage_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[int | None]("probability", probability),
                param[int | None]("number", number),
                param[
                    (
                        ActWebApiModelsOpportunitiesProcessVariantAziqqt
                        | ActWebApiModelsOpportunitiesProcessVariantAziqqtDict
                        | None
                    )
                ]("process", process),
            ),
            decoder=json_decoder[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi],
            error_mapper=opportunities_patch_opportunity_stage33_fd1_f55_error_mapper,
            request_options=request_options,
        )

    def opportunities_patch_opportunity_254_e3997(
        self,
        opportunity_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        actual_close_date: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        competitor: str | None = None,
        contact_names: str | None = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        creator: str | None = None,
        days_open: int | None = None,
        days_in_stage: int | None = None,
        estimated_close_date: RFC3339DateTime | None = None,
        stage_start_date: RFC3339DateTime | None = None,
        gross_margin: float | None = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        open_date: RFC3339DateTime | None = None,
        probability: int | None = None,
        product_total: float | None = None,
        product: str | None = None,
        reason: str | None = None,
        source: str | None = None,
        source_id: str | None = None,
        stage: (
            ActWebApiModelsOpportunitiesStageVariantVthvwc | ActWebApiModelsOpportunitiesStageVariantVthvwcDict | None
        ) = None,
        status: StatusOpenOrStr | None = None,
        status_name: str | None = None,
        import_date: RFC3339DateTime | None = None,
        total_per_company: float | None = None,
        total_per_contact: float | None = None,
        total_per_group: float | None = None,
        weighted_total: float | None = None,
        quickbooks_invoice_id: str | None = None,
        related_entities_resolver: bool | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi, OpportunitiesPatchOpportunity254E3997ErrorBody
    ]:
        """Send a ``PATCH`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            id_: A unique identifier that represents a potential piece of business.
            name: The name of an opportunity.
            actual_close_date: The date that the opportunity as closed.
            companies: List of companies that are associated to this opportunity entity.
            competitor: Gets the name of the competitor for this opportunity.
            contact_names: The names of the contacts associated with this opportunity.
            contacts: List of contacts that are associated to this opportunity entity.
            creator: The name of the creator of this opportunity.
            days_open: The number of days this opportunity has been opened.
            days_in_stage: the number of days this opportunity has been in a given stage.
            estimated_close_date: The date the opportunity is expected to be closed.
            stage_start_date: The date the opportunity stage started.
            gross_margin: Represents the net sales less the cost of goods and services sold.
            groups: List of groups that are associated to this opportunity entity.
            is_private: Indicates whether this opportunity is private
            acl: Access Levels
            open_date: The date the opportunity was opened.
            probability: The likelihood this opportunity will will be won by the close date.
            product_total: The total cost of the product or services.
            product: Comma-delimited list of product names.
            reason: Describes why the opportunity status changed.
            source: Describes the source of the opportunity.
            source_id: The external source id for the opportunity
            stage: The stage of the opportunity.
            status: This gets/sets the opportunity status (0 = Open, 1 = Won, 2 = Lost, or 3 = inactive).
            status_name: This displays the opportunity status name (Open, Won, Lost, or inactive).
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            total_per_company: The average total per associated company.
            total_per_contact: The average total per associated contact.
            total_per_group: The average total per associated group.
            weighted_total: The weight of the product.
            quickbooks_invoice_id: Quickbooks external Id to match record with quickbooks contact
            related_entities_resolver: If true: prevents related entities from serializing.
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
            url_template=self._server.default("/api/opportunities/{opportunityId}"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[RFC3339DateTime | None]("actualCloseDate", actual_close_date),
                param[
                    list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
                ]("companies", companies),
                param[str | None]("competitor", competitor),
                param[str | None]("contactNames", contact_names),
                param[list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None](
                    "contacts", contacts
                ),
                param[str | None]("creator", creator),
                param[int | None]("daysOpen", days_open),
                param[int | None]("daysInStage", days_in_stage),
                param[RFC3339DateTime | None]("estimatedCloseDate", estimated_close_date),
                param[RFC3339DateTime | None]("stageStartDate", stage_start_date),
                param[float | None]("grossMargin", gross_margin),
                param[list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None](
                    "groups", groups
                ),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[RFC3339DateTime | None]("openDate", open_date),
                param[int | None]("probability", probability),
                param[float | None]("productTotal", product_total),
                param[str | None]("product", product),
                param[str | None]("reason", reason),
                param[str | None]("source", source),
                param[str | None]("sourceId", source_id),
                param[
                    (
                        ActWebApiModelsOpportunitiesStageVariantVthvwc
                        | ActWebApiModelsOpportunitiesStageVariantVthvwcDict
                        | None
                    )
                ]("stage", stage),
                param[StatusOpenOrStr | None]("status", status),
                param[str | None]("statusName", status_name),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[float | None]("totalPerCompany", total_per_company),
                param[float | None]("totalPerContact", total_per_contact),
                param[float | None]("totalPerGroup", total_per_group),
                param[float | None]("weightedTotal", weighted_total),
                param[str | None]("quickbooksInvoiceId", quickbooks_invoice_id),
                param[bool | None]("relatedEntitiesResolver", related_entities_resolver),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
            error_mapper=opportunities_patch_opportunity254_e3997_error_mapper,
            request_options=request_options,
        )

    def opportunities_post_opportunity_process_4_f592_a0_c(
        self,
        *,
        name: str | None = None,
        status: StatusVariantHzilgyOrStr | None = None,
        description: str | None = None,
        stages: list[ActWebApiModelsOpportunitiesStageInfo | ActWebApiModelsOpportunitiesStageInfoDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsOpportunitiesProcessRequest, OpportunitiesPostOpportunityProcess4F592A0CErrorBody]:
        """Send a ``POST`` request.

        Args:
            name: The name of the process.
            status: Value sent with the request.
            description: The description of the process.
            stages: Customized stages for the new process.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/opportunities/processes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("name", name),
                param[StatusVariantHzilgyOrStr | None]("status", status),
                param[str | None]("description", description),
                param[list[ActWebApiModelsOpportunitiesStageInfo | ActWebApiModelsOpportunitiesStageInfoDict] | None](
                    "stages", stages
                ),
            ),
            decoder=json_decoder[ActWebApiModelsOpportunitiesProcessRequest],
            error_mapper=opportunities_post_opportunity_process4_f592_a0_c_error_mapper,
            request_options=request_options,
        )

    def opportunities_post_opportunity_product_128_dc173(
        self,
        opportunity_id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        discount: float | None = None,
        discount_price: float | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        opportunity_id: str | None = None,
        price: float | None = None,
        product_id: str | None = None,
        quantity: float | None = None,
        type_: str | None = None,
        total: float | None = None,
        is_quickbooks_product: bool | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesOpportunityProduct, OpportunitiesPostOpportunityProduct128Dc173ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            opportunity_id_template: The unique identifier (id) for a given opportunity.
            id_: A unique identifier (id) for a given opportunity product.
            name: The name of the opportunity product.
            cost: The cost of the opportunity product.
            create_date: The date that the opportunity product was created.
            discount: The opportunity product's discounted percentage (ignore on updates).
            discount_price: The discounted price of the opportunity product.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            opportunity_id: A unique identifier (id) for a given opportunity.
            price: The price of the opportunity product.
            product_id: A unique identifier (id) for a given product.
            quantity: The quantity of opportunity products.
            type_: The quantity of opportunity products.
            total: The total pricie of the opportunity product (adjusted price * quantity).
            is_quickbooks_product: Define is product linked with Quickbooks Product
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
            url_template=self._server.default("/api/opportunities/{opportunityId}/products"),
            path_params=[param[str]("opportunityId", opportunity_id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[float | None]("cost", cost),
                param[RFC3339DateTime | None]("createDate", create_date),
                param[float | None]("discount", discount),
                param[float | None]("discountPrice", discount_price),
                param[RFC3339DateTime | None]("editDate", edit_date),
                param[str | None]("itemNumber", item_number),
                param[str | None]("opportunityID", opportunity_id),
                param[float | None]("price", price),
                param[str | None]("productID", product_id),
                param[float | None]("quantity", quantity),
                param[str | None]("type", type_),
                param[float | None]("total", total),
                param[bool | None]("isQuickbooksProduct", is_quickbooks_product),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsOpportunitiesOpportunityProduct],
            error_mapper=opportunities_post_opportunity_product128_dc173_error_mapper,
            request_options=request_options,
        )

    def opportunities_post_opportunity_stage_b14_f6438(
        self,
        process_id: str,
        *,
        name: str | None = None,
        description: str | None = None,
        probability: int | None = None,
        number: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi, OpportunitiesPostOpportunityStageB14F6438ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            name: The name of the stage.
            description: The description of the stage.
            probability: The probability of the stage.
            number: The order of the stage progresses throw the process lifecycle.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/opportunities/processes/{processId}/stages"),
            path_params=[param[str]("processId", process_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[int | None]("probability", probability),
                param[int | None]("number", number),
            ),
            decoder=json_decoder[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi],
            error_mapper=opportunities_post_opportunity_stage_b14_f6438_error_mapper,
            request_options=request_options,
        )

    def opportunities_post_opportunity_a5_efcd6_e(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        actual_close_date: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        competitor: str | None = None,
        contact_names: str | None = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        creator: str | None = None,
        days_open: int | None = None,
        days_in_stage: int | None = None,
        estimated_close_date: RFC3339DateTime | None = None,
        stage_start_date: RFC3339DateTime | None = None,
        gross_margin: float | None = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        open_date: RFC3339DateTime | None = None,
        probability: int | None = None,
        product_total: float | None = None,
        product: str | None = None,
        reason: str | None = None,
        source: str | None = None,
        source_id: str | None = None,
        stage: (
            ActWebApiModelsOpportunitiesStageVariantVthvwc | ActWebApiModelsOpportunitiesStageVariantVthvwcDict | None
        ) = None,
        status: StatusOpenOrStr | None = None,
        status_name: str | None = None,
        import_date: RFC3339DateTime | None = None,
        total_per_company: float | None = None,
        total_per_contact: float | None = None,
        total_per_group: float | None = None,
        weighted_total: float | None = None,
        quickbooks_invoice_id: str | None = None,
        related_entities_resolver: bool | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi, OpportunitiesPostOpportunityA5Efcd6EErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            id_: A unique identifier that represents a potential piece of business.
            name: The name of an opportunity.
            actual_close_date: The date that the opportunity as closed.
            companies: List of companies that are associated to this opportunity entity.
            competitor: Gets the name of the competitor for this opportunity.
            contact_names: The names of the contacts associated with this opportunity.
            contacts: List of contacts that are associated to this opportunity entity.
            creator: The name of the creator of this opportunity.
            days_open: The number of days this opportunity has been opened.
            days_in_stage: the number of days this opportunity has been in a given stage.
            estimated_close_date: The date the opportunity is expected to be closed.
            stage_start_date: The date the opportunity stage started.
            gross_margin: Represents the net sales less the cost of goods and services sold.
            groups: List of groups that are associated to this opportunity entity.
            is_private: Indicates whether this opportunity is private
            acl: Access Levels
            open_date: The date the opportunity was opened.
            probability: The likelihood this opportunity will will be won by the close date.
            product_total: The total cost of the product or services.
            product: Comma-delimited list of product names.
            reason: Describes why the opportunity status changed.
            source: Describes the source of the opportunity.
            source_id: The external source id for the opportunity
            stage: The stage of the opportunity.
            status: This gets/sets the opportunity status (0 = Open, 1 = Won, 2 = Lost, or 3 = inactive).
            status_name: This displays the opportunity status name (Open, Won, Lost, or inactive).
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            total_per_company: The average total per associated company.
            total_per_contact: The average total per associated contact.
            total_per_group: The average total per associated group.
            weighted_total: The weight of the product.
            quickbooks_invoice_id: Quickbooks external Id to match record with quickbooks contact
            related_entities_resolver: If true: prevents related entities from serializing.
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
            url_template=self._server.default("/api/opportunities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[RFC3339DateTime | None]("actualCloseDate", actual_close_date),
                param[
                    list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
                ]("companies", companies),
                param[str | None]("competitor", competitor),
                param[str | None]("contactNames", contact_names),
                param[list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None](
                    "contacts", contacts
                ),
                param[str | None]("creator", creator),
                param[int | None]("daysOpen", days_open),
                param[int | None]("daysInStage", days_in_stage),
                param[RFC3339DateTime | None]("estimatedCloseDate", estimated_close_date),
                param[RFC3339DateTime | None]("stageStartDate", stage_start_date),
                param[float | None]("grossMargin", gross_margin),
                param[list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None](
                    "groups", groups
                ),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[RFC3339DateTime | None]("openDate", open_date),
                param[int | None]("probability", probability),
                param[float | None]("productTotal", product_total),
                param[str | None]("product", product),
                param[str | None]("reason", reason),
                param[str | None]("source", source),
                param[str | None]("sourceId", source_id),
                param[
                    (
                        ActWebApiModelsOpportunitiesStageVariantVthvwc
                        | ActWebApiModelsOpportunitiesStageVariantVthvwcDict
                        | None
                    )
                ]("stage", stage),
                param[StatusOpenOrStr | None]("status", status),
                param[str | None]("statusName", status_name),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[float | None]("totalPerCompany", total_per_company),
                param[float | None]("totalPerContact", total_per_contact),
                param[float | None]("totalPerGroup", total_per_group),
                param[float | None]("weightedTotal", weighted_total),
                param[str | None]("quickbooksInvoiceId", quickbooks_invoice_id),
                param[bool | None]("relatedEntitiesResolver", related_entities_resolver),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
            error_mapper=opportunities_post_opportunity_a5_efcd6_e_error_mapper,
            request_options=request_options,
        )

    def opportunities_put_associated_opportunities_to_company_9_e6_c3979(
        self,
        company_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        opportunities: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesPutAssociatedOpportunitiesToCompany9E6C3979ErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            phone_format: Phone formats: None: APC Local Format, E164: Internation Format
            opportunities: List of opportunity identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/companies/{companyId}/associated-opportunities"),
            path_params=[param[str]("companyId", company_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("opportunities", opportunities)),
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_put_associated_opportunities_to_company9_e6_c3979_error_mapper,
            request_options=request_options,
        )

    def opportunities_put_associated_opportunities_to_company_b42852_b2(
        self, company_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesPutAssociatedOpportunitiesToCompanyB42852B2ErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/companies/{companyId}/associated-opportunities/{opportunityId}"),
            path_params=[param[str]("companyId", company_id), param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_put_associated_opportunities_to_company_b42852_b2_error_mapper,
            request_options=request_options,
        )

    def opportunities_put_associated_opportunities_to_contact_11_f1253_c(
        self, contact_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesPutAssociatedOpportunitiesToContact11F1253CErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/associated-opportunities/{opportunityId}"),
            path_params=[param[str]("contactId", contact_id), param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_put_associated_opportunities_to_contact11_f1253_c_error_mapper,
            request_options=request_options,
        )

    def opportunities_put_associated_opportunities_to_contact_a692_e128(
        self,
        contact_id: str,
        *,
        opportunities: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesPutAssociatedOpportunitiesToContactA692E128ErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            opportunities: List of opportunity identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/associated-opportunities"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("opportunities", opportunities)),
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_put_associated_opportunities_to_contact_a692_e128_error_mapper,
            request_options=request_options,
        )

    def opportunities_put_associated_opportunities_to_group_1_af6_f015(
        self,
        group_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        opportunities: list[str] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesPutAssociatedOpportunitiesToGroup1Af6F015ErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            phone_format: Value sent with the request.
            opportunities: List of opportunity identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/groups/{groupId}/associated-opportunities"),
            path_params=[param[str]("groupId", group_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("opportunities", opportunities)),
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_put_associated_opportunities_to_group1_af6_f015_error_mapper,
            request_options=request_options,
        )

    def opportunities_put_associated_opportunities_to_group_5_bc8251_d(
        self, group_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesPutAssociatedOpportunitiesToGroup5Bc8251DErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/groups/{groupId}/associated-opportunities/{opportunityId}"),
            path_params=[param[str]("groupId", group_id), param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_put_associated_opportunities_to_group5_bc8251_d_error_mapper,
            request_options=request_options,
        )

    def opportunities_put_opportunity_accessors_9206_d7_e6(
        self,
        opportunity_id: str,
        *,
        type_: TypeOrStr | None = None,
        accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, OpportunitiesPutOpportunityAccessors9206D7E6ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            type_: Defines the entity's access level.
            accessors: The accessors that have been selected for limited access.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/{opportunityId}/access"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[TypeOrStr | None]("type", type_),
                param[list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None](
                    "accessors", accessors
                ),
            ),
            decoder=json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=opportunities_put_opportunity_accessors9206_d7_e6_error_mapper,
            request_options=request_options,
        )

    def opportunities_put_opportunity_process_2391_cbff(
        self,
        process_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        status: StatusActWebApiGroupsApiOrStr | None = None,
        stages_count: int | None = None,
        stages: (
            list[
                (
                    ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi
                    | ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict
                )
            ]
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi,
        OpportunitiesPutOpportunityProcess2391CbffErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            id_: Gets the unique identifier of the process.
            name: The name of the process.
            description: The description of the process.
            status: The description of the process.
            stages_count: Count of stages of current process
            stages: Customized stages for the new process
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/processes/{processId}"),
            path_params=[param[str]("processId", process_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[StatusActWebApiGroupsApiOrStr | None]("status", status),
                param[int | None]("stagesCount", stages_count),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi
                                | ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict
                            )
                        ]
                        | None
                    )
                ]("stages", stages),
            ),
            decoder=json_decoder[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi],
            error_mapper=opportunities_put_opportunity_process2391_cbff_error_mapper,
            request_options=request_options,
        )

    def opportunities_put_opportunity_product_9_e7_ea7_c6(
        self,
        opportunity_id_template: str,
        product_id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        discount: float | None = None,
        discount_price: float | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        opportunity_id: str | None = None,
        price: float | None = None,
        product_id: str | None = None,
        quantity: float | None = None,
        type_: str | None = None,
        total: float | None = None,
        is_quickbooks_product: bool | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsOpportunitiesOpportunityProduct, OpportunitiesPutOpportunityProduct9E7Ea7C6ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id_template: The unique identifier (id) for a given opportunity.
            product_id_template: The unique identifier (id) for a given opportunity product.
            id_: A unique identifier (id) for a given opportunity product.
            name: The name of the opportunity product.
            cost: The cost of the opportunity product.
            create_date: The date that the opportunity product was created.
            discount: The opportunity product's discounted percentage (ignore on updates).
            discount_price: The discounted price of the opportunity product.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            opportunity_id: A unique identifier (id) for a given opportunity.
            price: The price of the opportunity product.
            product_id: A unique identifier (id) for a given product.
            quantity: The quantity of opportunity products.
            type_: The quantity of opportunity products.
            total: The total pricie of the opportunity product (adjusted price * quantity).
            is_quickbooks_product: Define is product linked with Quickbooks Product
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
            url_template=self._server.default("/api/opportunities/{opportunityId}/products/{productId}"),
            path_params=[
                param[str]("opportunityId", opportunity_id_template),
                param[str]("productId", product_id_template),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[float | None]("cost", cost),
                param[RFC3339DateTime | None]("createDate", create_date),
                param[float | None]("discount", discount),
                param[float | None]("discountPrice", discount_price),
                param[RFC3339DateTime | None]("editDate", edit_date),
                param[str | None]("itemNumber", item_number),
                param[str | None]("opportunityID", opportunity_id),
                param[float | None]("price", price),
                param[str | None]("productID", product_id),
                param[float | None]("quantity", quantity),
                param[str | None]("type", type_),
                param[float | None]("total", total),
                param[bool | None]("isQuickbooksProduct", is_quickbooks_product),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsOpportunitiesOpportunityProduct],
            error_mapper=opportunities_put_opportunity_product9_e7_ea7_c6_error_mapper,
            request_options=request_options,
        )

    def opportunities_put_opportunity_stage_c1_a3196_d(
        self,
        stage_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        probability: int | None = None,
        number: int | None = None,
        process: (
            ActWebApiModelsOpportunitiesProcessVariantAziqqt
            | ActWebApiModelsOpportunitiesProcessVariantAziqqtDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi, OpportunitiesPutOpportunityStageC1A3196DErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            stage_id: The unique identifier (id) for a given process.
            id_: Gets the unique identifier of the stage.
            name: Gets/Sets the name of the stage.
            description: Gets/Sets the description of the stage.
            probability: Gets/Sets the probability of the stage.
            number: The order of the stage progresses throw the process lifecycle.
            process: Represents the current process for a given opportunity
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/stages/{stageId}"),
            path_params=[param[str]("stageId", stage_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[int | None]("probability", probability),
                param[int | None]("number", number),
                param[
                    (
                        ActWebApiModelsOpportunitiesProcessVariantAziqqt
                        | ActWebApiModelsOpportunitiesProcessVariantAziqqtDict
                        | None
                    )
                ]("process", process),
            ),
            decoder=json_decoder[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi],
            error_mapper=opportunities_put_opportunity_stage_c1_a3196_d_error_mapper,
            request_options=request_options,
        )

    def opportunities_put_opportunity_a7_a0_ec30(
        self,
        opportunity_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        actual_close_date: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        competitor: str | None = None,
        contact_names: str | None = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        creator: str | None = None,
        days_open: int | None = None,
        days_in_stage: int | None = None,
        estimated_close_date: RFC3339DateTime | None = None,
        stage_start_date: RFC3339DateTime | None = None,
        gross_margin: float | None = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        open_date: RFC3339DateTime | None = None,
        probability: int | None = None,
        product_total: float | None = None,
        product: str | None = None,
        reason: str | None = None,
        source: str | None = None,
        source_id: str | None = None,
        stage: (
            ActWebApiModelsOpportunitiesStageVariantVthvwc | ActWebApiModelsOpportunitiesStageVariantVthvwcDict | None
        ) = None,
        status: StatusOpenOrStr | None = None,
        status_name: str | None = None,
        import_date: RFC3339DateTime | None = None,
        total_per_company: float | None = None,
        total_per_contact: float | None = None,
        total_per_group: float | None = None,
        weighted_total: float | None = None,
        quickbooks_invoice_id: str | None = None,
        related_entities_resolver: bool | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi, OpportunitiesPutOpportunityA7A0Ec30ErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            id_: A unique identifier that represents a potential piece of business.
            name: The name of an opportunity.
            actual_close_date: The date that the opportunity as closed.
            companies: List of companies that are associated to this opportunity entity.
            competitor: Gets the name of the competitor for this opportunity.
            contact_names: The names of the contacts associated with this opportunity.
            contacts: List of contacts that are associated to this opportunity entity.
            creator: The name of the creator of this opportunity.
            days_open: The number of days this opportunity has been opened.
            days_in_stage: the number of days this opportunity has been in a given stage.
            estimated_close_date: The date the opportunity is expected to be closed.
            stage_start_date: The date the opportunity stage started.
            gross_margin: Represents the net sales less the cost of goods and services sold.
            groups: List of groups that are associated to this opportunity entity.
            is_private: Indicates whether this opportunity is private
            acl: Access Levels
            open_date: The date the opportunity was opened.
            probability: The likelihood this opportunity will will be won by the close date.
            product_total: The total cost of the product or services.
            product: Comma-delimited list of product names.
            reason: Describes why the opportunity status changed.
            source: Describes the source of the opportunity.
            source_id: The external source id for the opportunity
            stage: The stage of the opportunity.
            status: This gets/sets the opportunity status (0 = Open, 1 = Won, 2 = Lost, or 3 = inactive).
            status_name: This displays the opportunity status name (Open, Won, Lost, or inactive).
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            total_per_company: The average total per associated company.
            total_per_contact: The average total per associated contact.
            total_per_group: The average total per associated group.
            weighted_total: The weight of the product.
            quickbooks_invoice_id: Quickbooks external Id to match record with quickbooks contact
            related_entities_resolver: If true: prevents related entities from serializing.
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
            url_template=self._server.default("/api/opportunities/{opportunityId}"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[RFC3339DateTime | None]("actualCloseDate", actual_close_date),
                param[
                    list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
                ]("companies", companies),
                param[str | None]("competitor", competitor),
                param[str | None]("contactNames", contact_names),
                param[list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None](
                    "contacts", contacts
                ),
                param[str | None]("creator", creator),
                param[int | None]("daysOpen", days_open),
                param[int | None]("daysInStage", days_in_stage),
                param[RFC3339DateTime | None]("estimatedCloseDate", estimated_close_date),
                param[RFC3339DateTime | None]("stageStartDate", stage_start_date),
                param[float | None]("grossMargin", gross_margin),
                param[list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None](
                    "groups", groups
                ),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[RFC3339DateTime | None]("openDate", open_date),
                param[int | None]("probability", probability),
                param[float | None]("productTotal", product_total),
                param[str | None]("product", product),
                param[str | None]("reason", reason),
                param[str | None]("source", source),
                param[str | None]("sourceId", source_id),
                param[
                    (
                        ActWebApiModelsOpportunitiesStageVariantVthvwc
                        | ActWebApiModelsOpportunitiesStageVariantVthvwcDict
                        | None
                    )
                ]("stage", stage),
                param[StatusOpenOrStr | None]("status", status),
                param[str | None]("statusName", status_name),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[float | None]("totalPerCompany", total_per_company),
                param[float | None]("totalPerContact", total_per_contact),
                param[float | None]("totalPerGroup", total_per_group),
                param[float | None]("weightedTotal", weighted_total),
                param[str | None]("quickbooksInvoiceId", quickbooks_invoice_id),
                param[bool | None]("relatedEntitiesResolver", related_entities_resolver),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
            error_mapper=opportunities_put_opportunity_a7_a0_ec30_error_mapper,
            request_options=request_options,
        )


class AsyncOpportunitiesWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def opportunities_delete_associated_opportunities_from_company_041429_a2(
        self,
        company_id: str,
        *,
        opportunities: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], OpportunitiesDeleteAssociatedOpportunitiesFromCompany041429A2ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            opportunities: List of opportunity identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/companies/{companyId}/associated-opportunities"),
            path_params=[param[str]("companyId", company_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("opportunities", opportunities)),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=opportunities_delete_associated_opportunities_from_company041429_a2_error_mapper,
            request_options=request_options,
        )

    async def opportunities_delete_associated_opportunities_from_company_dbeae28_f(
        self, company_id: str, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], OpportunitiesDeleteAssociatedOpportunitiesFromCompanyDbeae28FErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/companies/{companyId}/associated-opportunities/{opportunityId}"),
            path_params=[param[str]("companyId", company_id), param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=opportunities_delete_associated_opportunities_from_company_dbeae28_f_error_mapper,
            request_options=request_options,
        )

    async def opportunities_delete_associated_opportunities_from_contact_5_c2_f219_c(
        self, contact_id: str, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], OpportunitiesDeleteAssociatedOpportunitiesFromContact5C2F219CErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/associated-opportunities/{opportunityId}"),
            path_params=[param[str]("contactId", contact_id), param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=opportunities_delete_associated_opportunities_from_contact5_c2_f219_c_error_mapper,
            request_options=request_options,
        )

    async def opportunities_delete_associated_opportunities_from_contact_73_bca205(
        self,
        contact_id: str,
        *,
        opportunities: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[dict[str, Any], OpportunitiesDeleteAssociatedOpportunitiesFromContact73Bca205ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            opportunities: List of opportunity identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/associated-opportunities"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("opportunities", opportunities)),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=opportunities_delete_associated_opportunities_from_contact73_bca205_error_mapper,
            request_options=request_options,
        )

    async def opportunities_delete_associated_opportunities_from_group_83_f48409(
        self,
        group_id: str,
        *,
        opportunities: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesDeleteAssociatedOpportunitiesFromGroup83F48409ErrorBody,
    ]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            opportunities: List of opportunity identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/groups/{groupId}/associated-opportunities"),
            path_params=[param[str]("groupId", group_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("opportunities", opportunities)),
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_delete_associated_opportunities_from_group83_f48409_error_mapper,
            request_options=request_options,
        )

    async def opportunities_delete_associated_opportunities_from_group_fdc315_ea(
        self, group_id: str, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesDeleteAssociatedOpportunitiesFromGroupFdc315EaErrorBody,
    ]:
        """Send a ``DELETE`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/groups/{groupId}/associated-opportunities/{opportunityId}"),
            path_params=[param[str]("groupId", group_id), param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_delete_associated_opportunities_from_group_fdc315_ea_error_mapper,
            request_options=request_options,
        )

    async def opportunities_delete_opportunity_process_97684_f2_c(
        self, process_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], OpportunitiesDeleteOpportunityProcess97684F2CErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/processes/{processId}"),
            path_params=[param[str]("processId", process_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=opportunities_delete_opportunity_process97684_f2_c_error_mapper,
            request_options=request_options,
        )

    async def opportunities_delete_opportunity_product_82_b0765_d(
        self, opportunity_id: str, product_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], OpportunitiesDeleteOpportunityProduct82B0765DErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            product_id: The unique identifier (id) for a given product that is associated with a opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/{opportunityId}/products/{productId}"),
            path_params=[param[str]("opportunityId", opportunity_id), param[str]("productId", product_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=opportunities_delete_opportunity_product82_b0765_d_error_mapper,
            request_options=request_options,
        )

    async def opportunities_delete_opportunity_stage_fbc359_ae(
        self, stage_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], OpportunitiesDeleteOpportunityStageFbc359AeErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            stage_id: The unique identifier (id) for a given stage.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/stages/{stageId}"),
            path_params=[param[str]("stageId", stage_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=opportunities_delete_opportunity_stage_fbc359_ae_error_mapper,
            request_options=request_options,
        )

    async def opportunities_delete_opportunity_c205_c3_a0(
        self, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], OpportunitiesDeleteOpportunityC205C3A0ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/opportunities/{opportunityId}"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=opportunities_delete_opportunity_c205_c3_a0_error_mapper,
            request_options=request_options,
        )

    async def opportunities_get_associated_opportunities_from_company_d898_e4_cf(
        self, company_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesGetAssociatedOpportunitiesFromCompanyD898E4CfErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/{companyId}/associated-opportunities"),
            path_params=[param[str]("companyId", company_id)],
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_associated_opportunities_from_company_d898_e4_cf_error_mapper,
            request_options=request_options,
        )

    async def opportunities_get_associated_opportunities_from_contact_dfc33_eae(
        self, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesGetAssociatedOpportunitiesFromContactDfc33EaeErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{contactId}/associated-opportunities"),
            path_params=[param[str]("contactId", contact_id)],
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_associated_opportunities_from_contact_dfc33_eae_error_mapper,
            request_options=request_options,
        )

    async def opportunities_get_associated_opportunities_from_custom_entity_caf7_b8_d5(
        self, entity_name: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesGetAssociatedOpportunitiesFromCustomEntityCaf7B8D5ErrorBody,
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
            url_template=self._server.default("/api/{entityName}/{id}/associated-opportunities"),
            path_params=[param[str]("entityName", entity_name), param[str]("id", id_)],
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_associated_opportunities_from_custom_entity_caf7_b8_d5_error_mapper,
            request_options=request_options,
        )

    async def opportunities_get_associated_opportunities_from_group_fdd26_ab8(
        self, group_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesGetAssociatedOpportunitiesFromGroupFdd26Ab8ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups/{groupId}/associated-opportunities"),
            path_params=[param[str]("groupId", group_id)],
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_associated_opportunities_from_group_fdd26_ab8_error_mapper,
            request_options=request_options,
        )

    async def opportunities_get_lookup_bee648_b9(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], RawError]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/lookup"),
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def opportunities_get_opportunities_dc941_a41(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesGetOpportunitiesDc941A41ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities"),
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_opportunities_dc941_a41_error_mapper,
            request_options=request_options,
        )

    async def opportunities_get_opportunity_access_level_8_d67555_d(
        self, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, OpportunitiesGetOpportunityAccessLevel8D67555DErrorBody]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier for the opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{opportunityId}/access"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            decoder=async_json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=opportunities_get_opportunity_access_level8_d67555_d_error_mapper,
            request_options=request_options,
        )

    async def opportunities_get_opportunity_list_cda0_cd53(
        self, ids: list[str], *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesGetOpportunityListCda0Cd53ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            ids: An array of unique identifier (id) for a given tasks.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity-lists"),
            query_params=[param[list[str]]("ids", ids)],
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_opportunity_list_cda0_cd53_error_mapper,
            request_options=request_options,
        )

    async def opportunities_get_opportunity_process_d2_caf9_ee(
        self, process_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi,
        OpportunitiesGetOpportunityProcessD2Caf9EeErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/processes/{processId}"),
            path_params=[param[str]("processId", process_id)],
            decoder=async_json_decoder[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi],
            error_mapper=opportunities_get_opportunity_process_d2_caf9_ee_error_mapper,
            request_options=request_options,
        )

    async def opportunities_get_opportunity_processes_5865_e751(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi],
        OpportunitiesGetOpportunityProcesses5865E751ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/processes"),
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_opportunity_processes5865_e751_error_mapper,
            request_options=request_options,
        )

    async def opportunities_get_opportunity_product_b07_eb976(
        self, opportunity_id: str, product_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsOpportunitiesOpportunityProduct, OpportunitiesGetOpportunityProductB07Eb976ErrorBody]:
        """Send a ``GET`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            product_id: The unique identifier (id) for a given opportunity product.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{opportunityId}/products/{productId}"),
            path_params=[param[str]("opportunityId", opportunity_id), param[str]("productId", product_id)],
            decoder=async_json_decoder[ActWebApiModelsOpportunitiesOpportunityProduct],
            error_mapper=opportunities_get_opportunity_product_b07_eb976_error_mapper,
            request_options=request_options,
        )

    async def opportunities_get_opportunity_products_8_e133_cee(
        self, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityProduct], OpportunitiesGetOpportunityProducts8E133CeeErrorBody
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
            url_template=self._server.default("/api/opportunities/{opportunityId}/products"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesOpportunityProduct]],
            error_mapper=opportunities_get_opportunity_products8_e133_cee_error_mapper,
            request_options=request_options,
        )

    async def opportunities_get_opportunity_stage_acc53_b3_a(
        self, stage_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi, OpportunitiesGetOpportunityStageAcc53B3AErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            stage_id: The unique identifier (id) for a given stage.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/stages/{stageId}"),
            path_params=[param[str]("stageId", stage_id)],
            decoder=async_json_decoder[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi],
            error_mapper=opportunities_get_opportunity_stage_acc53_b3_a_error_mapper,
            request_options=request_options,
        )

    async def opportunities_get_opportunity_stages_by_process_b86_a73_fe(
        self, process_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi],
        OpportunitiesGetOpportunityStagesByProcessB86A73FeErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/processes/{processId}/stages"),
            path_params=[param[str]("processId", process_id)],
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_opportunity_stages_by_process_b86_a73_fe_error_mapper,
            request_options=request_options,
        )

    async def opportunities_get_opportunity_stages_6_d9_c2133(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi],
        OpportunitiesGetOpportunityStages6D9C2133ErrorBody,
    ]:
        """Send a ``GET`` request.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/stages"),
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi]],
            error_mapper=opportunities_get_opportunity_stages6_d9_c2133_error_mapper,
            request_options=request_options,
        )

    async def opportunities_get_opportunity_e0756909(
        self, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi, OpportunitiesGetOpportunityE0756909ErrorBody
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
            url_template=self._server.default("/api/opportunities/{opportunityId}"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            decoder=async_json_decoder[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
            error_mapper=opportunities_get_opportunity_e0756909_error_mapper,
            request_options=request_options,
        )

    async def opportunities_patch_opportunity_process_06_a5_ec19(
        self,
        process_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        status: StatusActWebApiGroupsApiOrStr | None = None,
        stages_count: int | None = None,
        stages: (
            list[
                (
                    ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi
                    | ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict
                )
            ]
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi,
        OpportunitiesPatchOpportunityProcess06A5Ec19ErrorBody,
    ]:
        """Send a ``PATCH`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            id_: Gets the unique identifier of the process.
            name: The name of the process.
            description: The description of the process.
            status: The description of the process.
            stages_count: Count of stages of current process
            stages: Customized stages for the new process
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/opportunities/processes/{processId}"),
            path_params=[param[str]("processId", process_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[StatusActWebApiGroupsApiOrStr | None]("status", status),
                param[int | None]("stagesCount", stages_count),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi
                                | ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict
                            )
                        ]
                        | None
                    )
                ]("stages", stages),
            ),
            decoder=async_json_decoder[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi],
            error_mapper=opportunities_patch_opportunity_process06_a5_ec19_error_mapper,
            request_options=request_options,
        )

    async def opportunities_patch_opportunity_product_647_e55_bb(
        self,
        opportunity_id_template: str,
        product_id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        discount: float | None = None,
        discount_price: float | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        opportunity_id: str | None = None,
        price: float | None = None,
        product_id: str | None = None,
        quantity: float | None = None,
        type_: str | None = None,
        total: float | None = None,
        is_quickbooks_product: bool | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesOpportunityProduct, OpportunitiesPatchOpportunityProduct647E55BbErrorBody
    ]:
        """Send a ``PATCH`` request.

        Args:
            opportunity_id_template: The unique identifier (id) for a given opportunity.
            product_id_template: The unique identifier (id) for a given opportunity product.
            id_: A unique identifier (id) for a given opportunity product.
            name: The name of the opportunity product.
            cost: The cost of the opportunity product.
            create_date: The date that the opportunity product was created.
            discount: The opportunity product's discounted percentage (ignore on updates).
            discount_price: The discounted price of the opportunity product.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            opportunity_id: A unique identifier (id) for a given opportunity.
            price: The price of the opportunity product.
            product_id: A unique identifier (id) for a given product.
            quantity: The quantity of opportunity products.
            type_: The quantity of opportunity products.
            total: The total pricie of the opportunity product (adjusted price * quantity).
            is_quickbooks_product: Define is product linked with Quickbooks Product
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
            url_template=self._server.default("/api/opportunities/{opportunityId}/products/{productId}"),
            path_params=[
                param[str]("opportunityId", opportunity_id_template),
                param[str]("productId", product_id_template),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[float | None]("cost", cost),
                param[RFC3339DateTime | None]("createDate", create_date),
                param[float | None]("discount", discount),
                param[float | None]("discountPrice", discount_price),
                param[RFC3339DateTime | None]("editDate", edit_date),
                param[str | None]("itemNumber", item_number),
                param[str | None]("opportunityID", opportunity_id),
                param[float | None]("price", price),
                param[str | None]("productID", product_id),
                param[float | None]("quantity", quantity),
                param[str | None]("type", type_),
                param[float | None]("total", total),
                param[bool | None]("isQuickbooksProduct", is_quickbooks_product),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsOpportunitiesOpportunityProduct],
            error_mapper=opportunities_patch_opportunity_product647_e55_bb_error_mapper,
            request_options=request_options,
        )

    async def opportunities_patch_opportunity_stage_33_fd1_f55(
        self,
        stage_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        probability: int | None = None,
        number: int | None = None,
        process: (
            ActWebApiModelsOpportunitiesProcessVariantAziqqt
            | ActWebApiModelsOpportunitiesProcessVariantAziqqtDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi, OpportunitiesPatchOpportunityStage33Fd1F55ErrorBody
    ]:
        """Send a ``PATCH`` request.

        Args:
            stage_id: The unique identifier (id) for a given stage.
            id_: Gets the unique identifier of the stage.
            name: Gets/Sets the name of the stage.
            description: Gets/Sets the description of the stage.
            probability: Gets/Sets the probability of the stage.
            number: The order of the stage progresses throw the process lifecycle.
            process: Represents the current process for a given opportunity
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/opportunities/stages/{stageId}"),
            path_params=[param[str]("stageId", stage_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[int | None]("probability", probability),
                param[int | None]("number", number),
                param[
                    (
                        ActWebApiModelsOpportunitiesProcessVariantAziqqt
                        | ActWebApiModelsOpportunitiesProcessVariantAziqqtDict
                        | None
                    )
                ]("process", process),
            ),
            decoder=async_json_decoder[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi],
            error_mapper=opportunities_patch_opportunity_stage33_fd1_f55_error_mapper,
            request_options=request_options,
        )

    async def opportunities_patch_opportunity_254_e3997(
        self,
        opportunity_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        actual_close_date: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        competitor: str | None = None,
        contact_names: str | None = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        creator: str | None = None,
        days_open: int | None = None,
        days_in_stage: int | None = None,
        estimated_close_date: RFC3339DateTime | None = None,
        stage_start_date: RFC3339DateTime | None = None,
        gross_margin: float | None = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        open_date: RFC3339DateTime | None = None,
        probability: int | None = None,
        product_total: float | None = None,
        product: str | None = None,
        reason: str | None = None,
        source: str | None = None,
        source_id: str | None = None,
        stage: (
            ActWebApiModelsOpportunitiesStageVariantVthvwc | ActWebApiModelsOpportunitiesStageVariantVthvwcDict | None
        ) = None,
        status: StatusOpenOrStr | None = None,
        status_name: str | None = None,
        import_date: RFC3339DateTime | None = None,
        total_per_company: float | None = None,
        total_per_contact: float | None = None,
        total_per_group: float | None = None,
        weighted_total: float | None = None,
        quickbooks_invoice_id: str | None = None,
        related_entities_resolver: bool | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi, OpportunitiesPatchOpportunity254E3997ErrorBody
    ]:
        """Send a ``PATCH`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            id_: A unique identifier that represents a potential piece of business.
            name: The name of an opportunity.
            actual_close_date: The date that the opportunity as closed.
            companies: List of companies that are associated to this opportunity entity.
            competitor: Gets the name of the competitor for this opportunity.
            contact_names: The names of the contacts associated with this opportunity.
            contacts: List of contacts that are associated to this opportunity entity.
            creator: The name of the creator of this opportunity.
            days_open: The number of days this opportunity has been opened.
            days_in_stage: the number of days this opportunity has been in a given stage.
            estimated_close_date: The date the opportunity is expected to be closed.
            stage_start_date: The date the opportunity stage started.
            gross_margin: Represents the net sales less the cost of goods and services sold.
            groups: List of groups that are associated to this opportunity entity.
            is_private: Indicates whether this opportunity is private
            acl: Access Levels
            open_date: The date the opportunity was opened.
            probability: The likelihood this opportunity will will be won by the close date.
            product_total: The total cost of the product or services.
            product: Comma-delimited list of product names.
            reason: Describes why the opportunity status changed.
            source: Describes the source of the opportunity.
            source_id: The external source id for the opportunity
            stage: The stage of the opportunity.
            status: This gets/sets the opportunity status (0 = Open, 1 = Won, 2 = Lost, or 3 = inactive).
            status_name: This displays the opportunity status name (Open, Won, Lost, or inactive).
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            total_per_company: The average total per associated company.
            total_per_contact: The average total per associated contact.
            total_per_group: The average total per associated group.
            weighted_total: The weight of the product.
            quickbooks_invoice_id: Quickbooks external Id to match record with quickbooks contact
            related_entities_resolver: If true: prevents related entities from serializing.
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
            url_template=self._server.default("/api/opportunities/{opportunityId}"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[RFC3339DateTime | None]("actualCloseDate", actual_close_date),
                param[
                    list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
                ]("companies", companies),
                param[str | None]("competitor", competitor),
                param[str | None]("contactNames", contact_names),
                param[list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None](
                    "contacts", contacts
                ),
                param[str | None]("creator", creator),
                param[int | None]("daysOpen", days_open),
                param[int | None]("daysInStage", days_in_stage),
                param[RFC3339DateTime | None]("estimatedCloseDate", estimated_close_date),
                param[RFC3339DateTime | None]("stageStartDate", stage_start_date),
                param[float | None]("grossMargin", gross_margin),
                param[list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None](
                    "groups", groups
                ),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[RFC3339DateTime | None]("openDate", open_date),
                param[int | None]("probability", probability),
                param[float | None]("productTotal", product_total),
                param[str | None]("product", product),
                param[str | None]("reason", reason),
                param[str | None]("source", source),
                param[str | None]("sourceId", source_id),
                param[
                    (
                        ActWebApiModelsOpportunitiesStageVariantVthvwc
                        | ActWebApiModelsOpportunitiesStageVariantVthvwcDict
                        | None
                    )
                ]("stage", stage),
                param[StatusOpenOrStr | None]("status", status),
                param[str | None]("statusName", status_name),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[float | None]("totalPerCompany", total_per_company),
                param[float | None]("totalPerContact", total_per_contact),
                param[float | None]("totalPerGroup", total_per_group),
                param[float | None]("weightedTotal", weighted_total),
                param[str | None]("quickbooksInvoiceId", quickbooks_invoice_id),
                param[bool | None]("relatedEntitiesResolver", related_entities_resolver),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
            error_mapper=opportunities_patch_opportunity254_e3997_error_mapper,
            request_options=request_options,
        )

    async def opportunities_post_opportunity_process_4_f592_a0_c(
        self,
        *,
        name: str | None = None,
        status: StatusVariantHzilgyOrStr | None = None,
        description: str | None = None,
        stages: list[ActWebApiModelsOpportunitiesStageInfo | ActWebApiModelsOpportunitiesStageInfoDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsOpportunitiesProcessRequest, OpportunitiesPostOpportunityProcess4F592A0CErrorBody]:
        """Send a ``POST`` request.

        Args:
            name: The name of the process.
            status: Value sent with the request.
            description: The description of the process.
            stages: Customized stages for the new process.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/opportunities/processes"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("name", name),
                param[StatusVariantHzilgyOrStr | None]("status", status),
                param[str | None]("description", description),
                param[list[ActWebApiModelsOpportunitiesStageInfo | ActWebApiModelsOpportunitiesStageInfoDict] | None](
                    "stages", stages
                ),
            ),
            decoder=async_json_decoder[ActWebApiModelsOpportunitiesProcessRequest],
            error_mapper=opportunities_post_opportunity_process4_f592_a0_c_error_mapper,
            request_options=request_options,
        )

    async def opportunities_post_opportunity_product_128_dc173(
        self,
        opportunity_id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        discount: float | None = None,
        discount_price: float | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        opportunity_id: str | None = None,
        price: float | None = None,
        product_id: str | None = None,
        quantity: float | None = None,
        type_: str | None = None,
        total: float | None = None,
        is_quickbooks_product: bool | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesOpportunityProduct, OpportunitiesPostOpportunityProduct128Dc173ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            opportunity_id_template: The unique identifier (id) for a given opportunity.
            id_: A unique identifier (id) for a given opportunity product.
            name: The name of the opportunity product.
            cost: The cost of the opportunity product.
            create_date: The date that the opportunity product was created.
            discount: The opportunity product's discounted percentage (ignore on updates).
            discount_price: The discounted price of the opportunity product.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            opportunity_id: A unique identifier (id) for a given opportunity.
            price: The price of the opportunity product.
            product_id: A unique identifier (id) for a given product.
            quantity: The quantity of opportunity products.
            type_: The quantity of opportunity products.
            total: The total pricie of the opportunity product (adjusted price * quantity).
            is_quickbooks_product: Define is product linked with Quickbooks Product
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
            url_template=self._server.default("/api/opportunities/{opportunityId}/products"),
            path_params=[param[str]("opportunityId", opportunity_id_template)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[float | None]("cost", cost),
                param[RFC3339DateTime | None]("createDate", create_date),
                param[float | None]("discount", discount),
                param[float | None]("discountPrice", discount_price),
                param[RFC3339DateTime | None]("editDate", edit_date),
                param[str | None]("itemNumber", item_number),
                param[str | None]("opportunityID", opportunity_id),
                param[float | None]("price", price),
                param[str | None]("productID", product_id),
                param[float | None]("quantity", quantity),
                param[str | None]("type", type_),
                param[float | None]("total", total),
                param[bool | None]("isQuickbooksProduct", is_quickbooks_product),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsOpportunitiesOpportunityProduct],
            error_mapper=opportunities_post_opportunity_product128_dc173_error_mapper,
            request_options=request_options,
        )

    async def opportunities_post_opportunity_stage_b14_f6438(
        self,
        process_id: str,
        *,
        name: str | None = None,
        description: str | None = None,
        probability: int | None = None,
        number: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi, OpportunitiesPostOpportunityStageB14F6438ErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            name: The name of the stage.
            description: The description of the stage.
            probability: The probability of the stage.
            number: The order of the stage progresses throw the process lifecycle.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/opportunities/processes/{processId}/stages"),
            path_params=[param[str]("processId", process_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[int | None]("probability", probability),
                param[int | None]("number", number),
            ),
            decoder=async_json_decoder[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi],
            error_mapper=opportunities_post_opportunity_stage_b14_f6438_error_mapper,
            request_options=request_options,
        )

    async def opportunities_post_opportunity_a5_efcd6_e(
        self,
        *,
        id_: str | None = None,
        name: str | None = None,
        actual_close_date: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        competitor: str | None = None,
        contact_names: str | None = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        creator: str | None = None,
        days_open: int | None = None,
        days_in_stage: int | None = None,
        estimated_close_date: RFC3339DateTime | None = None,
        stage_start_date: RFC3339DateTime | None = None,
        gross_margin: float | None = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        open_date: RFC3339DateTime | None = None,
        probability: int | None = None,
        product_total: float | None = None,
        product: str | None = None,
        reason: str | None = None,
        source: str | None = None,
        source_id: str | None = None,
        stage: (
            ActWebApiModelsOpportunitiesStageVariantVthvwc | ActWebApiModelsOpportunitiesStageVariantVthvwcDict | None
        ) = None,
        status: StatusOpenOrStr | None = None,
        status_name: str | None = None,
        import_date: RFC3339DateTime | None = None,
        total_per_company: float | None = None,
        total_per_contact: float | None = None,
        total_per_group: float | None = None,
        weighted_total: float | None = None,
        quickbooks_invoice_id: str | None = None,
        related_entities_resolver: bool | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi, OpportunitiesPostOpportunityA5Efcd6EErrorBody
    ]:
        """Send a ``POST`` request.

        Args:
            id_: A unique identifier that represents a potential piece of business.
            name: The name of an opportunity.
            actual_close_date: The date that the opportunity as closed.
            companies: List of companies that are associated to this opportunity entity.
            competitor: Gets the name of the competitor for this opportunity.
            contact_names: The names of the contacts associated with this opportunity.
            contacts: List of contacts that are associated to this opportunity entity.
            creator: The name of the creator of this opportunity.
            days_open: The number of days this opportunity has been opened.
            days_in_stage: the number of days this opportunity has been in a given stage.
            estimated_close_date: The date the opportunity is expected to be closed.
            stage_start_date: The date the opportunity stage started.
            gross_margin: Represents the net sales less the cost of goods and services sold.
            groups: List of groups that are associated to this opportunity entity.
            is_private: Indicates whether this opportunity is private
            acl: Access Levels
            open_date: The date the opportunity was opened.
            probability: The likelihood this opportunity will will be won by the close date.
            product_total: The total cost of the product or services.
            product: Comma-delimited list of product names.
            reason: Describes why the opportunity status changed.
            source: Describes the source of the opportunity.
            source_id: The external source id for the opportunity
            stage: The stage of the opportunity.
            status: This gets/sets the opportunity status (0 = Open, 1 = Won, 2 = Lost, or 3 = inactive).
            status_name: This displays the opportunity status name (Open, Won, Lost, or inactive).
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            total_per_company: The average total per associated company.
            total_per_contact: The average total per associated contact.
            total_per_group: The average total per associated group.
            weighted_total: The weight of the product.
            quickbooks_invoice_id: Quickbooks external Id to match record with quickbooks contact
            related_entities_resolver: If true: prevents related entities from serializing.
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
            url_template=self._server.default("/api/opportunities"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[RFC3339DateTime | None]("actualCloseDate", actual_close_date),
                param[
                    list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
                ]("companies", companies),
                param[str | None]("competitor", competitor),
                param[str | None]("contactNames", contact_names),
                param[list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None](
                    "contacts", contacts
                ),
                param[str | None]("creator", creator),
                param[int | None]("daysOpen", days_open),
                param[int | None]("daysInStage", days_in_stage),
                param[RFC3339DateTime | None]("estimatedCloseDate", estimated_close_date),
                param[RFC3339DateTime | None]("stageStartDate", stage_start_date),
                param[float | None]("grossMargin", gross_margin),
                param[list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None](
                    "groups", groups
                ),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[RFC3339DateTime | None]("openDate", open_date),
                param[int | None]("probability", probability),
                param[float | None]("productTotal", product_total),
                param[str | None]("product", product),
                param[str | None]("reason", reason),
                param[str | None]("source", source),
                param[str | None]("sourceId", source_id),
                param[
                    (
                        ActWebApiModelsOpportunitiesStageVariantVthvwc
                        | ActWebApiModelsOpportunitiesStageVariantVthvwcDict
                        | None
                    )
                ]("stage", stage),
                param[StatusOpenOrStr | None]("status", status),
                param[str | None]("statusName", status_name),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[float | None]("totalPerCompany", total_per_company),
                param[float | None]("totalPerContact", total_per_contact),
                param[float | None]("totalPerGroup", total_per_group),
                param[float | None]("weightedTotal", weighted_total),
                param[str | None]("quickbooksInvoiceId", quickbooks_invoice_id),
                param[bool | None]("relatedEntitiesResolver", related_entities_resolver),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
            error_mapper=opportunities_post_opportunity_a5_efcd6_e_error_mapper,
            request_options=request_options,
        )

    async def opportunities_put_associated_opportunities_to_company_9_e6_c3979(
        self,
        company_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        opportunities: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesPutAssociatedOpportunitiesToCompany9E6C3979ErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            phone_format: Phone formats: None: APC Local Format, E164: Internation Format
            opportunities: List of opportunity identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/companies/{companyId}/associated-opportunities"),
            path_params=[param[str]("companyId", company_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("opportunities", opportunities)),
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_put_associated_opportunities_to_company9_e6_c3979_error_mapper,
            request_options=request_options,
        )

    async def opportunities_put_associated_opportunities_to_company_b42852_b2(
        self, company_id: str, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesPutAssociatedOpportunitiesToCompanyB42852B2ErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            company_id: The unique identifier (id) for a given company.
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/companies/{companyId}/associated-opportunities/{opportunityId}"),
            path_params=[param[str]("companyId", company_id), param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_put_associated_opportunities_to_company_b42852_b2_error_mapper,
            request_options=request_options,
        )

    async def opportunities_put_associated_opportunities_to_contact_11_f1253_c(
        self, contact_id: str, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesPutAssociatedOpportunitiesToContact11F1253CErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/associated-opportunities/{opportunityId}"),
            path_params=[param[str]("contactId", contact_id), param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_put_associated_opportunities_to_contact11_f1253_c_error_mapper,
            request_options=request_options,
        )

    async def opportunities_put_associated_opportunities_to_contact_a692_e128(
        self,
        contact_id: str,
        *,
        opportunities: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesPutAssociatedOpportunitiesToContactA692E128ErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier (id) for a given contact.
            opportunities: List of opportunity identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/associated-opportunities"),
            path_params=[param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("opportunities", opportunities)),
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_put_associated_opportunities_to_contact_a692_e128_error_mapper,
            request_options=request_options,
        )

    async def opportunities_put_associated_opportunities_to_group_1_af6_f015(
        self,
        group_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        opportunities: list[str] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesPutAssociatedOpportunitiesToGroup1Af6F015ErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            phone_format: Value sent with the request.
            opportunities: List of opportunity identifiers.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/groups/{groupId}/associated-opportunities"),
            path_params=[param[str]("groupId", group_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[list[str] | None]("opportunities", opportunities)),
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_put_associated_opportunities_to_group1_af6_f015_error_mapper,
            request_options=request_options,
        )

    async def opportunities_put_associated_opportunities_to_group_5_bc8251_d(
        self, group_id: str, opportunity_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[
        list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
        OpportunitiesPutAssociatedOpportunitiesToGroup5Bc8251DErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            group_id: The unique identifier (id) for a given group.
            opportunity_id: The unique identifier (id) for a given opportunity.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/groups/{groupId}/associated-opportunities/{opportunityId}"),
            path_params=[param[str]("groupId", group_id), param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]],
            error_mapper=opportunities_put_associated_opportunities_to_group5_bc8251_d_error_mapper,
            request_options=request_options,
        )

    async def opportunities_put_opportunity_accessors_9206_d7_e6(
        self,
        opportunity_id: str,
        *,
        type_: TypeOrStr | None = None,
        accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsAccessLevel, OpportunitiesPutOpportunityAccessors9206D7E6ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            type_: Defines the entity's access level.
            accessors: The accessors that have been selected for limited access.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/{opportunityId}/access"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[TypeOrStr | None]("type", type_),
                param[list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None](
                    "accessors", accessors
                ),
            ),
            decoder=async_json_decoder[ActWebApiModelsContactsAccessLevel],
            error_mapper=opportunities_put_opportunity_accessors9206_d7_e6_error_mapper,
            request_options=request_options,
        )

    async def opportunities_put_opportunity_process_2391_cbff(
        self,
        process_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        status: StatusActWebApiGroupsApiOrStr | None = None,
        stages_count: int | None = None,
        stages: (
            list[
                (
                    ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi
                    | ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict
                )
            ]
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi,
        OpportunitiesPutOpportunityProcess2391CbffErrorBody,
    ]:
        """Send a ``PUT`` request.

        Args:
            process_id: The unique identifier (id) for a given process.
            id_: Gets the unique identifier of the process.
            name: The name of the process.
            description: The description of the process.
            status: The description of the process.
            stages_count: Count of stages of current process
            stages: Customized stages for the new process
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/processes/{processId}"),
            path_params=[param[str]("processId", process_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[StatusActWebApiGroupsApiOrStr | None]("status", status),
                param[int | None]("stagesCount", stages_count),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi
                                | ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict
                            )
                        ]
                        | None
                    )
                ]("stages", stages),
            ),
            decoder=async_json_decoder[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi],
            error_mapper=opportunities_put_opportunity_process2391_cbff_error_mapper,
            request_options=request_options,
        )

    async def opportunities_put_opportunity_product_9_e7_ea7_c6(
        self,
        opportunity_id_template: str,
        product_id_template: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        cost: float | None = None,
        create_date: RFC3339DateTime | None = None,
        discount: float | None = None,
        discount_price: float | None = None,
        edit_date: RFC3339DateTime | None = None,
        item_number: str | None = None,
        opportunity_id: str | None = None,
        price: float | None = None,
        product_id: str | None = None,
        quantity: float | None = None,
        type_: str | None = None,
        total: float | None = None,
        is_quickbooks_product: bool | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsOpportunitiesOpportunityProduct, OpportunitiesPutOpportunityProduct9E7Ea7C6ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id_template: The unique identifier (id) for a given opportunity.
            product_id_template: The unique identifier (id) for a given opportunity product.
            id_: A unique identifier (id) for a given opportunity product.
            name: The name of the opportunity product.
            cost: The cost of the opportunity product.
            create_date: The date that the opportunity product was created.
            discount: The opportunity product's discounted percentage (ignore on updates).
            discount_price: The discounted price of the opportunity product.
            edit_date: The date that the opportunity product was lasted modified.
            item_number: A item number assigned to this opportunity product.
            opportunity_id: A unique identifier (id) for a given opportunity.
            price: The price of the opportunity product.
            product_id: A unique identifier (id) for a given product.
            quantity: The quantity of opportunity products.
            type_: The quantity of opportunity products.
            total: The total pricie of the opportunity product (adjusted price * quantity).
            is_quickbooks_product: Define is product linked with Quickbooks Product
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
            url_template=self._server.default("/api/opportunities/{opportunityId}/products/{productId}"),
            path_params=[
                param[str]("opportunityId", opportunity_id_template),
                param[str]("productId", product_id_template),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[float | None]("cost", cost),
                param[RFC3339DateTime | None]("createDate", create_date),
                param[float | None]("discount", discount),
                param[float | None]("discountPrice", discount_price),
                param[RFC3339DateTime | None]("editDate", edit_date),
                param[str | None]("itemNumber", item_number),
                param[str | None]("opportunityID", opportunity_id),
                param[float | None]("price", price),
                param[str | None]("productID", product_id),
                param[float | None]("quantity", quantity),
                param[str | None]("type", type_),
                param[float | None]("total", total),
                param[bool | None]("isQuickbooksProduct", is_quickbooks_product),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsOpportunitiesOpportunityProduct],
            error_mapper=opportunities_put_opportunity_product9_e7_ea7_c6_error_mapper,
            request_options=request_options,
        )

    async def opportunities_put_opportunity_stage_c1_a3196_d(
        self,
        stage_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        description: str | None = None,
        probability: int | None = None,
        number: int | None = None,
        process: (
            ActWebApiModelsOpportunitiesProcessVariantAziqqt
            | ActWebApiModelsOpportunitiesProcessVariantAziqqtDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi, OpportunitiesPutOpportunityStageC1A3196DErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            stage_id: The unique identifier (id) for a given process.
            id_: Gets the unique identifier of the stage.
            name: Gets/Sets the name of the stage.
            description: Gets/Sets the description of the stage.
            probability: Gets/Sets the probability of the stage.
            number: The order of the stage progresses throw the process lifecycle.
            process: Represents the current process for a given opportunity
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/opportunities/stages/{stageId}"),
            path_params=[param[str]("stageId", stage_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[str | None]("description", description),
                param[int | None]("probability", probability),
                param[int | None]("number", number),
                param[
                    (
                        ActWebApiModelsOpportunitiesProcessVariantAziqqt
                        | ActWebApiModelsOpportunitiesProcessVariantAziqqtDict
                        | None
                    )
                ]("process", process),
            ),
            decoder=async_json_decoder[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi],
            error_mapper=opportunities_put_opportunity_stage_c1_a3196_d_error_mapper,
            request_options=request_options,
        )

    async def opportunities_put_opportunity_a7_a0_ec30(
        self,
        opportunity_id: str,
        *,
        id_: str | None = None,
        name: str | None = None,
        actual_close_date: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        competitor: str | None = None,
        contact_names: str | None = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        creator: str | None = None,
        days_open: int | None = None,
        days_in_stage: int | None = None,
        estimated_close_date: RFC3339DateTime | None = None,
        stage_start_date: RFC3339DateTime | None = None,
        gross_margin: float | None = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        is_private: bool | None = None,
        acl: str | None = None,
        open_date: RFC3339DateTime | None = None,
        probability: int | None = None,
        product_total: float | None = None,
        product: str | None = None,
        reason: str | None = None,
        source: str | None = None,
        source_id: str | None = None,
        stage: (
            ActWebApiModelsOpportunitiesStageVariantVthvwc | ActWebApiModelsOpportunitiesStageVariantVthvwcDict | None
        ) = None,
        status: StatusOpenOrStr | None = None,
        status_name: str | None = None,
        import_date: RFC3339DateTime | None = None,
        total_per_company: float | None = None,
        total_per_contact: float | None = None,
        total_per_group: float | None = None,
        weighted_total: float | None = None,
        quickbooks_invoice_id: str | None = None,
        related_entities_resolver: bool | None = None,
        record_manager_id: str | None = None,
        custom_fields: dict[str, dict[str, Any]] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi, OpportunitiesPutOpportunityA7A0Ec30ErrorBody
    ]:
        """Send a ``PUT`` request.

        Args:
            opportunity_id: The unique identifier (id) for a given opportunity.
            id_: A unique identifier that represents a potential piece of business.
            name: The name of an opportunity.
            actual_close_date: The date that the opportunity as closed.
            companies: List of companies that are associated to this opportunity entity.
            competitor: Gets the name of the competitor for this opportunity.
            contact_names: The names of the contacts associated with this opportunity.
            contacts: List of contacts that are associated to this opportunity entity.
            creator: The name of the creator of this opportunity.
            days_open: The number of days this opportunity has been opened.
            days_in_stage: the number of days this opportunity has been in a given stage.
            estimated_close_date: The date the opportunity is expected to be closed.
            stage_start_date: The date the opportunity stage started.
            gross_margin: Represents the net sales less the cost of goods and services sold.
            groups: List of groups that are associated to this opportunity entity.
            is_private: Indicates whether this opportunity is private
            acl: Access Levels
            open_date: The date the opportunity was opened.
            probability: The likelihood this opportunity will will be won by the close date.
            product_total: The total cost of the product or services.
            product: Comma-delimited list of product names.
            reason: Describes why the opportunity status changed.
            source: Describes the source of the opportunity.
            source_id: The external source id for the opportunity
            stage: The stage of the opportunity.
            status: This gets/sets the opportunity status (0 = Open, 1 = Won, 2 = Lost, or 3 = inactive).
            status_name: This displays the opportunity status name (Open, Won, Lost, or inactive).
            import_date: This readonly property displays the date that the opportunity was imported into the system.
            total_per_company: The average total per associated company.
            total_per_contact: The average total per associated contact.
            total_per_group: The average total per associated group.
            weighted_total: The weight of the product.
            quickbooks_invoice_id: Quickbooks external Id to match record with quickbooks contact
            related_entities_resolver: If true: prevents related entities from serializing.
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
            url_template=self._server.default("/api/opportunities/{opportunityId}"),
            path_params=[param[str]("opportunityId", opportunity_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("name", name),
                param[RFC3339DateTime | None]("actualCloseDate", actual_close_date),
                param[
                    list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
                ]("companies", companies),
                param[str | None]("competitor", competitor),
                param[str | None]("contactNames", contact_names),
                param[list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None](
                    "contacts", contacts
                ),
                param[str | None]("creator", creator),
                param[int | None]("daysOpen", days_open),
                param[int | None]("daysInStage", days_in_stage),
                param[RFC3339DateTime | None]("estimatedCloseDate", estimated_close_date),
                param[RFC3339DateTime | None]("stageStartDate", stage_start_date),
                param[float | None]("grossMargin", gross_margin),
                param[list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None](
                    "groups", groups
                ),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("acl", acl),
                param[RFC3339DateTime | None]("openDate", open_date),
                param[int | None]("probability", probability),
                param[float | None]("productTotal", product_total),
                param[str | None]("product", product),
                param[str | None]("reason", reason),
                param[str | None]("source", source),
                param[str | None]("sourceId", source_id),
                param[
                    (
                        ActWebApiModelsOpportunitiesStageVariantVthvwc
                        | ActWebApiModelsOpportunitiesStageVariantVthvwcDict
                        | None
                    )
                ]("stage", stage),
                param[StatusOpenOrStr | None]("status", status),
                param[str | None]("statusName", status_name),
                param[RFC3339DateTime | None]("importDate", import_date),
                param[float | None]("totalPerCompany", total_per_company),
                param[float | None]("totalPerContact", total_per_contact),
                param[float | None]("totalPerGroup", total_per_group),
                param[float | None]("weightedTotal", weighted_total),
                param[str | None]("quickbooksInvoiceId", quickbooks_invoice_id),
                param[bool | None]("relatedEntitiesResolver", related_entities_resolver),
                param[str | None]("recordManagerID", record_manager_id),
                param[dict[str, dict[str, Any]] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi],
            error_mapper=opportunities_put_opportunity_a7_a0_ec30_error_mapper,
            request_options=request_options,
        )
