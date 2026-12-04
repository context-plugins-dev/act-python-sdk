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
from ..errors.history_delete_bd3_b55_a2_error import (
    HistoryDeleteBd3B55A2ErrorBody,
    history_delete_bd3_b55_a2_error_mapper,
)
from ..errors.history_delete_contact20_f52_d44_error import (
    HistoryDeleteContact20F52D44ErrorBody,
    history_delete_contact20_f52_d44_error_mapper,
)
from ..errors.history_get_by_activity18775420_error import (
    HistoryGetByActivity18775420ErrorBody,
    history_get_by_activity18775420_error_mapper,
)
from ..errors.history_get_by_company_d8603_d38_error import (
    HistoryGetByCompanyD8603D38ErrorBody,
    history_get_by_company_d8603_d38_error_mapper,
)
from ..errors.history_get_by_contact6664_d670_error import (
    HistoryGetByContact6664D670ErrorBody,
    history_get_by_contact6664_d670_error_mapper,
)
from ..errors.history_get_by_group_b093613_f_error import (
    HistoryGetByGroupB093613FErrorBody,
    history_get_by_group_b093613_f_error_mapper,
)
from ..errors.history_get_by_opportunity_bc00064_d_error import (
    HistoryGetByOpportunityBc00064DErrorBody,
    history_get_by_opportunity_bc00064_d_error_mapper,
)
from ..errors.history_get_e89_efec9_error import HistoryGetE89Efec9ErrorBody, history_get_e89_efec9_error_mapper
from ..errors.history_get_f9_fa0741_error import HistoryGetF9Fa0741ErrorBody, history_get_f9_fa0741_error_mapper
from ..errors.history_patch_b2_b2_dd81_error import HistoryPatchB2B2Dd81ErrorBody, history_patch_b2_b2_dd81_error_mapper
from ..errors.history_post_e2_b6_cabd_error import HistoryPostE2B6CabdErrorBody, history_post_e2_b6_cabd_error_mapper
from ..errors.history_put5_ef99_b3_d_error import HistoryPut5Ef99B3DErrorBody, history_put5_ef99_b3_d_error_mapper
from ..errors.history_put_contact_in_history59_f6_f097_error import (
    HistoryPutContactInHistory59F6F097ErrorBody,
    history_put_contact_in_history59_f6_f097_error_mapper,
)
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
from ..models.enums.show_for_history_get_by_group_b093613_f import ShowForHistoryGetByGroupB093613FOrStr
from ..server.server import Server


