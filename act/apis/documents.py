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
from ..errors.documents_delete279427_f5_error import (
    DocumentsDelete279427F5ErrorBody,
    documents_delete279427_f5_error_mapper,
)
from ..errors.documents_get7_bf30_d0_c_error import DocumentsGet7Bf30D0CErrorBody, documents_get7_bf30_d0_c_error_mapper
from ..errors.documents_get_b0_f423_df_error import DocumentsGetB0F423DfErrorBody, documents_get_b0_f423_df_error_mapper
from ..errors.documents_get_by_company_c720909_d_error import (
    DocumentsGetByCompanyC720909DErrorBody,
    documents_get_by_company_c720909_d_error_mapper,
)
from ..errors.documents_get_by_contact82_b4_a666_error import (
    DocumentsGetByContact82B4A666ErrorBody,
    documents_get_by_contact82_b4_a666_error_mapper,
)
from ..errors.documents_get_by_group_ee07_fd6_e_error import (
    DocumentsGetByGroupEe07Fd6EErrorBody,
    documents_get_by_group_ee07_fd6_e_error_mapper,
)
from ..errors.documents_get_by_opportunity_fcf404_d8_error import (
    DocumentsGetByOpportunityFcf404D8ErrorBody,
    documents_get_by_opportunity_fcf404_d8_error_mapper,
)
from ..errors.documents_post_eff22_da1_error import (
    DocumentsPostEff22Da1ErrorBody,
    documents_post_eff22_da1_error_mapper,
)
from ..errors.documents_put33_a1_cd5_b_error import DocumentsPut33A1Cd5BErrorBody, documents_put33_a1_cd5_b_error_mapper
from ..models.act_web_api_models_attachments_attachment_variant_czfkdr import (
    ActWebApiModelsAttachmentsAttachmentVariantCzfkdr,
    ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict,
)
from ..models.act_web_api_models_companies_embedded_company import (
    ActWebApiModelsCompaniesEmbeddedCompany,
    ActWebApiModelsCompaniesEmbeddedCompanyDict,
)
from ..models.act_web_api_models_contacts_embedded_contact import (
    ActWebApiModelsContactsEmbeddedContact,
    ActWebApiModelsContactsEmbeddedContactDict,
)
from ..models.act_web_api_models_groups_embedded_group import (
    ActWebApiModelsGroupsEmbeddedGroup,
    ActWebApiModelsGroupsEmbeddedGroupDict,
)
from ..models.act_web_api_models_histories_history import ActWebApiModelsHistoriesHistory
from ..models.act_web_api_models_histories_history_type import (
    ActWebApiModelsHistoriesHistoryType,
    ActWebApiModelsHistoriesHistoryTypeDict,
)
from ..models.act_web_api_models_opportunities_embedded_opportunity import (
    ActWebApiModelsOpportunitiesEmbeddedOpportunity,
    ActWebApiModelsOpportunitiesEmbeddedOpportunityDict,
)
from ..models.enums.format import FormatOrStr
from ..models.enums.show_for import ShowForOrStr
from ..models.enums.show_for_documents_get_by_group_ee07_fd6_e import ShowForDocumentsGetByGroupEe07Fd6EOrStr
from ..server.server import Server


