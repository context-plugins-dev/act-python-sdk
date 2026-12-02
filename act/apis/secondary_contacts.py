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
from ..errors.secondary_contacts_delete33369209_error import (
    SecondaryContactsDelete33369209ErrorBody,
    secondary_contacts_delete33369209_error_mapper,
)
from ..errors.secondary_contacts_get5_ae7_c09_d_error import (
    SecondaryContactsGet5Ae7C09DErrorBody,
    secondary_contacts_get5_ae7_c09_d_error_mapper,
)
from ..errors.secondary_contacts_get_cd9_bb980_error import (
    SecondaryContactsGetCd9Bb980ErrorBody,
    secondary_contacts_get_cd9_bb980_error_mapper,
)
from ..errors.secondary_contacts_patch29_cc2_e85_error import (
    SecondaryContactsPatch29Cc2E85ErrorBody,
    secondary_contacts_patch29_cc2_e85_error_mapper,
)
from ..errors.secondary_contacts_post_c7_cbe102_error import (
    SecondaryContactsPostC7Cbe102ErrorBody,
    secondary_contacts_post_c7_cbe102_error_mapper,
)
from ..errors.secondary_contacts_put5975_aaf3_error import (
    SecondaryContactsPut5975Aaf3ErrorBody,
    secondary_contacts_put5975_aaf3_error_mapper,
)
from ..errors.secondary_contacts_put_promote_baf24408_error import (
    SecondaryContactsPutPromoteBaf24408ErrorBody,
    secondary_contacts_put_promote_baf24408_error_mapper,
)
from ..models.act_web_api_models_address1_act_web_api_secondary_contacts_api import (
    ActWebApiModelsAddress1ActWebApiSecondaryContactsApi,
    ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict,
)
from ..models.act_web_api_models_address2_act_web_api_secondary_contacts_api import (
    ActWebApiModelsAddress2ActWebApiSecondaryContactsApi,
    ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict,
)
from ..models.act_web_api_models_contacts_contact_act_web_api_secondary_contacts_api import (
    ActWebApiModelsContactsContactActWebApiSecondaryContactsApi,
)
from ..models.enums.phone_format import PhoneFormatOrStr
from ..server.server import Server


