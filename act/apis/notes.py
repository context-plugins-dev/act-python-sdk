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
from ..errors.notes_delete158_a8476_error import NotesDelete158A8476ErrorBody, notes_delete158_a8476_error_mapper
from ..errors.notes_delete_note_from_contact285_bfdc0_error import (
    NotesDeleteNoteFromContact285Bfdc0ErrorBody,
    notes_delete_note_from_contact285_bfdc0_error_mapper,
)
from ..errors.notes_deprecate_disassociate_note_from_contact_a08_a29_ee_error import (
    NotesDeprecateDisassociateNoteFromContactA08A29EeErrorBody,
    notes_deprecate_disassociate_note_from_contact_a08_a29_ee_error_mapper,
)
from ..errors.notes_disassociate_note_from_contact8_feb308_d_error import (
    NotesDisassociateNoteFromContact8Feb308DErrorBody,
    notes_disassociate_note_from_contact8_feb308_d_error_mapper,
)
from ..errors.notes_get2_c9_bcb52_error import NotesGet2C9Bcb52ErrorBody, notes_get2_c9_bcb52_error_mapper
from ..errors.notes_get82_ba5566_error import NotesGet82Ba5566ErrorBody, notes_get82_ba5566_error_mapper
from ..errors.notes_get_by_companies_afa93_dff_error import (
    NotesGetByCompaniesAfa93DffErrorBody,
    notes_get_by_companies_afa93_dff_error_mapper,
)
from ..errors.notes_get_by_contact0_ecbdd59_error import (
    NotesGetByContact0Ecbdd59ErrorBody,
    notes_get_by_contact0_ecbdd59_error_mapper,
)
from ..errors.notes_get_by_group032215_ff_error import (
    NotesGetByGroup032215FfErrorBody,
    notes_get_by_group032215_ff_error_mapper,
)
from ..errors.notes_get_by_group_dep998_be8_ab_error import (
    NotesGetByGroupDep998Be8AbErrorBody,
    notes_get_by_group_dep998_be8_ab_error_mapper,
)
from ..errors.notes_get_by_opportunity_db8_ccf05_error import (
    NotesGetByOpportunityDb8Ccf05ErrorBody,
    notes_get_by_opportunity_db8_ccf05_error_mapper,
)
from ..errors.notes_get_by_opportunity_deprecated8998_bfa6_error import (
    NotesGetByOpportunityDeprecated8998Bfa6ErrorBody,
    notes_get_by_opportunity_deprecated8998_bfa6_error_mapper,
)
from ..errors.notes_patch5_f3_a0_f8_f_error import NotesPatch5F3A0F8FErrorBody, notes_patch5_f3_a0_f8_f_error_mapper
from ..errors.notes_post_de6_d7616_error import NotesPostDe6D7616ErrorBody, notes_post_de6_d7616_error_mapper
from ..errors.notes_put3281_df1_b_error import NotesPut3281Df1BErrorBody, notes_put3281_df1_b_error_mapper
from ..errors.notes_put_contact_in_note_e698_d4_d1_error import (
    NotesPutContactInNoteE698D4D1ErrorBody,
    notes_put_contact_in_note_e698_d4_d1_error_mapper,
)
from ..models.act_web_api_models_attachments_attachment_variant_evjgva import (
    ActWebApiModelsAttachmentsAttachmentVariantEvjgva,
    ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict,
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
from ..models.act_web_api_models_notes_note import ActWebApiModelsNotesNote
from ..models.act_web_api_models_opportunities_embedded_opportunity import (
    ActWebApiModelsOpportunitiesEmbeddedOpportunity,
    ActWebApiModelsOpportunitiesEmbeddedOpportunityDict,
)
from ..models.enums.format import FormatOrStr
from ..models.enums.show_for import ShowForOrStr
from ..models.enums.show_for_notes_get_by_group032215_ff import ShowForNotesGetByGroup032215FfOrStr
from ..server.server import Server


class Notes:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = NotesWithRawResponse(client, server)

    def notes_deprecate_disassociate_note_from_contact_a08_a29_ee(
        self, id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given note.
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
            self._with_raw_response.notes_deprecate_disassociate_note_from_contact_a08_a29_ee(
                id_, contact_id, request_options=request_options
            ),
        )

    def notes_delete_note_from_contact_285_bfdc0(
        self, id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            contact_id: The unique identifier (id) for a given contact that is associated with a note.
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
            self._with_raw_response.notes_delete_note_from_contact_285_bfdc0(
                id_, contact_id, request_options=request_options
            ),
        )

    def notes_delete_158_a8476(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given note.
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
        return unwrap(self._with_raw_response.notes_delete_158_a8476(id_, request_options=request_options))

    def notes_disassociate_note_from_contact_8_feb308_d(
        self, id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given note.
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
            self._with_raw_response.notes_disassociate_note_from_contact_8_feb308_d(
                id_, contact_id, request_options=request_options
            ),
        )

    def notes_get_by_companies_afa93_dff(
        self,
        id_: str,
        *,
        show_for: ShowForOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsNotesNote]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given company that is associated with a note.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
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
            self._with_raw_response.notes_get_by_companies_afa93_dff(
                id_, show_for=show_for, format_=format_, request_options=request_options
            ),
        )

    def notes_get_by_contact_0_ecbdd59(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsNotesNote]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact that is associated with a note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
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
            self._with_raw_response.notes_get_by_contact_0_ecbdd59(
                id_, format_=format_, request_options=request_options
            ),
        )

    def notes_get_by_group_dep_998_be8_ab(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsNotesNote]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given group that is associated with a note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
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
            self._with_raw_response.notes_get_by_group_dep_998_be8_ab(
                id_, format_=format_, request_options=request_options
            ),
        )

    def notes_get_by_group_032215_ff(
        self,
        id_: str,
        *,
        show_for: ShowForNotesGetByGroup032215FfOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsNotesNote]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given group that is associated with a note.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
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
            self._with_raw_response.notes_get_by_group_032215_ff(
                id_, show_for=show_for, format_=format_, request_options=request_options
            ),
        )

    def notes_get_by_opportunity_deprecated_8998_bfa6(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsNotesNote]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given opportunity that is associated with a note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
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
            self._with_raw_response.notes_get_by_opportunity_deprecated_8998_bfa6(
                id_, format_=format_, request_options=request_options
            ),
        )

    def notes_get_by_opportunity_db8_ccf05(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsNotesNote]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given opportunity that is associated with a note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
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
            self._with_raw_response.notes_get_by_opportunity_db8_ccf05(
                id_, format_=format_, request_options=request_options
            ),
        )

    def notes_get_2_c9_bcb52(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsNotesNote:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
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
            self._with_raw_response.notes_get_2_c9_bcb52(id_, format_=format_, request_options=request_options)
        )

    def notes_get_82_ba5566(
        self, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsNotesNote]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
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
        return unwrap(self._with_raw_response.notes_get_82_ba5566(format_=format_, request_options=request_options))

    def notes_patch_5_f3_a0_f8_f(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager: str | None = None,
        record_manager_id: str | None = None,
        create_user_id: str | None = None,
        is_private: bool | None = None,
        note_text: str | None = None,
        note_type_id: int | None = None,
        display_date: RFC3339DateTime | None = None,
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
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsNotesNote:
        """NoteTypeID is optional. If not supplied, the existing note type is preserved. Passing an invalid NoteTypeID
        returns HTTP 400.

        Args:
            id_template: The unique identifier (id) for a given note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager: Value sent with the request.
            record_manager_id: Value sent with the request.
            create_user_id: Value sent with the request.
            is_private: Value sent with the request.
            note_text: Value sent with the request.
            note_type_id: The type of note. POST: optional — defaults to 100 (General) if omitted. PATCH: optional —
                existing value preserved if omitted. PUT: required — omitting returns 400.
            display_date: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this note entity.
            contacts: List of companies that are associated to this note entity.
            groups: List a groups that are associated to this note entity.
            opportunities: List a opportunities that are associated to this note entity.
            attachment: Gets the attachment referenced by this note.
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
            self._with_raw_response.notes_patch_5_f3_a0_f8_f(
                id_template,
                format_=format_,
                id_=id_,
                record_manager=record_manager,
                record_manager_id=record_manager_id,
                create_user_id=create_user_id,
                is_private=is_private,
                note_text=note_text,
                note_type_id=note_type_id,
                display_date=display_date,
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

    def notes_post_de6_d7616(
        self,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager: str | None = None,
        record_manager_id: str | None = None,
        create_user_id: str | None = None,
        is_private: bool | None = None,
        note_text: str | None = None,
        note_type_id: int | None = None,
        display_date: RFC3339DateTime | None = None,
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
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsNotesNote:
        """NoteTypeID is optional. If not supplied, it defaults to 100 (General).

        Args:
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager: Value sent with the request.
            record_manager_id: Value sent with the request.
            create_user_id: Value sent with the request.
            is_private: Value sent with the request.
            note_text: Value sent with the request.
            note_type_id: The type of note. POST: optional — defaults to 100 (General) if omitted. PATCH: optional —
                existing value preserved if omitted. PUT: required — omitting returns 400.
            display_date: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this note entity.
            contacts: List of companies that are associated to this note entity.
            groups: List a groups that are associated to this note entity.
            opportunities: List a opportunities that are associated to this note entity.
            attachment: Gets the attachment referenced by this note.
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
            self._with_raw_response.notes_post_de6_d7616(
                format_=format_,
                id_=id_,
                record_manager=record_manager,
                record_manager_id=record_manager_id,
                create_user_id=create_user_id,
                is_private=is_private,
                note_text=note_text,
                note_type_id=note_type_id,
                display_date=display_date,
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

    def notes_put_contact_in_note_e698_d4_d1(
        self, id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ActWebApiModelsNotesNote:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given note.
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
            self._with_raw_response.notes_put_contact_in_note_e698_d4_d1(
                id_, contact_id, request_options=request_options
            ),
        )

    def notes_put_3281_df1_b(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager: str | None = None,
        record_manager_id: str | None = None,
        create_user_id: str | None = None,
        is_private: bool | None = None,
        note_text: str | None = None,
        note_type_id: int | None = None,
        display_date: RFC3339DateTime | None = None,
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
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsNotesNote:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager: Value sent with the request.
            record_manager_id: Value sent with the request.
            create_user_id: Value sent with the request.
            is_private: Value sent with the request.
            note_text: Value sent with the request.
            note_type_id: The type of note. POST: optional — defaults to 100 (General) if omitted. PATCH: optional —
                existing value preserved if omitted. PUT: required — omitting returns 400.
            display_date: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this note entity.
            contacts: List of companies that are associated to this note entity.
            groups: List a groups that are associated to this note entity.
            opportunities: List a opportunities that are associated to this note entity.
            attachment: Gets the attachment referenced by this note.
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
            self._with_raw_response.notes_put_3281_df1_b(
                id_template,
                format_=format_,
                id_=id_,
                record_manager=record_manager,
                record_manager_id=record_manager_id,
                create_user_id=create_user_id,
                is_private=is_private,
                note_text=note_text,
                note_type_id=note_type_id,
                display_date=display_date,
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
    def with_raw_response(self) -> NotesWithRawResponse:
        return self._with_raw_response


class AsyncNotes:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncNotesWithRawResponse(client, server)

    async def notes_deprecate_disassociate_note_from_contact_a08_a29_ee(
        self, id_: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given note.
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
            await self._with_raw_response.notes_deprecate_disassociate_note_from_contact_a08_a29_ee(
                id_, contact_id, request_options=request_options
            ),
        )

    async def notes_delete_note_from_contact_285_bfdc0(
        self, id_: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            contact_id: The unique identifier (id) for a given contact that is associated with a note.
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
            await self._with_raw_response.notes_delete_note_from_contact_285_bfdc0(
                id_, contact_id, request_options=request_options
            ),
        )

    async def notes_delete_158_a8476(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given note.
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
        return unwrap(await self._with_raw_response.notes_delete_158_a8476(id_, request_options=request_options))

    async def notes_disassociate_note_from_contact_8_feb308_d(
        self, id_: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given note.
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
            await self._with_raw_response.notes_disassociate_note_from_contact_8_feb308_d(
                id_, contact_id, request_options=request_options
            ),
        )

    async def notes_get_by_companies_afa93_dff(
        self,
        id_: str,
        *,
        show_for: ShowForOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsNotesNote]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given company that is associated with a note.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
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
            await self._with_raw_response.notes_get_by_companies_afa93_dff(
                id_, show_for=show_for, format_=format_, request_options=request_options
            ),
        )

    async def notes_get_by_contact_0_ecbdd59(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsNotesNote]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact that is associated with a note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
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
            await self._with_raw_response.notes_get_by_contact_0_ecbdd59(
                id_, format_=format_, request_options=request_options
            ),
        )

    async def notes_get_by_group_dep_998_be8_ab(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsNotesNote]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given group that is associated with a note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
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
            await self._with_raw_response.notes_get_by_group_dep_998_be8_ab(
                id_, format_=format_, request_options=request_options
            ),
        )

    async def notes_get_by_group_032215_ff(
        self,
        id_: str,
        *,
        show_for: ShowForNotesGetByGroup032215FfOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsNotesNote]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given group that is associated with a note.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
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
            await self._with_raw_response.notes_get_by_group_032215_ff(
                id_, show_for=show_for, format_=format_, request_options=request_options
            ),
        )

    async def notes_get_by_opportunity_deprecated_8998_bfa6(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsNotesNote]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given opportunity that is associated with a note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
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
            await self._with_raw_response.notes_get_by_opportunity_deprecated_8998_bfa6(
                id_, format_=format_, request_options=request_options
            ),
        )

    async def notes_get_by_opportunity_db8_ccf05(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsNotesNote]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given opportunity that is associated with a note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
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
            await self._with_raw_response.notes_get_by_opportunity_db8_ccf05(
                id_, format_=format_, request_options=request_options
            ),
        )

    async def notes_get_2_c9_bcb52(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsNotesNote:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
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
            await self._with_raw_response.notes_get_2_c9_bcb52(id_, format_=format_, request_options=request_options)
        )

    async def notes_get_82_ba5566(
        self, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> list[ActWebApiModelsNotesNote]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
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
            await self._with_raw_response.notes_get_82_ba5566(format_=format_, request_options=request_options)
        )

    async def notes_patch_5_f3_a0_f8_f(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager: str | None = None,
        record_manager_id: str | None = None,
        create_user_id: str | None = None,
        is_private: bool | None = None,
        note_text: str | None = None,
        note_type_id: int | None = None,
        display_date: RFC3339DateTime | None = None,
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
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsNotesNote:
        """NoteTypeID is optional. If not supplied, the existing note type is preserved. Passing an invalid NoteTypeID
        returns HTTP 400.

        Args:
            id_template: The unique identifier (id) for a given note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager: Value sent with the request.
            record_manager_id: Value sent with the request.
            create_user_id: Value sent with the request.
            is_private: Value sent with the request.
            note_text: Value sent with the request.
            note_type_id: The type of note. POST: optional — defaults to 100 (General) if omitted. PATCH: optional —
                existing value preserved if omitted. PUT: required — omitting returns 400.
            display_date: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this note entity.
            contacts: List of companies that are associated to this note entity.
            groups: List a groups that are associated to this note entity.
            opportunities: List a opportunities that are associated to this note entity.
            attachment: Gets the attachment referenced by this note.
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
            await self._with_raw_response.notes_patch_5_f3_a0_f8_f(
                id_template,
                format_=format_,
                id_=id_,
                record_manager=record_manager,
                record_manager_id=record_manager_id,
                create_user_id=create_user_id,
                is_private=is_private,
                note_text=note_text,
                note_type_id=note_type_id,
                display_date=display_date,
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

    async def notes_post_de6_d7616(
        self,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager: str | None = None,
        record_manager_id: str | None = None,
        create_user_id: str | None = None,
        is_private: bool | None = None,
        note_text: str | None = None,
        note_type_id: int | None = None,
        display_date: RFC3339DateTime | None = None,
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
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsNotesNote:
        """NoteTypeID is optional. If not supplied, it defaults to 100 (General).

        Args:
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager: Value sent with the request.
            record_manager_id: Value sent with the request.
            create_user_id: Value sent with the request.
            is_private: Value sent with the request.
            note_text: Value sent with the request.
            note_type_id: The type of note. POST: optional — defaults to 100 (General) if omitted. PATCH: optional —
                existing value preserved if omitted. PUT: required — omitting returns 400.
            display_date: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this note entity.
            contacts: List of companies that are associated to this note entity.
            groups: List a groups that are associated to this note entity.
            opportunities: List a opportunities that are associated to this note entity.
            attachment: Gets the attachment referenced by this note.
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
            await self._with_raw_response.notes_post_de6_d7616(
                format_=format_,
                id_=id_,
                record_manager=record_manager,
                record_manager_id=record_manager_id,
                create_user_id=create_user_id,
                is_private=is_private,
                note_text=note_text,
                note_type_id=note_type_id,
                display_date=display_date,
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

    async def notes_put_contact_in_note_e698_d4_d1(
        self, id_: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ActWebApiModelsNotesNote:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given note.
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
            await self._with_raw_response.notes_put_contact_in_note_e698_d4_d1(
                id_, contact_id, request_options=request_options
            ),
        )

    async def notes_put_3281_df1_b(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager: str | None = None,
        record_manager_id: str | None = None,
        create_user_id: str | None = None,
        is_private: bool | None = None,
        note_text: str | None = None,
        note_type_id: int | None = None,
        display_date: RFC3339DateTime | None = None,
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
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsNotesNote:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager: Value sent with the request.
            record_manager_id: Value sent with the request.
            create_user_id: Value sent with the request.
            is_private: Value sent with the request.
            note_text: Value sent with the request.
            note_type_id: The type of note. POST: optional — defaults to 100 (General) if omitted. PATCH: optional —
                existing value preserved if omitted. PUT: required — omitting returns 400.
            display_date: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this note entity.
            contacts: List of companies that are associated to this note entity.
            groups: List a groups that are associated to this note entity.
            opportunities: List a opportunities that are associated to this note entity.
            attachment: Gets the attachment referenced by this note.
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
            await self._with_raw_response.notes_put_3281_df1_b(
                id_template,
                format_=format_,
                id_=id_,
                record_manager=record_manager,
                record_manager_id=record_manager_id,
                create_user_id=create_user_id,
                is_private=is_private,
                note_text=note_text,
                note_type_id=note_type_id,
                display_date=display_date,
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
    def with_raw_response(self) -> AsyncNotesWithRawResponse:
        return self._with_raw_response


class NotesWithRawResponse(BaseRawResponse[RawClient, Server]):
    def notes_deprecate_disassociate_note_from_contact_a08_a29_ee(
        self, id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], NotesDeprecateDisassociateNoteFromContactA08A29EeErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            contact_id: The unique identifier (id) for a given contact that is associated with history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/notes/{id}/contacts/{contactId}"),
            path_params=[param[str]("id", id_), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=notes_deprecate_disassociate_note_from_contact_a08_a29_ee_error_mapper,
            request_options=request_options,
        )

    def notes_delete_note_from_contact_285_bfdc0(
        self, id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], NotesDeleteNoteFromContact285Bfdc0ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            contact_id: The unique identifier (id) for a given contact that is associated with a note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/notes/{id}"),
            path_params=[param[str]("id", id_), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=notes_delete_note_from_contact285_bfdc0_error_mapper,
            request_options=request_options,
        )

    def notes_delete_158_a8476(
        self, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], NotesDelete158A8476ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/notes/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=notes_delete158_a8476_error_mapper,
            request_options=request_options,
        )

    def notes_disassociate_note_from_contact_8_feb308_d(
        self, id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], NotesDisassociateNoteFromContact8Feb308DErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            contact_id: The unique identifier (id) for a given contact that is associated with history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/notes/{id}/contacts/{contactId}"),
            path_params=[param[str]("id", id_), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[dict[str, Any]],
            error_mapper=notes_disassociate_note_from_contact8_feb308_d_error_mapper,
            request_options=request_options,
        )

    def notes_get_by_companies_afa93_dff(
        self,
        id_: str,
        *,
        show_for: ShowForOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsNotesNote], NotesGetByCompaniesAfa93DffErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given company that is associated with a note.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/{id}/notes"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[ShowForOrStr | None]("showFor", show_for),
                param[FormatOrStr | None]("format", format_),
            ],
            decoder=json_decoder[list[ActWebApiModelsNotesNote]],
            error_mapper=notes_get_by_companies_afa93_dff_error_mapper,
            request_options=request_options,
        )

    def notes_get_by_contact_0_ecbdd59(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsNotesNote], NotesGetByContact0Ecbdd59ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact that is associated with a note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{id}/notes"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsNotesNote]],
            error_mapper=notes_get_by_contact0_ecbdd59_error_mapper,
            request_options=request_options,
        )

    def notes_get_by_group_dep_998_be8_ab(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsNotesNote], NotesGetByGroupDep998Be8AbErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given group that is associated with a note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/group/{id}/notes"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsNotesNote]],
            error_mapper=notes_get_by_group_dep998_be8_ab_error_mapper,
            request_options=request_options,
        )

    def notes_get_by_group_032215_ff(
        self,
        id_: str,
        *,
        show_for: ShowForNotesGetByGroup032215FfOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsNotesNote], NotesGetByGroup032215FfErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given group that is associated with a note.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups/{id}/notes"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[ShowForNotesGetByGroup032215FfOrStr | None]("showFor", show_for),
                param[FormatOrStr | None]("format", format_),
            ],
            decoder=json_decoder[list[ActWebApiModelsNotesNote]],
            error_mapper=notes_get_by_group032215_ff_error_mapper,
            request_options=request_options,
        )

    def notes_get_by_opportunity_deprecated_8998_bfa6(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsNotesNote], NotesGetByOpportunityDeprecated8998Bfa6ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given opportunity that is associated with a note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/{id}/notes"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsNotesNote]],
            error_mapper=notes_get_by_opportunity_deprecated8998_bfa6_error_mapper,
            request_options=request_options,
        )

    def notes_get_by_opportunity_db8_ccf05(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsNotesNote], NotesGetByOpportunityDb8Ccf05ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given opportunity that is associated with a note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{id}/notes"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsNotesNote]],
            error_mapper=notes_get_by_opportunity_db8_ccf05_error_mapper,
            request_options=request_options,
        )

    def notes_get_2_c9_bcb52(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsNotesNote, NotesGet2C9Bcb52ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/notes/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[ActWebApiModelsNotesNote],
            error_mapper=notes_get2_c9_bcb52_error_mapper,
            request_options=request_options,
        )

    def notes_get_82_ba5566(
        self, *, format_: FormatOrStr | None = None, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsNotesNote], NotesGet82Ba5566ErrorBody]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/notes"),
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=json_decoder[list[ActWebApiModelsNotesNote]],
            error_mapper=notes_get82_ba5566_error_mapper,
            request_options=request_options,
        )

    def notes_patch_5_f3_a0_f8_f(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager: str | None = None,
        record_manager_id: str | None = None,
        create_user_id: str | None = None,
        is_private: bool | None = None,
        note_text: str | None = None,
        note_type_id: int | None = None,
        display_date: RFC3339DateTime | None = None,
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
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsNotesNote, NotesPatch5F3A0F8FErrorBody]:
        """NoteTypeID is optional. If not supplied, the existing note type is preserved. Passing an invalid NoteTypeID
        returns HTTP 400.

        Args:
            id_template: The unique identifier (id) for a given note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager: Value sent with the request.
            record_manager_id: Value sent with the request.
            create_user_id: Value sent with the request.
            is_private: Value sent with the request.
            note_text: Value sent with the request.
            note_type_id: The type of note. POST: optional — defaults to 100 (General) if omitted. PATCH: optional —
                existing value preserved if omitted. PUT: required — omitting returns 400.
            display_date: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this note entity.
            contacts: List of companies that are associated to this note entity.
            groups: List a groups that are associated to this note entity.
            opportunities: List a opportunities that are associated to this note entity.
            attachment: Gets the attachment referenced by this note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/notes/{id}"),
            path_params=[param[str]("id", id_template)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("recordManager", record_manager),
                param[str | None]("recordManagerID", record_manager_id),
                param[str | None]("createUserID", create_user_id),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("noteText", note_text),
                param[int | None]("noteTypeID", note_type_id),
                param[RFC3339DateTime | None]("displayDate", display_date),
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
                        ActWebApiModelsAttachmentsAttachmentVariantEvjgva
                        | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
                        | None
                    )
                ]("attachment", attachment),
            ),
            decoder=json_decoder[ActWebApiModelsNotesNote],
            error_mapper=notes_patch5_f3_a0_f8_f_error_mapper,
            request_options=request_options,
        )

    def notes_post_de6_d7616(
        self,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager: str | None = None,
        record_manager_id: str | None = None,
        create_user_id: str | None = None,
        is_private: bool | None = None,
        note_text: str | None = None,
        note_type_id: int | None = None,
        display_date: RFC3339DateTime | None = None,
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
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsNotesNote, NotesPostDe6D7616ErrorBody]:
        """NoteTypeID is optional. If not supplied, it defaults to 100 (General).

        Args:
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager: Value sent with the request.
            record_manager_id: Value sent with the request.
            create_user_id: Value sent with the request.
            is_private: Value sent with the request.
            note_text: Value sent with the request.
            note_type_id: The type of note. POST: optional — defaults to 100 (General) if omitted. PATCH: optional —
                existing value preserved if omitted. PUT: required — omitting returns 400.
            display_date: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this note entity.
            contacts: List of companies that are associated to this note entity.
            groups: List a groups that are associated to this note entity.
            opportunities: List a opportunities that are associated to this note entity.
            attachment: Gets the attachment referenced by this note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/notes"),
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("recordManager", record_manager),
                param[str | None]("recordManagerID", record_manager_id),
                param[str | None]("createUserID", create_user_id),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("noteText", note_text),
                param[int | None]("noteTypeID", note_type_id),
                param[RFC3339DateTime | None]("displayDate", display_date),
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
                        ActWebApiModelsAttachmentsAttachmentVariantEvjgva
                        | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
                        | None
                    )
                ]("attachment", attachment),
            ),
            decoder=json_decoder[ActWebApiModelsNotesNote],
            error_mapper=notes_post_de6_d7616_error_mapper,
            request_options=request_options,
        )

    def notes_put_contact_in_note_e698_d4_d1(
        self, id_: str, contact_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsNotesNote, NotesPutContactInNoteE698D4D1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            contact_id: The unique identifier (id) for a given contact that is associated with a history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/notes/{id}/contacts/{contactId}"),
            path_params=[param[str]("id", id_), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[ActWebApiModelsNotesNote],
            error_mapper=notes_put_contact_in_note_e698_d4_d1_error_mapper,
            request_options=request_options,
        )

    def notes_put_3281_df1_b(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager: str | None = None,
        record_manager_id: str | None = None,
        create_user_id: str | None = None,
        is_private: bool | None = None,
        note_text: str | None = None,
        note_type_id: int | None = None,
        display_date: RFC3339DateTime | None = None,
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
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsNotesNote, NotesPut3281Df1BErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager: Value sent with the request.
            record_manager_id: Value sent with the request.
            create_user_id: Value sent with the request.
            is_private: Value sent with the request.
            note_text: Value sent with the request.
            note_type_id: The type of note. POST: optional — defaults to 100 (General) if omitted. PATCH: optional —
                existing value preserved if omitted. PUT: required — omitting returns 400.
            display_date: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this note entity.
            contacts: List of companies that are associated to this note entity.
            groups: List a groups that are associated to this note entity.
            opportunities: List a opportunities that are associated to this note entity.
            attachment: Gets the attachment referenced by this note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/notes/{id}"),
            path_params=[param[str]("id", id_template)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("recordManager", record_manager),
                param[str | None]("recordManagerID", record_manager_id),
                param[str | None]("createUserID", create_user_id),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("noteText", note_text),
                param[int | None]("noteTypeID", note_type_id),
                param[RFC3339DateTime | None]("displayDate", display_date),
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
                        ActWebApiModelsAttachmentsAttachmentVariantEvjgva
                        | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
                        | None
                    )
                ]("attachment", attachment),
            ),
            decoder=json_decoder[ActWebApiModelsNotesNote],
            error_mapper=notes_put3281_df1_b_error_mapper,
            request_options=request_options,
        )


class AsyncNotesWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def notes_deprecate_disassociate_note_from_contact_a08_a29_ee(
        self, id_: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], NotesDeprecateDisassociateNoteFromContactA08A29EeErrorBody]:
        """Send a ``POST`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            contact_id: The unique identifier (id) for a given contact that is associated with history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/notes/{id}/contacts/{contactId}"),
            path_params=[param[str]("id", id_), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=notes_deprecate_disassociate_note_from_contact_a08_a29_ee_error_mapper,
            request_options=request_options,
        )

    async def notes_delete_note_from_contact_285_bfdc0(
        self, id_: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], NotesDeleteNoteFromContact285Bfdc0ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            contact_id: The unique identifier (id) for a given contact that is associated with a note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/notes/{id}"),
            path_params=[param[str]("id", id_), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=notes_delete_note_from_contact285_bfdc0_error_mapper,
            request_options=request_options,
        )

    async def notes_delete_158_a8476(
        self, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], NotesDelete158A8476ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/notes/{id}"),
            path_params=[param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=notes_delete158_a8476_error_mapper,
            request_options=request_options,
        )

    async def notes_disassociate_note_from_contact_8_feb308_d(
        self, id_: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], NotesDisassociateNoteFromContact8Feb308DErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            contact_id: The unique identifier (id) for a given contact that is associated with history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/notes/{id}/contacts/{contactId}"),
            path_params=[param[str]("id", id_), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=notes_disassociate_note_from_contact8_feb308_d_error_mapper,
            request_options=request_options,
        )

    async def notes_get_by_companies_afa93_dff(
        self,
        id_: str,
        *,
        show_for: ShowForOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsNotesNote], NotesGetByCompaniesAfa93DffErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given company that is associated with a note.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/companies/{id}/notes"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[ShowForOrStr | None]("showFor", show_for),
                param[FormatOrStr | None]("format", format_),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsNotesNote]],
            error_mapper=notes_get_by_companies_afa93_dff_error_mapper,
            request_options=request_options,
        )

    async def notes_get_by_contact_0_ecbdd59(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsNotesNote], NotesGetByContact0Ecbdd59ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given contact that is associated with a note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{id}/notes"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsNotesNote]],
            error_mapper=notes_get_by_contact0_ecbdd59_error_mapper,
            request_options=request_options,
        )

    async def notes_get_by_group_dep_998_be8_ab(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsNotesNote], NotesGetByGroupDep998Be8AbErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given group that is associated with a note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/group/{id}/notes"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsNotesNote]],
            error_mapper=notes_get_by_group_dep998_be8_ab_error_mapper,
            request_options=request_options,
        )

    async def notes_get_by_group_032215_ff(
        self,
        id_: str,
        *,
        show_for: ShowForNotesGetByGroup032215FfOrStr | None = None,
        format_: FormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[list[ActWebApiModelsNotesNote], NotesGetByGroup032215FfErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given group that is associated with a note.
            show_for: Filtering based on associations: 0 = All associations, 1 = Company associations, 2 = Company
                contact associations.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/groups/{id}/notes"),
            path_params=[param[str]("id", id_)],
            query_params=[
                param[ShowForNotesGetByGroup032215FfOrStr | None]("showFor", show_for),
                param[FormatOrStr | None]("format", format_),
            ],
            decoder=async_json_decoder[list[ActWebApiModelsNotesNote]],
            error_mapper=notes_get_by_group032215_ff_error_mapper,
            request_options=request_options,
        )

    async def notes_get_by_opportunity_deprecated_8998_bfa6(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsNotesNote], NotesGetByOpportunityDeprecated8998Bfa6ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given opportunity that is associated with a note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunity/{id}/notes"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsNotesNote]],
            error_mapper=notes_get_by_opportunity_deprecated8998_bfa6_error_mapper,
            request_options=request_options,
        )

    async def notes_get_by_opportunity_db8_ccf05(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsNotesNote], NotesGetByOpportunityDb8Ccf05ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given opportunity that is associated with a note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/opportunities/{id}/notes"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsNotesNote]],
            error_mapper=notes_get_by_opportunity_db8_ccf05_error_mapper,
            request_options=request_options,
        )

    async def notes_get_2_c9_bcb52(
        self, id_: str, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsNotesNote, NotesGet2C9Bcb52ErrorBody]:
        """Send a ``GET`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/notes/{id}"),
            path_params=[param[str]("id", id_)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[ActWebApiModelsNotesNote],
            error_mapper=notes_get2_c9_bcb52_error_mapper,
            request_options=request_options,
        )

    async def notes_get_82_ba5566(
        self, *, format_: FormatOrStr | None = None, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[list[ActWebApiModelsNotesNote], NotesGet82Ba5566ErrorBody]:
        """Send a ``GET`` request.

        Args:
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/notes"),
            query_params=[param[FormatOrStr | None]("format", format_)],
            decoder=async_json_decoder[list[ActWebApiModelsNotesNote]],
            error_mapper=notes_get82_ba5566_error_mapper,
            request_options=request_options,
        )

    async def notes_patch_5_f3_a0_f8_f(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager: str | None = None,
        record_manager_id: str | None = None,
        create_user_id: str | None = None,
        is_private: bool | None = None,
        note_text: str | None = None,
        note_type_id: int | None = None,
        display_date: RFC3339DateTime | None = None,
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
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsNotesNote, NotesPatch5F3A0F8FErrorBody]:
        """NoteTypeID is optional. If not supplied, the existing note type is preserved. Passing an invalid NoteTypeID
        returns HTTP 400.

        Args:
            id_template: The unique identifier (id) for a given note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager: Value sent with the request.
            record_manager_id: Value sent with the request.
            create_user_id: Value sent with the request.
            is_private: Value sent with the request.
            note_text: Value sent with the request.
            note_type_id: The type of note. POST: optional — defaults to 100 (General) if omitted. PATCH: optional —
                existing value preserved if omitted. PUT: required — omitting returns 400.
            display_date: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this note entity.
            contacts: List of companies that are associated to this note entity.
            groups: List a groups that are associated to this note entity.
            opportunities: List a opportunities that are associated to this note entity.
            attachment: Gets the attachment referenced by this note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/api/notes/{id}"),
            path_params=[param[str]("id", id_template)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("recordManager", record_manager),
                param[str | None]("recordManagerID", record_manager_id),
                param[str | None]("createUserID", create_user_id),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("noteText", note_text),
                param[int | None]("noteTypeID", note_type_id),
                param[RFC3339DateTime | None]("displayDate", display_date),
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
                        ActWebApiModelsAttachmentsAttachmentVariantEvjgva
                        | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
                        | None
                    )
                ]("attachment", attachment),
            ),
            decoder=async_json_decoder[ActWebApiModelsNotesNote],
            error_mapper=notes_patch5_f3_a0_f8_f_error_mapper,
            request_options=request_options,
        )

    async def notes_post_de6_d7616(
        self,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager: str | None = None,
        record_manager_id: str | None = None,
        create_user_id: str | None = None,
        is_private: bool | None = None,
        note_text: str | None = None,
        note_type_id: int | None = None,
        display_date: RFC3339DateTime | None = None,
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
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsNotesNote, NotesPostDe6D7616ErrorBody]:
        """NoteTypeID is optional. If not supplied, it defaults to 100 (General).

        Args:
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager: Value sent with the request.
            record_manager_id: Value sent with the request.
            create_user_id: Value sent with the request.
            is_private: Value sent with the request.
            note_text: Value sent with the request.
            note_type_id: The type of note. POST: optional — defaults to 100 (General) if omitted. PATCH: optional —
                existing value preserved if omitted. PUT: required — omitting returns 400.
            display_date: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this note entity.
            contacts: List of companies that are associated to this note entity.
            groups: List a groups that are associated to this note entity.
            opportunities: List a opportunities that are associated to this note entity.
            attachment: Gets the attachment referenced by this note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/api/notes"),
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("recordManager", record_manager),
                param[str | None]("recordManagerID", record_manager_id),
                param[str | None]("createUserID", create_user_id),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("noteText", note_text),
                param[int | None]("noteTypeID", note_type_id),
                param[RFC3339DateTime | None]("displayDate", display_date),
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
                        ActWebApiModelsAttachmentsAttachmentVariantEvjgva
                        | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
                        | None
                    )
                ]("attachment", attachment),
            ),
            decoder=async_json_decoder[ActWebApiModelsNotesNote],
            error_mapper=notes_post_de6_d7616_error_mapper,
            request_options=request_options,
        )

    async def notes_put_contact_in_note_e698_d4_d1(
        self, id_: str, contact_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ActWebApiModelsNotesNote, NotesPutContactInNoteE698D4D1ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_: The unique identifier (id) for a given note.
            contact_id: The unique identifier (id) for a given contact that is associated with a history item.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/notes/{id}/contacts/{contactId}"),
            path_params=[param[str]("id", id_), param[str]("contactId", contact_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[ActWebApiModelsNotesNote],
            error_mapper=notes_put_contact_in_note_e698_d4_d1_error_mapper,
            request_options=request_options,
        )

    async def notes_put_3281_df1_b(
        self,
        id_template: str,
        *,
        format_: FormatOrStr | None = None,
        id_: str | None = None,
        record_manager: str | None = None,
        record_manager_id: str | None = None,
        create_user_id: str | None = None,
        is_private: bool | None = None,
        note_text: str | None = None,
        note_type_id: int | None = None,
        display_date: RFC3339DateTime | None = None,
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
            ActWebApiModelsAttachmentsAttachmentVariantEvjgva
            | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
            | None
        ) = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsNotesNote, NotesPut3281Df1BErrorBody]:
        """Send a ``PUT`` request.

        Args:
            id_template: The unique identifier (id) for a given note.
            format_: Specifics different formats that the API can convert the noteText ((RichText (Default), PlainText,
                and HyperText).
            id_: Value sent with the request.
            record_manager: Value sent with the request.
            record_manager_id: Value sent with the request.
            create_user_id: Value sent with the request.
            is_private: Value sent with the request.
            note_text: Value sent with the request.
            note_type_id: The type of note. POST: optional — defaults to 100 (General) if omitted. PATCH: optional —
                existing value preserved if omitted. PUT: required — omitting returns 400.
            display_date: Value sent with the request.
            created: Value sent with the request.
            edited: Value sent with the request.
            companies: List of companies that are associated to this note entity.
            contacts: List of companies that are associated to this note entity.
            groups: List a groups that are associated to this note entity.
            opportunities: List a opportunities that are associated to this note entity.
            attachment: Gets the attachment referenced by this note.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/notes/{id}"),
            path_params=[param[str]("id", id_template)],
            query_params=[param[FormatOrStr | None]("format", format_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[str | None]("id", id_),
                param[str | None]("recordManager", record_manager),
                param[str | None]("recordManagerID", record_manager_id),
                param[str | None]("createUserID", create_user_id),
                param[bool | None]("isPrivate", is_private),
                param[str | None]("noteText", note_text),
                param[int | None]("noteTypeID", note_type_id),
                param[RFC3339DateTime | None]("displayDate", display_date),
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
                        ActWebApiModelsAttachmentsAttachmentVariantEvjgva
                        | ActWebApiModelsAttachmentsAttachmentVariantEvjgvaDict
                        | None
                    )
                ]("attachment", attachment),
            ),
            decoder=async_json_decoder[ActWebApiModelsNotesNote],
            error_mapper=notes_put3281_df1_b_error_mapper,
            request_options=request_options,
        )