class Documents:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = DocumentsWithRawResponse(client, server)

    def documents_delete_279427_f5(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history document.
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
                resource does not exist on the server. Locked indicates that an attachment upload is currently in
                progress for this document. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.documents_delete_279427_f5(id_, request_options=request_options))

    def documents_get_by_company_c720909_d(
        self,
        id_: str,
        *,
        show_for: ShowForOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given company.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.documents_get_by_company_c720909_d(
                id_, show_for=show_for, format_=format_, request_options=request_options
            ),
        )

    def documents_get_by_contact_82_b4_a666(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.documents_get_by_contact_82_b4_a666(
                id_, format_=format_, request_options=request_options
            ),
        )

    def documents_get_by_group_ee07_fd6_e(
        self,
        id_: str,
        *,
        show_for: ShowForDocumentsGetByGroupEe07Fd6EOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given group.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.documents_get_by_group_ee07_fd6_e(
                id_, show_for=show_for, format_=format_, request_options=request_options
            ),
        )

    def documents_get_by_opportunity_fcf404_d8(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given opportunity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.documents_get_by_opportunity_fcf404_d8(
                id_, format_=format_, request_options=request_options
            ),
        )

    def documents_get_7_bf30_d0_c(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsHistoriesHistory:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given history document.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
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
            self._with_raw_response.documents_get_7_bf30_d0_c(id_, format_=format_, request_options=request_options)
        )

    def documents_get_b0_f423_df(
        self, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.documents_get_b0_f423_df(format_=format_, request_options=request_options)
        )

    def documents_post_eff22_da1(
        self,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager_id: str | None = None,
        record_manager: str | None = None,
        create_user_id: str | None = None,
        create_user_name: str | None = None,
        edit_user_id: str | None = None,
        edit_user_name: str | None = None,
        contact_email: str | None = None,
        contact_phone: str | None = None,
        contact_phone_ext: str | None = None,
        contact_company: str | None = None,
        is_private: bool | None = None,
        details: str | None = None,
        regarding: str | None = None,
        duration: str | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        outlook_id: str | None = None,
        history_type_id: int | None = None,
        history_type: ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantCzfkdr
            | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsHistoriesHistory:
        """Send a ``POST`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager_id: Value sent with the request.
            record_manager: Value sent with the request.
            create_user_id: Value sent with the request.
            create_user_name: Value sent with the request.
            edit_user_id: Value sent with the request.
            edit_user_name: Value sent with the request.
            contact_email: Value sent with the request.
            contact_phone: Value sent with the request.
            contact_phone_ext: Value sent with the request.
            contact_company: Value sent with the request.
            is_private: Value sent with the request.
            details: Value sent with the request.
            regarding: Value sent with the request.
            duration: Value sent with the request.
            start_time: Value sent with the request.
            end_time: Value sent with the request.
            outlook_id: Value sent with the request.
            history_type_id: Value sent with the request.
            history_type: This class provides information about the history event.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this history entity.
            contacts: List of contacts that are associated to this history entity.
            groups: List a groups that are associated to this history entity.
            opportunities: List a opportunities that are associated to this history entity.
            attachment: Gets the attachment referenced by this history item.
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
            self._with_raw_response.documents_post_eff22_da1(
                format_=format_,
                id_=id_,
                record_manager_id=record_manager_id,
                record_manager=record_manager,
                create_user_id=create_user_id,
                create_user_name=create_user_name,
                edit_user_id=edit_user_id,
                edit_user_name=edit_user_name,
                contact_email=contact_email,
                contact_phone=contact_phone,
                contact_phone_ext=contact_phone_ext,
                contact_company=contact_company,
                is_private=is_private,
                details=details,
                regarding=regarding,
                duration=duration,
                start_time=start_time,
                end_time=end_time,
                outlook_id=outlook_id,
                history_type_id=history_type_id,
                history_type=history_type,
                created=created,
                edited=edited,
                companies=companies,
                contacts=contacts,
                groups=groups,
                opportunities=opportunities,
                attachment=attachment,
                request_options=request_options,
            ),
        )

    def documents_put_33_a1_cd5_b(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager_id: str | None = None,
        record_manager: str | None = None,
        create_user_id: str | None = None,
        create_user_name: str | None = None,
        edit_user_id: str | None = None,
        edit_user_name: str | None = None,
        contact_email: str | None = None,
        contact_phone: str | None = None,
        contact_phone_ext: str | None = None,
        contact_company: str | None = None,
        is_private: bool | None = None,
        details: str | None = None,
        regarding: str | None = None,
        duration: str | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        outlook_id: str | None = None,
        history_type_id: int | None = None,
        history_type: ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantCzfkdr
            | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsHistoriesHistory:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given history item.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager_id: Value sent with the request.
            record_manager: Value sent with the request.
            create_user_id: Value sent with the request.
            create_user_name: Value sent with the request.
            edit_user_id: Value sent with the request.
            edit_user_name: Value sent with the request.
            contact_email: Value sent with the request.
            contact_phone: Value sent with the request.
            contact_phone_ext: Value sent with the request.
            contact_company: Value sent with the request.
            is_private: Value sent with the request.
            details: Value sent with the request.
            regarding: Value sent with the request.
            duration: Value sent with the request.
            start_time: Value sent with the request.
            end_time: Value sent with the request.
            outlook_id: Value sent with the request.
            history_type_id: Value sent with the request.
            history_type: This class provides information about the history event.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this history entity.
            contacts: List of contacts that are associated to this history entity.
            groups: List a groups that are associated to this history entity.
            opportunities: List a opportunities that are associated to this history entity.
            attachment: Gets the attachment referenced by this history item.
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
            self._with_raw_response.documents_put_33_a1_cd5_b(
                id_template,
                format_=format_,
                id_=id_,
                record_manager_id=record_manager_id,
                record_manager=record_manager,
                create_user_id=create_user_id,
                create_user_name=create_user_name,
                edit_user_id=edit_user_id,
                edit_user_name=edit_user_name,
                contact_email=contact_email,
                contact_phone=contact_phone,
                contact_phone_ext=contact_phone_ext,
                contact_company=contact_company,
                is_private=is_private,
                details=details,
                regarding=regarding,
                duration=duration,
                start_time=start_time,
                end_time=end_time,
                outlook_id=outlook_id,
                history_type_id=history_type_id,
                history_type=history_type,
                created=created,
                edited=edited,
                companies=companies,
                contacts=contacts,
                groups=groups,
                opportunities=opportunities,
                attachment=attachment,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> DocumentsWithRawResponse:
        return self._with_raw_response


class AsyncDocuments:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncDocumentsWithRawResponse(client, server)

    async def documents_delete_279427_f5(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history document.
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
                resource does not exist on the server. Locked indicates that an attachment upload is currently in
                progress for this document. Unexpected error. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.documents_delete_279427_f5(id_, request_options=request_options))

    async def documents_get_by_company_c720909_d(
        self,
        id_: str,
        *,
        show_for: ShowForOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given company.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.documents_get_by_company_c720909_d(
                id_, show_for=show_for, format_=format_, request_options=request_options
            ),
        )

    async def documents_get_by_contact_82_b4_a666(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.documents_get_by_contact_82_b4_a666(
                id_, format_=format_, request_options=request_options
            ),
        )

    async def documents_get_by_group_ee07_fd6_e(
        self,
        id_: str,
        *,
        show_for: ShowForDocumentsGetByGroupEe07Fd6EOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given group.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.documents_get_by_group_ee07_fd6_e(
                id_, show_for=show_for, format_=format_, request_options=request_options
            ),
        )

    async def documents_get_by_opportunity_fcf404_d8(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given opportunity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.documents_get_by_opportunity_fcf404_d8(
                id_, format_=format_, request_options=request_options
            ),
        )

    async def documents_get_7_bf30_d0_c(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsHistoriesHistory:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given history document.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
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
            await self._with_raw_response.documents_get_7_bf30_d0_c(
                id_, format_=format_, request_options=request_options
            ),
        )

    async def documents_get_b0_f423_df(
        self, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            OK indicates that the request succeeded and that the requested information is in the response.

        Raises:
            ApiError: Unauthorized indicates that the requested resource requires authentication. The WWW-Authenticate
                header contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.documents_get_b0_f423_df(format_=format_, request_options=request_options)
        )

    async def documents_post_eff22_da1(
        self,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager_id: str | None = None,
        record_manager: str | None = None,
        create_user_id: str | None = None,
        create_user_name: str | None = None,
        edit_user_id: str | None = None,
        edit_user_name: str | None = None,
        contact_email: str | None = None,
        contact_phone: str | None = None,
        contact_phone_ext: str | None = None,
        contact_company: str | None = None,
        is_private: bool | None = None,
        details: str | None = None,
        regarding: str | None = None,
        duration: str | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        outlook_id: str | None = None,
        history_type_id: int | None = None,
        history_type: ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantCzfkdr
            | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsHistoriesHistory:
        """Send a ``POST`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager_id: Value sent with the request.
            record_manager: Value sent with the request.
            create_user_id: Value sent with the request.
            create_user_name: Value sent with the request.
            edit_user_id: Value sent with the request.
            edit_user_name: Value sent with the request.
            contact_email: Value sent with the request.
            contact_phone: Value sent with the request.
            contact_phone_ext: Value sent with the request.
            contact_company: Value sent with the request.
            is_private: Value sent with the request.
            details: Value sent with the request.
            regarding: Value sent with the request.
            duration: Value sent with the request.
            start_time: Value sent with the request.
            end_time: Value sent with the request.
            outlook_id: Value sent with the request.
            history_type_id: Value sent with the request.
            history_type: This class provides information about the history event.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this history entity.
            contacts: List of contacts that are associated to this history entity.
            groups: List a groups that are associated to this history entity.
            opportunities: List a opportunities that are associated to this history entity.
            attachment: Gets the attachment referenced by this history item.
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
            await self._with_raw_response.documents_post_eff22_da1(
                format_=format_,
                id_=id_,
                record_manager_id=record_manager_id,
                record_manager=record_manager,
                create_user_id=create_user_id,
                create_user_name=create_user_name,
                edit_user_id=edit_user_id,
                edit_user_name=edit_user_name,
                contact_email=contact_email,
                contact_phone=contact_phone,
                contact_phone_ext=contact_phone_ext,
                contact_company=contact_company,
                is_private=is_private,
                details=details,
                regarding=regarding,
                duration=duration,
                start_time=start_time,
                end_time=end_time,
                outlook_id=outlook_id,
                history_type_id=history_type_id,
                history_type=history_type,
                created=created,
                edited=edited,
                companies=companies,
                contacts=contacts,
                groups=groups,
                opportunities=opportunities,
                attachment=attachment,
                request_options=request_options,
            ),
        )

    async def documents_put_33_a1_cd5_b(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager_id: str | None = None,
        record_manager: str | None = None,
        create_user_id: str | None = None,
        create_user_name: str | None = None,
        edit_user_id: str | None = None,
        edit_user_name: str | None = None,
        contact_email: str | None = None,
        contact_phone: str | None = None,
        contact_phone_ext: str | None = None,
        contact_company: str | None = None,
        is_private: bool | None = None,
        details: str | None = None,
        regarding: str | None = None,
        duration: str | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        outlook_id: str | None = None,
        history_type_id: int | None = None,
        history_type: ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantCzfkdr
            | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsHistoriesHistory:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given history item.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager_id: Value sent with the request.
            record_manager: Value sent with the request.
            create_user_id: Value sent with the request.
            create_user_name: Value sent with the request.
            edit_user_id: Value sent with the request.
            edit_user_name: Value sent with the request.
            contact_email: Value sent with the request.
            contact_phone: Value sent with the request.
            contact_phone_ext: Value sent with the request.
            contact_company: Value sent with the request.
            is_private: Value sent with the request.
            details: Value sent with the request.
            regarding: Value sent with the request.
            duration: Value sent with the request.
            start_time: Value sent with the request.
            end_time: Value sent with the request.
            outlook_id: Value sent with the request.
            history_type_id: Value sent with the request.
            history_type: This class provides information about the history event.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this history entity.
            contacts: List of contacts that are associated to this history entity.
            groups: List a groups that are associated to this history entity.
            opportunities: List a opportunities that are associated to this history entity.
            attachment: Gets the attachment referenced by this history item.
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
            await self._with_raw_response.documents_put_33_a1_cd5_b(
                id_template,
                format_=format_,
                id_=id_,
                record_manager_id=record_manager_id,
                record_manager=record_manager,
                create_user_id=create_user_id,
                create_user_name=create_user_name,
                edit_user_id=edit_user_id,
                edit_user_name=edit_user_name,
                contact_email=contact_email,
                contact_phone=contact_phone,
                contact_phone_ext=contact_phone_ext,
                contact_company=contact_company,
                is_private=is_private,
                details=details,
                regarding=regarding,
                duration=duration,
                start_time=start_time,
                end_time=end_time,
                outlook_id=outlook_id,
                history_type_id=history_type_id,
                history_type=history_type,
                created=created,
                edited=edited,
                companies=companies,
                contacts=contacts,
                groups=groups,
                opportunities=opportunities,
                attachment=attachment,
                request_options=request_options,
            ),
        )

    @property
    def with_raw_response(self) -> AsyncDocumentsWithRawResponse:
        return self._with_raw_response


class DocumentsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def documents_delete_279427_f5(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DocumentsDelete279427F5ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history document.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/Documents/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=documents_delete279427_f5_error_mapper,
            request_options=request_options,
        )

    def documents_get_by_company_c720909_d(
        self,
        id_: str,
        *,
        show_for: ShowForOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], DocumentsGetByCompanyC720909DErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given company.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/{id}/documents"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[ShowForOrStr | None]("showFor", show_for),
                param[FormatOrStr | None]("format", format_),
            ],
            decoder=json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=documents_get_by_company_c720909_d_error_mapper,
            request_options=request_options,
        )

    def documents_get_by_contact_82_b4_a666(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], DocumentsGetByContact82B4A666ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{id}/documents"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=documents_get_by_contact82_b4_a666_error_mapper,
            request_options=request_options,
        )

    def documents_get_by_group_ee07_fd6_e(
        self,
        id_: str,
        *,
        show_for: ShowForDocumentsGetByGroupEe07Fd6EOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], DocumentsGetByGroupEe07Fd6EErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given group.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups/{id}/documents"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[ShowForDocumentsGetByGroupEe07Fd6EOrStr | None]("showFor", show_for),
                param[FormatOrStr | None]("format", format_),
            ],
            decoder=json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=documents_get_by_group_ee07_fd6_e_error_mapper,
            request_options=request_options,
        )

    def documents_get_by_opportunity_fcf404_d8(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], DocumentsGetByOpportunityFcf404D8ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given opportunity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{id}/documents"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=documents_get_by_opportunity_fcf404_d8_error_mapper,
            request_options=request_options,
        )

    def documents_get_7_bf30_d0_c(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsHistoriesHistory, DocumentsGet7Bf30D0CErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given history document.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/Documents/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[ActWebApiModelsHistoriesHistory],
            error_mapper=documents_get7_bf30_d0_c_error_mapper,
            request_options=request_options,
        )

    def documents_get_b0_f423_df(
        self, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], DocumentsGetB0F423DfErrorBody]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/Documents"),
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=documents_get_b0_f423_df_error_mapper,
            request_options=request_options,
        )

    def documents_post_eff22_da1(
        self,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager_id: str | None = None,
        record_manager: str | None = None,
        create_user_id: str | None = None,
        create_user_name: str | None = None,
        edit_user_id: str | None = None,
        edit_user_name: str | None = None,
        contact_email: str | None = None,
        contact_phone: str | None = None,
        contact_phone_ext: str | None = None,
        contact_company: str | None = None,
        is_private: bool | None = None,
        details: str | None = None,
        regarding: str | None = None,
        duration: str | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        outlook_id: str | None = None,
        history_type_id: int | None = None,
        history_type: ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantCzfkdr
            | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsHistoriesHistory, DocumentsPostEff22Da1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager_id: Value sent with the request.
            record_manager: Value sent with the request.
            create_user_id: Value sent with the request.
            create_user_name: Value sent with the request.
            edit_user_id: Value sent with the request.
            edit_user_name: Value sent with the request.
            contact_email: Value sent with the request.
            contact_phone: Value sent with the request.
            contact_phone_ext: Value sent with the request.
            contact_company: Value sent with the request.
            is_private: Value sent with the request.
            details: Value sent with the request.
            regarding: Value sent with the request.
            duration: Value sent with the request.
            start_time: Value sent with the request.
            end_time: Value sent with the request.
            outlook_id: Value sent with the request.
            history_type_id: Value sent with the request.
            history_type: This class provides information about the history event.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this history entity.
            contacts: List of contacts that are associated to this history entity.
            groups: List a groups that are associated to this history entity.
            opportunities: List a opportunities that are associated to this history entity.
            attachment: Gets the attachment referenced by this history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/Documents"),
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("recordManagerID", record_manager_id),
                param[str | None]("recordManager", record_manager),
                param[str | None]("createUserID", create_user_id),
                param[str | None]("createUserName", create_user_name),
                param[str | None]("editUserID", edit_user_id),
                param[str | None]("editUserName", edit_user_name),
                param[str | None]("contactEmail", contact_email),
                param[str | None]("contactPhone", contact_phone),
                param[str | None]("contactPhoneExt", contact_phone_ext),
                param[str | None]("contactCompany", contact_company),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("details", details),
                param[str | None]("regarding", regarding),
                param[str | None]("duration", duration),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("outlookID", outlook_id),
                param[int | None]("historyTypeID", history_type_id),
                param[ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None](
                    "historyType", history_type
                ),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[
                    list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
                ]("companies", companies),
                param[list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None](
                    "contacts", contacts
                ),
                param[list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None](
                    "groups", groups
                ),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsOpportunitiesEmbeddedOpportunity
                                | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict
                            )
                        ]
                        | None
                    )
                ]("opportunities", opportunities),
                param[
                    (
                        ActWebApiModelsAttachmentsAttachmentVariantCzfkdr
                        | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict
                        | None
                    )
                ]("attachment", attachment),
            ),
            decoder=json_decoder[ActWebApiModelsHistoriesHistory],
            error_mapper=documents_post_eff22_da1_error_mapper,
            request_options=request_options,
        )

    def documents_put_33_a1_cd5_b(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager_id: str | None = None,
        record_manager: str | None = None,
        create_user_id: str | None = None,
        create_user_name: str | None = None,
        edit_user_id: str | None = None,
        edit_user_name: str | None = None,
        contact_email: str | None = None,
        contact_phone: str | None = None,
        contact_phone_ext: str | None = None,
        contact_company: str | None = None,
        is_private: bool | None = None,
        details: str | None = None,
        regarding: str | None = None,
        duration: str | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        outlook_id: str | None = None,
        history_type_id: int | None = None,
        history_type: ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantCzfkdr
            | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsHistoriesHistory, DocumentsPut33A1Cd5BErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given history item.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager_id: Value sent with the request.
            record_manager: Value sent with the request.
            create_user_id: Value sent with the request.
            create_user_name: Value sent with the request.
            edit_user_id: Value sent with the request.
            edit_user_name: Value sent with the request.
            contact_email: Value sent with the request.
            contact_phone: Value sent with the request.
            contact_phone_ext: Value sent with the request.
            contact_company: Value sent with the request.
            is_private: Value sent with the request.
            details: Value sent with the request.
            regarding: Value sent with the request.
            duration: Value sent with the request.
            start_time: Value sent with the request.
            end_time: Value sent with the request.
            outlook_id: Value sent with the request.
            history_type_id: Value sent with the request.
            history_type: This class provides information about the history event.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this history entity.
            contacts: List of contacts that are associated to this history entity.
            groups: List a groups that are associated to this history entity.
            opportunities: List a opportunities that are associated to this history entity.
            attachment: Gets the attachment referenced by this history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/Documents/{id}"),
            path_params=[param[str]("id", id_template)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("recordManagerID", record_manager_id),
                param[str | None]("recordManager", record_manager),
                param[str | None]("createUserID", create_user_id),
                param[str | None]("createUserName", create_user_name),
                param[str | None]("editUserID", edit_user_id),
                param[str | None]("editUserName", edit_user_name),
                param[str | None]("contactEmail", contact_email),
                param[str | None]("contactPhone", contact_phone),
                param[str | None]("contactPhoneExt", contact_phone_ext),
                param[str | None]("contactCompany", contact_company),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("details", details),
                param[str | None]("regarding", regarding),
                param[str | None]("duration", duration),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("outlookID", outlook_id),
                param[int | None]("historyTypeID", history_type_id),
                param[ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None](
                    "historyType", history_type
                ),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[
                    list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
                ]("companies", companies),
                param[list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None](
                    "contacts", contacts
                ),
                param[list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None](
                    "groups", groups
                ),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsOpportunitiesEmbeddedOpportunity
                                | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict
                            )
                        ]
                        | None
                    )
                ]("opportunities", opportunities),
                param[
                    (
                        ActWebApiModelsAttachmentsAttachmentVariantCzfkdr
                        | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict
                        | None
                    )
                ]("attachment", attachment),
            ),
            decoder=json_decoder[ActWebApiModelsHistoriesHistory],
            error_mapper=documents_put33_a1_cd5_b_error_mapper,
            request_options=request_options,
        )


class AsyncDocumentsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def documents_delete_279427_f5(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], DocumentsDelete279427F5ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history document.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/Documents/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=documents_delete279427_f5_error_mapper,
            request_options=request_options,
        )

    async def documents_get_by_company_c720909_d(
        self,
        id_: str,
        *,
        show_for: ShowForOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], DocumentsGetByCompanyC720909DErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given company.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/{id}/documents"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[ShowForOrStr | None]("showFor", show_for),
                param[FormatOrStr | None]("format", format_),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=documents_get_by_company_c720909_d_error_mapper,
            request_options=request_options,
        )

    async def documents_get_by_contact_82_b4_a666(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], DocumentsGetByContact82B4A666ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{id}/documents"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=documents_get_by_contact82_b4_a666_error_mapper,
            request_options=request_options,
        )

    async def documents_get_by_group_ee07_fd6_e(
        self,
        id_: str,
        *,
        show_for: ShowForDocumentsGetByGroupEe07Fd6EOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], DocumentsGetByGroupEe07Fd6EErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given group.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups/{id}/documents"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[ShowForDocumentsGetByGroupEe07Fd6EOrStr | None]("showFor", show_for),
                param[FormatOrStr | None]("format", format_),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=documents_get_by_group_ee07_fd6_e_error_mapper,
            request_options=request_options,
        )

    async def documents_get_by_opportunity_fcf404_d8(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], DocumentsGetByOpportunityFcf404D8ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given opportunity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{id}/documents"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=documents_get_by_opportunity_fcf404_d8_error_mapper,
            request_options=request_options,
        )

    async def documents_get_7_bf30_d0_c(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsHistoriesHistory, DocumentsGet7Bf30D0CErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given history document.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/Documents/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[ActWebApiModelsHistoriesHistory],
            error_mapper=documents_get7_bf30_d0_c_error_mapper,
            request_options=request_options,
        )

    async def documents_get_b0_f423_df(
        self, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], DocumentsGetB0F423DfErrorBody]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/Documents"),
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=documents_get_b0_f423_df_error_mapper,
            request_options=request_options,
        )

    async def documents_post_eff22_da1(
        self,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager_id: str | None = None,
        record_manager: str | None = None,
        create_user_id: str | None = None,
        create_user_name: str | None = None,
        edit_user_id: str | None = None,
        edit_user_name: str | None = None,
        contact_email: str | None = None,
        contact_phone: str | None = None,
        contact_phone_ext: str | None = None,
        contact_company: str | None = None,
        is_private: bool | None = None,
        details: str | None = None,
        regarding: str | None = None,
        duration: str | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        outlook_id: str | None = None,
        history_type_id: int | None = None,
        history_type: ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantCzfkdr
            | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsHistoriesHistory, DocumentsPostEff22Da1ErrorBody]:
        """Send a ``POST`` request.

        Args:
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager_id: Value sent with the request.
            record_manager: Value sent with the request.
            create_user_id: Value sent with the request.
            create_user_name: Value sent with the request.
            edit_user_id: Value sent with the request.
            edit_user_name: Value sent with the request.
            contact_email: Value sent with the request.
            contact_phone: Value sent with the request.
            contact_phone_ext: Value sent with the request.
            contact_company: Value sent with the request.
            is_private: Value sent with the request.
            details: Value sent with the request.
            regarding: Value sent with the request.
            duration: Value sent with the request.
            start_time: Value sent with the request.
            end_time: Value sent with the request.
            outlook_id: Value sent with the request.
            history_type_id: Value sent with the request.
            history_type: This class provides information about the history event.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this history entity.
            contacts: List of contacts that are associated to this history entity.
            groups: List a groups that are associated to this history entity.
            opportunities: List a opportunities that are associated to this history entity.
            attachment: Gets the attachment referenced by this history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/Documents"),
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("recordManagerID", record_manager_id),
                param[str | None]("recordManager", record_manager),
                param[str | None]("createUserID", create_user_id),
                param[str | None]("createUserName", create_user_name),
                param[str | None]("editUserID", edit_user_id),
                param[str | None]("editUserName", edit_user_name),
                param[str | None]("contactEmail", contact_email),
                param[str | None]("contactPhone", contact_phone),
                param[str | None]("contactPhoneExt", contact_phone_ext),
                param[str | None]("contactCompany", contact_company),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("details", details),
                param[str | None]("regarding", regarding),
                param[str | None]("duration", duration),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("outlookID", outlook_id),
                param[int | None]("historyTypeID", history_type_id),
                param[ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None](
                    "historyType", history_type
                ),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[
                    list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
                ]("companies", companies),
                param[list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None](
                    "contacts", contacts
                ),
                param[list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None](
                    "groups", groups
                ),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsOpportunitiesEmbeddedOpportunity
                                | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict
                            )
                        ]
                        | None
                    )
                ]("opportunities", opportunities),
                param[
                    (
                        ActWebApiModelsAttachmentsAttachmentVariantCzfkdr
                        | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict
                        | None
                    )
                ]("attachment", attachment),
            ),
            decoder=async_json_decoder[ActWebApiModelsHistoriesHistory],
            error_mapper=documents_post_eff22_da1_error_mapper,
            request_options=request_options,
        )

    async def documents_put_33_a1_cd5_b(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager_id: str | None = None,
        record_manager: str | None = None,
        create_user_id: str | None = None,
        create_user_name: str | None = None,
        edit_user_id: str | None = None,
        edit_user_name: str | None = None,
        contact_email: str | None = None,
        contact_phone: str | None = None,
        contact_phone_ext: str | None = None,
        contact_company: str | None = None,
        is_private: bool | None = None,
        details: str | None = None,
        regarding: str | None = None,
        duration: str | None = None,
        start_time: RFC3339DateTime | None = None,
        end_time: RFC3339DateTime | None = None,
        outlook_id: str | None = None,
        history_type_id: int | None = None,
        history_type: ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        companies: (
            list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
        ) = None,
        contacts: (
            list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None
        ) = None,
        groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None,
        opportunities: (
            list[ActWebApiModelsOpportunitiesEmbeddedOpportunity | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict]
            | None
        ) = None,
        attachment: (
            ActWebApiModelsAttachmentsAttachmentVariantCzfkdr
            | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsHistoriesHistory, DocumentsPut33A1Cd5BErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given history item.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager_id: Value sent with the request.
            record_manager: Value sent with the request.
            create_user_id: Value sent with the request.
            create_user_name: Value sent with the request.
            edit_user_id: Value sent with the request.
            edit_user_name: Value sent with the request.
            contact_email: Value sent with the request.
            contact_phone: Value sent with the request.
            contact_phone_ext: Value sent with the request.
            contact_company: Value sent with the request.
            is_private: Value sent with the request.
            details: Value sent with the request.
            regarding: Value sent with the request.
            duration: Value sent with the request.
            start_time: Value sent with the request.
            end_time: Value sent with the request.
            outlook_id: Value sent with the request.
            history_type_id: Value sent with the request.
            history_type: This class provides information about the history event.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this history entity.
            contacts: List of contacts that are associated to this history entity.
            groups: List a groups that are associated to this history entity.
            opportunities: List a opportunities that are associated to this history entity.
            attachment: Gets the attachment referenced by this history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/Documents/{id}"),
            path_params=[param[str]("id", id_template)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("recordManagerID", record_manager_id),
                param[str | None]("recordManager", record_manager),
                param[str | None]("createUserID", create_user_id),
                param[str | None]("createUserName", create_user_name),
                param[str | None]("editUserID", edit_user_id),
                param[str | None]("editUserName", edit_user_name),
                param[str | None]("contactEmail", contact_email),
                param[str | None]("contactPhone", contact_phone),
                param[str | None]("contactPhoneExt", contact_phone_ext),
                param[str | None]("contactCompany", contact_company),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("details", details),
                param[str | None]("regarding", regarding),
                param[str | None]("duration", duration),
                param[RFC3339DateTime | None]("startTime", start_time),
                param[RFC3339DateTime | None]("endTime", end_time),
                param[str | None]("outlookID", outlook_id),
                param[int | None]("historyTypeID", history_type_id),
                param[ActWebApiModelsHistoriesHistoryType | ActWebApiModelsHistoriesHistoryTypeDict | None](
                    "historyType", history_type
                ),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[
                    list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None
                ]("companies", companies),
                param[list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None](
                    "contacts", contacts
                ),
                param[list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None](
                    "groups", groups
                ),
                param[
                    (
                        list[
                            (
                                ActWebApiModelsOpportunitiesEmbeddedOpportunity
                                | ActWebApiModelsOpportunitiesEmbeddedOpportunityDict
                            )
                        ]
                        | None
                    )
                ]("opportunities", opportunities),
                param[
                    (
                        ActWebApiModelsAttachmentsAttachmentVariantCzfkdr
                        | ActWebApiModelsAttachmentsAttachmentVariantCzfkdrDict
                        | None
                    )
                ]("attachment", attachment),
            ),
            decoder=async_json_decoder[ActWebApiModelsHistoriesHistory],
            error_mapper=documents_put33_a1_cd5_b_error_mapper,
            request_options=request_options,
        )