class SecondaryContacts:
    def __init__(self, client: RawClient, server: Server) -> None:
        self._with_raw_response = SecondaryContactsWithRawResponse(client, server)

    def secondary_contacts_delete_33369209(
        self, contact_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_: The unique identifier (id) for a given secondary contact.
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
            self._with_raw_response.secondary_contacts_delete_33369209(contact_id, id_, request_options=request_options)
        )

    def secondary_contacts_get_5_ae7_c09_d(
        self,
        contact_id: str,
        id_: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsContactActWebApiSecondaryContactsApi:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_: The unique identifier (id) for a given contact.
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
            self._with_raw_response.secondary_contacts_get_5_ae7_c09_d(
                contact_id, id_, phone_format=phone_format, request_options=request_options
            ),
        )

    def secondary_contacts_get_cd9_bb980(
        self,
        contact_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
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
            self._with_raw_response.secondary_contacts_get_cd9_bb980(
                contact_id, phone_format=phone_format, request_options=request_options
            ),
        )

    def secondary_contacts_patch_29_cc2_e85(
        self,
        contact_id: str,
        id_template: str,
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
        business_address: (
            ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        home_address: (
            ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        custom_fields: dict[str, Any] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsContactActWebApiSecondaryContactsApi:
        """Send a ``PATCH`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_template: The unique identifier (id) for a given secondary contact.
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
            self._with_raw_response.secondary_contacts_patch_29_cc2_e85(
                contact_id,
                id_template,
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

    def secondary_contacts_post_c7_cbe102(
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
        business_address: (
            ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        home_address: (
            ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        custom_fields: dict[str, Any] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsContactActWebApiSecondaryContactsApi:
        """Send a ``POST`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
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
            self._with_raw_response.secondary_contacts_post_c7_cbe102(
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

    def secondary_contacts_put_promote_baf24408(
        self, contact_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_: The unique identifier (id) for a given secondary contact.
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
            self._with_raw_response.secondary_contacts_put_promote_baf24408(
                contact_id, id_, request_options=request_options
            ),
        )

    def secondary_contacts_put_5975_aaf3(
        self,
        contact_id: str,
        id_template: str,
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
        business_address: (
            ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        home_address: (
            ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        custom_fields: dict[str, Any] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsContactActWebApiSecondaryContactsApi:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_template: The unique identifier (id) for a given secondary contact.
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
            self._with_raw_response.secondary_contacts_put_5975_aaf3(
                contact_id,
                id_template,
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

    @property
    def with_raw_response(self) -> SecondaryContactsWithRawResponse:
        return self._with_raw_response


class AsyncSecondaryContacts:
    def __init__(self, client: AsyncRawClient, server: Server) -> None:
        self._with_raw_response = AsyncSecondaryContactsWithRawResponse(client, server)

    async def secondary_contacts_delete_33369209(
        self, contact_id: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_: The unique identifier (id) for a given secondary contact.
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
            await self._with_raw_response.secondary_contacts_delete_33369209(
                contact_id, id_, request_options=request_options
            ),
        )

    async def secondary_contacts_get_5_ae7_c09_d(
        self,
        contact_id: str,
        id_: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsContactActWebApiSecondaryContactsApi:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_: The unique identifier (id) for a given contact.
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
            await self._with_raw_response.secondary_contacts_get_5_ae7_c09_d(
                contact_id, id_, phone_format=phone_format, request_options=request_options
            ),
        )

    async def secondary_contacts_get_cd9_bb980(
        self,
        contact_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> list[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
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
            await self._with_raw_response.secondary_contacts_get_cd9_bb980(
                contact_id, phone_format=phone_format, request_options=request_options
            ),
        )

    async def secondary_contacts_patch_29_cc2_e85(
        self,
        contact_id: str,
        id_template: str,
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
        business_address: (
            ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        home_address: (
            ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        custom_fields: dict[str, Any] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsContactActWebApiSecondaryContactsApi:
        """Send a ``PATCH`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_template: The unique identifier (id) for a given secondary contact.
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
            await self._with_raw_response.secondary_contacts_patch_29_cc2_e85(
                contact_id,
                id_template,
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

    async def secondary_contacts_post_c7_cbe102(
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
        business_address: (
            ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        home_address: (
            ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        custom_fields: dict[str, Any] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsContactActWebApiSecondaryContactsApi:
        """Send a ``POST`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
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
            await self._with_raw_response.secondary_contacts_post_c7_cbe102(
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

    async def secondary_contacts_put_promote_baf24408(
        self, contact_id: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> Any:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_: The unique identifier (id) for a given secondary contact.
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
            await self._with_raw_response.secondary_contacts_put_promote_baf24408(
                contact_id, id_, request_options=request_options
            ),
        )

    async def secondary_contacts_put_5975_aaf3(
        self,
        contact_id: str,
        id_template: str,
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
        business_address: (
            ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        home_address: (
            ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        custom_fields: dict[str, Any] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ActWebApiModelsContactsContactActWebApiSecondaryContactsApi:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_template: The unique identifier (id) for a given secondary contact.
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
            await self._with_raw_response.secondary_contacts_put_5975_aaf3(
                contact_id,
                id_template,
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

    @property
    def with_raw_response(self) -> AsyncSecondaryContactsWithRawResponse:
        return self._with_raw_response


class SecondaryContactsWithRawResponse(BaseRawResponse[RawClient, Server]):
    def secondary_contacts_delete_33369209(
        self, contact_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, SecondaryContactsDelete33369209ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_: The unique identifier (id) for a given secondary contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/secondary-contacts/{id}"),
            path_params=[param[str]("contactId", contact_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[Any],
            error_mapper=secondary_contacts_delete33369209_error_mapper,
            request_options=request_options,
        )

    def secondary_contacts_get_5_ae7_c09_d(
        self,
        contact_id: str,
        id_: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi, SecondaryContactsGet5Ae7C09DErrorBody]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_: The unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{contactId}/secondary-contacts/{id}"),
            path_params=[param[str]("contactId", contact_id), param[str]("id", id_)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=json_decoder[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi],
            error_mapper=secondary_contacts_get5_ae7_c09_d_error_mapper,
            request_options=request_options,
        )

    def secondary_contacts_get_cd9_bb980(
        self,
        contact_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi], SecondaryContactsGetCd9Bb980ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{contactId}/secondary-contacts"),
            path_params=[param[str]("contactId", contact_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=json_decoder[list[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi]],
            error_mapper=secondary_contacts_get_cd9_bb980_error_mapper,
            request_options=request_options,
        )

    def secondary_contacts_patch_29_cc2_e85(
        self,
        contact_id: str,
        id_template: str,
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
        business_address: (
            ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        home_address: (
            ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        custom_fields: dict[str, Any] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsContactsContactActWebApiSecondaryContactsApi, SecondaryContactsPatch29Cc2E85ErrorBody
    ]:
        """Send a ``PATCH`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_template: The unique identifier (id) for a given secondary contact.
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
            url_template=self._server.default("/api/contacts/{contactId}/secondary-contacts/{id}"),
            path_params=[param[str]("contactId", contact_id), param[str]("id", id_template)],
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
                param[
                    (
                        ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
                        | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
                        | None
                    )
                ]("businessAddress", business_address),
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
                param[
                    (
                        ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
                        | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
                        | None
                    )
                ]("homeAddress", home_address),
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
                param[dict[str, Any] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi],
            error_mapper=secondary_contacts_patch29_cc2_e85_error_mapper,
            request_options=request_options,
        )

    def secondary_contacts_post_c7_cbe102(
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
        business_address: (
            ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        home_address: (
            ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        custom_fields: dict[str, Any] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi, SecondaryContactsPostC7Cbe102ErrorBody]:
        """Send a ``POST`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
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
            url_template=self._server.default("/api/contacts/{contactId}/secondary-contacts"),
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
                param[
                    (
                        ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
                        | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
                        | None
                    )
                ]("businessAddress", business_address),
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
                param[
                    (
                        ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
                        | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
                        | None
                    )
                ]("homeAddress", home_address),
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
                param[dict[str, Any] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi],
            error_mapper=secondary_contacts_post_c7_cbe102_error_mapper,
            request_options=request_options,
        )

    def secondary_contacts_put_promote_baf24408(
        self, contact_id: str, id_: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[Any, SecondaryContactsPutPromoteBaf24408ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_: The unique identifier (id) for a given secondary contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/secondary-contacts/{id}/promote"),
            path_params=[param[str]("contactId", contact_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=json_decoder[Any],
            error_mapper=secondary_contacts_put_promote_baf24408_error_mapper,
            request_options=request_options,
        )

    def secondary_contacts_put_5975_aaf3(
        self,
        contact_id: str,
        id_template: str,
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
        business_address: (
            ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        home_address: (
            ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        custom_fields: dict[str, Any] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi, SecondaryContactsPut5975Aaf3ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_template: The unique identifier (id) for a given secondary contact.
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
            url_template=self._server.default("/api/contacts/{contactId}/secondary-contacts/{id}"),
            path_params=[param[str]("contactId", contact_id), param[str]("id", id_template)],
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
                param[
                    (
                        ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
                        | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
                        | None
                    )
                ]("businessAddress", business_address),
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
                param[
                    (
                        ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
                        | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
                        | None
                    )
                ]("homeAddress", home_address),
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
                param[dict[str, Any] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=json_decoder[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi],
            error_mapper=secondary_contacts_put5975_aaf3_error_mapper,
            request_options=request_options,
        )


class AsyncSecondaryContactsWithRawResponse(BaseRawResponse[AsyncRawClient, Server]):
    async def secondary_contacts_delete_33369209(
        self, contact_id: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, SecondaryContactsDelete33369209ErrorBody]:
        """Send a ``DELETE`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_: The unique identifier (id) for a given secondary contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/api/contacts/{contactId}/secondary-contacts/{id}"),
            path_params=[param[str]("contactId", contact_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[Any],
            error_mapper=secondary_contacts_delete33369209_error_mapper,
            request_options=request_options,
        )

    async def secondary_contacts_get_5_ae7_c09_d(
        self,
        contact_id: str,
        id_: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi, SecondaryContactsGet5Ae7C09DErrorBody]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_: The unique identifier (id) for a given contact.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{contactId}/secondary-contacts/{id}"),
            path_params=[param[str]("contactId", contact_id), param[str]("id", id_)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=async_json_decoder[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi],
            error_mapper=secondary_contacts_get5_ae7_c09_d_error_mapper,
            request_options=request_options,
        )

    async def secondary_contacts_get_cd9_bb980(
        self,
        contact_id: str,
        *,
        phone_format: PhoneFormatOrStr | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        list[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi], SecondaryContactsGetCd9Bb980ErrorBody
    ]:
        """Send a ``GET`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            phone_format: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/api/contacts/{contactId}/secondary-contacts"),
            path_params=[param[str]("contactId", contact_id)],
            query_params=[param[PhoneFormatOrStr | None]("phoneFormat", phone_format)],
            decoder=async_json_decoder[list[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi]],
            error_mapper=secondary_contacts_get_cd9_bb980_error_mapper,
            request_options=request_options,
        )

    async def secondary_contacts_patch_29_cc2_e85(
        self,
        contact_id: str,
        id_template: str,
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
        business_address: (
            ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        home_address: (
            ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        custom_fields: dict[str, Any] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[
        ActWebApiModelsContactsContactActWebApiSecondaryContactsApi, SecondaryContactsPatch29Cc2E85ErrorBody
    ]:
        """Send a ``PATCH`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_template: The unique identifier (id) for a given secondary contact.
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
            url_template=self._server.default("/api/contacts/{contactId}/secondary-contacts/{id}"),
            path_params=[param[str]("contactId", contact_id), param[str]("id", id_template)],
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
                param[
                    (
                        ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
                        | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
                        | None
                    )
                ]("businessAddress", business_address),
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
                param[
                    (
                        ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
                        | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
                        | None
                    )
                ]("homeAddress", home_address),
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
                param[dict[str, Any] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi],
            error_mapper=secondary_contacts_patch29_cc2_e85_error_mapper,
            request_options=request_options,
        )

    async def secondary_contacts_post_c7_cbe102(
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
        business_address: (
            ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        home_address: (
            ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        custom_fields: dict[str, Any] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi, SecondaryContactsPostC7Cbe102ErrorBody]:
        """Send a ``POST`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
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
            url_template=self._server.default("/api/contacts/{contactId}/secondary-contacts"),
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
                param[
                    (
                        ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
                        | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
                        | None
                    )
                ]("businessAddress", business_address),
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
                param[
                    (
                        ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
                        | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
                        | None
                    )
                ]("homeAddress", home_address),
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
                param[dict[str, Any] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi],
            error_mapper=secondary_contacts_post_c7_cbe102_error_mapper,
            request_options=request_options,
        )

    async def secondary_contacts_put_promote_baf24408(
        self, contact_id: str, id_: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[Any, SecondaryContactsPutPromoteBaf24408ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_: The unique identifier (id) for a given secondary contact.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PUT",
            url_template=self._server.default("/api/contacts/{contactId}/secondary-contacts/{id}/promote"),
            path_params=[param[str]("contactId", contact_id), param[str]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            decoder=async_json_decoder[Any],
            error_mapper=secondary_contacts_put_promote_baf24408_error_mapper,
            request_options=request_options,
        )

    async def secondary_contacts_put_5975_aaf3(
        self,
        contact_id: str,
        id_template: str,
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
        business_address: (
            ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        home_address: (
            ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
            | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
            | None
        ) = None,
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
        custom_fields: dict[str, Any] | None = None,
        created: RFC3339DateTime | None = None,
        edited: RFC3339DateTime | None = None,
        edited_by: str | None = None,
        record_manager: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi, SecondaryContactsPut5975Aaf3ErrorBody]:
        """Send a ``PUT`` request.

        Args:
            contact_id: The unique identifier for the primary contact.
            id_template: The unique identifier (id) for a given secondary contact.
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
            url_template=self._server.default("/api/contacts/{contactId}/secondary-contacts/{id}"),
            path_params=[param[str]("contactId", contact_id), param[str]("id", id_template)],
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
                param[
                    (
                        ActWebApiModelsAddress1ActWebApiSecondaryContactsApi
                        | ActWebApiModelsAddress1ActWebApiSecondaryContactsApiDict
                        | None
                    )
                ]("businessAddress", business_address),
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
                param[
                    (
                        ActWebApiModelsAddress2ActWebApiSecondaryContactsApi
                        | ActWebApiModelsAddress2ActWebApiSecondaryContactsApiDict
                        | None
                    )
                ]("homeAddress", home_address),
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
                param[dict[str, Any] | None]("customFields", custom_fields),
                param[RFC3339DateTime | None]("created", created),
                param[RFC3339DateTime | None]("edited", edited),
                param[str | None]("editedBy", edited_by),
                param[str | None]("recordManager", record_manager),
            ),
            decoder=async_json_decoder[ActWebApiModelsContactsContactActWebApiSecondaryContactsApi],
            error_mapper=secondary_contacts_put5975_aaf3_error_mapper,
            request_options=request_options,
        )