class History:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = HistoryWithRawResponse(client, server)

    def history_delete_contact_20_f52_d44(
        self, id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            contact_id: The unique identifier (id) for a given contact that is associated with history item.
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
            self._with_raw_response.history_delete_contact_20_f52_d44(id_, contact_id, request_options=request_options)
        )

    def history_delete_bd3_b55_a2(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history entry.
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
        return unwrap(self._with_raw_response.history_delete_bd3_b55_a2(id_, request_options=request_options))

    def history_get_by_activity_18775420(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given activity.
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
            self._with_raw_response.history_get_by_activity_18775420(
                id_, format_=format_, request_options=request_options
            ),
        )

    def history_get_by_company_d8603_d38(
        self,
        id_: str,
        *,
        show_for: ShowForOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given company that is associated with a history item.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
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
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.history_get_by_company_d8603_d38(
                id_, show_for=show_for, format_=format_, request_options=request_options
            ),
        )

    def history_get_by_contact_6664_d670(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact that is associated with a history item.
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
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.history_get_by_contact_6664_d670(
                id_, format_=format_, request_options=request_options
            ),
        )

    def history_get_by_group_b093613_f(
        self,
        id_: str,
        *,
        show_for: ShowForHistoryGetByGroupB093613FOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact that is associated with a history item.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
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
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.history_get_by_group_b093613_f(
                id_, show_for=show_for, format_=format_, request_options=request_options
            ),
        )

    def history_get_by_opportunity_bc00064_d(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given opportunity that is associated with a history item.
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
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            self._with_raw_response.history_get_by_opportunity_bc00064_d(
                id_, format_=format_, request_options=request_options
            ),
        )

    def history_get_e89_efec9(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsHistoriesHistory:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given history entry.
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
            self._with_raw_response.history_get_e89_efec9(id_, format_=format_, request_options=request_options)
        )

    def history_get_f9_fa0741(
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
        return unwrap(self._with_raw_response.history_get_f9_fa0741(format_=format_, request_options=request_options))

    def history_patch_b2_b2_dd81(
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
        """Send a ``PATCH`` request.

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
            self._with_raw_response.history_patch_b2_b2_dd81(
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

    def history_post_e2_b6_cabd(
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
            self._with_raw_response.history_post_e2_b6_cabd(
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

    def history_put_contact_in_history_59_f6_f097(
        self, id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsHistoriesHistory:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            contact_id: The unique identifier (id) for a given contact that is associated with a history item.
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
            self._with_raw_response.history_put_contact_in_history_59_f6_f097(
                id_, contact_id, request_options=request_options
            ),
        )

    def history_put_5_ef99_b3_d(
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
            self._with_raw_response.history_put_5_ef99_b3_d(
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
    def with_raw_response(self) -> HistoryWithRawResponse:
        return self._with_raw_response


class AsyncHistory:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncHistoryWithRawResponse(client, server)

    async def history_delete_contact_20_f52_d44(
        self, id_: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            contact_id: The unique identifier (id) for a given contact that is associated with history item.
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
            await self._with_raw_response.history_delete_contact_20_f52_d44(
                id_, contact_id, request_options=request_options
            ),
        )

    async def history_delete_bd3_b55_a2(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history entry.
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
        return unwrap(await self._with_raw_response.history_delete_bd3_b55_a2(id_, request_options=request_options))

    async def history_get_by_activity_18775420(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given activity.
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
            await self._with_raw_response.history_get_by_activity_18775420(
                id_, format_=format_, request_options=request_options
            ),
        )

    async def history_get_by_company_d8603_d38(
        self,
        id_: str,
        *,
        show_for: ShowForOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given company that is associated with a history item.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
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
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.history_get_by_company_d8603_d38(
                id_, show_for=show_for, format_=format_, request_options=request_options
            ),
        )

    async def history_get_by_contact_6664_d670(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact that is associated with a history item.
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
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.history_get_by_contact_6664_d670(
                id_, format_=format_, request_options=request_options
            ),
        )

    async def history_get_by_group_b093613_f(
        self,
        id_: str,
        *,
        show_for: ShowForHistoryGetByGroupB093613FOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact that is associated with a history item.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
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
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.history_get_by_group_b093613_f(
                id_, show_for=show_for, format_=format_, request_options=request_options
            ),
        )

    async def history_get_by_opportunity_bc00064_d(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsHistoriesHistory]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given opportunity that is associated with a history item.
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
                contains the details of how to perform the authentication. Unexpected error. ``error`` is
                ``RawError``."""
        return unwrap(
            await self._with_raw_response.history_get_by_opportunity_bc00064_d(
                id_, format_=format_, request_options=request_options
            ),
        )

    async def history_get_e89_efec9(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsHistoriesHistory:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given history entry.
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
            await self._with_raw_response.history_get_e89_efec9(id_, format_=format_, request_options=request_options)
        )

    async def history_get_f9_fa0741(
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
            await self._with_raw_response.history_get_f9_fa0741(format_=format_, request_options=request_options)
        )

    async def history_patch_b2_b2_dd81(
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
        """Send a ``PATCH`` request.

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
            await self._with_raw_response.history_patch_b2_b2_dd81(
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

    async def history_post_e2_b6_cabd(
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
            await self._with_raw_response.history_post_e2_b6_cabd(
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

    async def history_put_contact_in_history_59_f6_f097(
        self, id_: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsHistoriesHistory:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            contact_id: The unique identifier (id) for a given contact that is associated with a history item.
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
            await self._with_raw_response.history_put_contact_in_history_59_f6_f097(
                id_, contact_id, request_options=request_options
            ),
        )

    async def history_put_5_ef99_b3_d(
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
            await self._with_raw_response.history_put_5_ef99_b3_d(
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
    def with_raw_response(self) -> AsyncHistoryWithRawResponse:
        return self._with_raw_response


class HistoryWithRawResponse(BaseRawResponse[RawClient, Server]):
    def history_delete_contact_20_f52_d44(
        self, id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], HistoryDeleteContact20F52D44ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            contact_id: The unique identifier (id) for a given contact that is associated with history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/history/{id}/contacts/{contactId}"),
            path_params=[param[str]("id", id_), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=history_delete_contact20_f52_d44_error_mapper,
            request_options=request_options,
        )

    def history_delete_bd3_b55_a2(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], HistoryDeleteBd3B55A2ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history entry.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/History/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=history_delete_bd3_b55_a2_error_mapper,
            request_options=request_options,
        )

    def history_get_by_activity_18775420(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetByActivity18775420ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given activity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/activities/{id}/history"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=history_get_by_activity18775420_error_mapper,
            request_options=request_options,
        )

    def history_get_by_company_d8603_d38(
        self,
        id_: str,
        *,
        show_for: ShowForOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetByCompanyD8603D38ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given company that is associated with a history item.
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
            url_template=self._server.default("/api/companies/{id}/history"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[ShowForOrStr | None]("showFor", show_for),
                param[FormatOrStr | None]("format", format_),
            ],
            decoder=json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=history_get_by_company_d8603_d38_error_mapper,
            request_options=request_options,
        )

    def history_get_by_contact_6664_d670(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetByContact6664D670ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact that is associated with a history item.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{id}/history"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=history_get_by_contact6664_d670_error_mapper,
            request_options=request_options,
        )

    def history_get_by_group_b093613_f(
        self,
        id_: str,
        *,
        show_for: ShowForHistoryGetByGroupB093613FOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetByGroupB093613FErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact that is associated with a history item.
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
            url_template=self._server.default("/api/groups/{id}/history"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[ShowForHistoryGetByGroupB093613FOrStr | None]("showFor", show_for),
                param[FormatOrStr | None]("format", format_),
            ],
            decoder=json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=history_get_by_group_b093613_f_error_mapper,
            request_options=request_options,
        )

    def history_get_by_opportunity_bc00064_d(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetByOpportunityBc00064DErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given opportunity that is associated with a history item.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{id}/history"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=history_get_by_opportunity_bc00064_d_error_mapper,
            request_options=request_options,
        )

    def history_get_e89_efec9(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsHistoriesHistory, HistoryGetE89Efec9ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given history entry.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/History/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[ActWebApiModelsHistoriesHistory],
            error_mapper=history_get_e89_efec9_error_mapper,
            request_options=request_options,
        )

    def history_get_f9_fa0741(
        self, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetF9Fa0741ErrorBody]:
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
            url_template=self._server.default("/api/History"),
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=history_get_f9_fa0741_error_mapper,
            request_options=request_options,
        )

    def history_patch_b2_b2_dd81(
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
    ) -> ApiResult[ActWebApiModelsHistoriesHistory, HistoryPatchB2B2Dd81ErrorBody]:
        """Send a ``PATCH`` request.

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
            http_method="PATCH",
            url_template=self._server.default("/api/History/{id}"),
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
            error_mapper=history_patch_b2_b2_dd81_error_mapper,
            request_options=request_options,
        )

    def history_post_e2_b6_cabd(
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
    ) -> ApiResult[ActWebApiModelsHistoriesHistory, HistoryPostE2B6CabdErrorBody]:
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
            url_template=self._server.default("/api/History"),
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
            error_mapper=history_post_e2_b6_cabd_error_mapper,
            request_options=request_options,
        )

    def history_put_contact_in_history_59_f6_f097(
        self, id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsHistoriesHistory, HistoryPutContactInHistory59F6F097ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            contact_id: The unique identifier (id) for a given contact that is associated with a history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/history/{id}/contacts/{contactId}"),
            path_params=[param[str]("id", id_), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[ActWebApiModelsHistoriesHistory],
            error_mapper=history_put_contact_in_history59_f6_f097_error_mapper,
            request_options=request_options,
        )

    def history_put_5_ef99_b3_d(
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
    ) -> ApiResult[ActWebApiModelsHistoriesHistory, HistoryPut5Ef99B3DErrorBody]:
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
            url_template=self._server.default("/api/History/{id}"),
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
            error_mapper=history_put5_ef99_b3_d_error_mapper,
            request_options=request_options,
        )


class AsyncHistoryWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def history_delete_contact_20_f52_d44(
        self, id_: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], HistoryDeleteContact20F52D44ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            contact_id: The unique identifier (id) for a given contact that is associated with history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/history/{id}/contacts/{contactId}"),
            path_params=[param[str]("id", id_), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=history_delete_contact20_f52_d44_error_mapper,
            request_options=request_options,
        )

    async def history_delete_bd3_b55_a2(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], HistoryDeleteBd3B55A2ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given history entry.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/History/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=history_delete_bd3_b55_a2_error_mapper,
            request_options=request_options,
        )

    async def history_get_by_activity_18775420(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetByActivity18775420ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given activity.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/activities/{id}/history"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=history_get_by_activity18775420_error_mapper,
            request_options=request_options,
        )

    async def history_get_by_company_d8603_d38(
        self,
        id_: str,
        *,
        show_for: ShowForOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetByCompanyD8603D38ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given company that is associated with a history item.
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
            url_template=self._server.default("/api/companies/{id}/history"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[ShowForOrStr | None]("showFor", show_for),
                param[FormatOrStr | None]("format", format_),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=history_get_by_company_d8603_d38_error_mapper,
            request_options=request_options,
        )

    async def history_get_by_contact_6664_d670(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetByContact6664D670ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact that is associated with a history item.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{id}/history"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=history_get_by_contact6664_d670_error_mapper,
            request_options=request_options,
        )

    async def history_get_by_group_b093613_f(
        self,
        id_: str,
        *,
        show_for: ShowForHistoryGetByGroupB093613FOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetByGroupB093613FErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact that is associated with a history item.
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
            url_template=self._server.default("/api/groups/{id}/history"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[ShowForHistoryGetByGroupB093613FOrStr | None]("showFor", show_for),
                param[FormatOrStr | None]("format", format_),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=history_get_by_group_b093613_f_error_mapper,
            request_options=request_options,
        )

    async def history_get_by_opportunity_bc00064_d(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetByOpportunityBc00064DErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given opportunity that is associated with a history item.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{id}/history"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=history_get_by_opportunity_bc00064_d_error_mapper,
            request_options=request_options,
        )

    async def history_get_e89_efec9(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsHistoriesHistory, HistoryGetE89Efec9ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given history entry.
            format_: Specifics different formats that the API can convert the details ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/History/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[ActWebApiModelsHistoriesHistory],
            error_mapper=history_get_e89_efec9_error_mapper,
            request_options=request_options,
        )

    async def history_get_f9_fa0741(
        self, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsHistoriesHistory], HistoryGetF9Fa0741ErrorBody]:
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
            url_template=self._server.default("/api/History"),
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsHistoriesHistory]],
            error_mapper=history_get_f9_fa0741_error_mapper,
            request_options=request_options,
        )

    async def history_patch_b2_b2_dd81(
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
    ) -> ApiResult[ActWebApiModelsHistoriesHistory, HistoryPatchB2B2Dd81ErrorBody]:
        """Send a ``PATCH`` request.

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
            http_method="PATCH",
            url_template=self._server.default("/api/History/{id}"),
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
            error_mapper=history_patch_b2_b2_dd81_error_mapper,
            request_options=request_options,
        )

    async def history_post_e2_b6_cabd(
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
    ) -> ApiResult[ActWebApiModelsHistoriesHistory, HistoryPostE2B6CabdErrorBody]:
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
            url_template=self._server.default("/api/History"),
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
            error_mapper=history_post_e2_b6_cabd_error_mapper,
            request_options=request_options,
        )

    async def history_put_contact_in_history_59_f6_f097(
        self, id_: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsHistoriesHistory, HistoryPutContactInHistory59F6F097ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given history item.
            contact_id: The unique identifier (id) for a given contact that is associated with a history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/history/{id}/contacts/{contactId}"),
            path_params=[param[str]("id", id_), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[ActWebApiModelsHistoriesHistory],
            error_mapper=history_put_contact_in_history59_f6_f097_error_mapper,
            request_options=request_options,
        )

    async def history_put_5_ef99_b3_d(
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
    ) -> ApiResult[ActWebApiModelsHistoriesHistory, HistoryPut5Ef99B3DErrorBody]:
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
            url_template=self._server.default("/api/History/{id}"),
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
            error_mapper=history_put5_ef99_b3_d_error_mapper,
            request_options=request_options,
        )
