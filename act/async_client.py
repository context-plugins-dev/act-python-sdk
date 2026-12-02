from __future__ import annotations

from collections.abc import Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.activity_series import AsyncActivitySeries
from .apis.analytics import AsyncAnalytics
from .apis.calendar import AsyncCalendar
from .apis.companies import AsyncCompanies
from .apis.configurations import AsyncConfigurations
from .apis.contacts import AsyncContacts
from .apis.cors import AsyncCors
from .apis.custom_entities import AsyncCustomEntities
from .apis.database import AsyncDatabase
from .apis.document_types import AsyncDocumentTypes
from .apis.documents import AsyncDocuments
from .apis.geographics import AsyncGeographics
from .apis.groups import AsyncGroups
from .apis.history import AsyncHistory
from .apis.history_types import AsyncHistoryTypes
from .apis.import_api import AsyncImportApi
from .apis.marketing_automations import AsyncMarketingAutomations
from .apis.metadata_info import AsyncMetadataInfo
from .apis.notes import AsyncNotes
from .apis.opportunities import AsyncOpportunities
from .apis.preferences import AsyncPreferences
from .apis.products import AsyncProducts
from .apis.secondary_contacts import AsyncSecondaryContacts
from .apis.supplemental_files import AsyncSupplementalFiles
from .apis.sync_data import AsyncSyncData
from .apis.system import AsyncSystem
from .apis.task_types import AsyncTaskTypes
from .apis.tasks import AsyncTasks
from .apis.teams import AsyncTeams
from .apis.users import AsyncUsers
from .apis.webhooks_api import AsyncWebhooksApi
from .base_client import DEFAULT_TIMEOUT, BaseActClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    param,
)


class AsyncActClient(BaseActClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "ActClient/v1 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "v1"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )

    @cached_property
    def activity_series(self) -> AsyncActivitySeries:
        return AsyncActivitySeries(self._raw_client, self._server)

    @cached_property
    def analytics(self) -> AsyncAnalytics:
        return AsyncAnalytics(self._raw_client, self._server)

    @cached_property
    def cors(self) -> AsyncCors:
        return AsyncCors(self._raw_client, self._server)

    @cached_property
    def calendar(self) -> AsyncCalendar:
        return AsyncCalendar(self._raw_client, self._server)

    @cached_property
    def companies(self) -> AsyncCompanies:
        return AsyncCompanies(self._raw_client, self._server)

    @cached_property
    def configurations(self) -> AsyncConfigurations:
        return AsyncConfigurations(self._raw_client, self._server)

    @cached_property
    def contacts(self) -> AsyncContacts:
        return AsyncContacts(self._raw_client, self._server)

    @cached_property
    def custom_entities(self) -> AsyncCustomEntities:
        return AsyncCustomEntities(self._raw_client, self._server)

    @cached_property
    def database(self) -> AsyncDatabase:
        return AsyncDatabase(self._raw_client, self._server)

    @cached_property
    def document_types(self) -> AsyncDocumentTypes:
        return AsyncDocumentTypes(self._raw_client, self._server)

    @cached_property
    def documents(self) -> AsyncDocuments:
        return AsyncDocuments(self._raw_client, self._server)

    @cached_property
    def geographics(self) -> AsyncGeographics:
        return AsyncGeographics(self._raw_client, self._server)

    @cached_property
    def groups(self) -> AsyncGroups:
        return AsyncGroups(self._raw_client, self._server)

    @cached_property
    def history(self) -> AsyncHistory:
        return AsyncHistory(self._raw_client, self._server)

    @cached_property
    def history_types(self) -> AsyncHistoryTypes:
        return AsyncHistoryTypes(self._raw_client, self._server)

    @cached_property
    def import_api(self) -> AsyncImportApi:
        return AsyncImportApi(self._raw_client, self._server)

    @cached_property
    def marketing_automations(self) -> AsyncMarketingAutomations:
        return AsyncMarketingAutomations(self._raw_client, self._server)

    @cached_property
    def metadata_info(self) -> AsyncMetadataInfo:
        return AsyncMetadataInfo(self._raw_client, self._server)

    @cached_property
    def notes(self) -> AsyncNotes:
        return AsyncNotes(self._raw_client, self._server)

    @cached_property
    def opportunities(self) -> AsyncOpportunities:
        return AsyncOpportunities(self._raw_client, self._server)

    @cached_property
    def preferences(self) -> AsyncPreferences:
        return AsyncPreferences(self._raw_client, self._server)

    @cached_property
    def products(self) -> AsyncProducts:
        return AsyncProducts(self._raw_client, self._server)

    @cached_property
    def secondary_contacts(self) -> AsyncSecondaryContacts:
        return AsyncSecondaryContacts(self._raw_client, self._server)

    @cached_property
    def supplemental_files(self) -> AsyncSupplementalFiles:
        return AsyncSupplementalFiles(self._raw_client, self._server)

    @cached_property
    def sync_data(self) -> AsyncSyncData:
        return AsyncSyncData(self._raw_client, self._server)

    @cached_property
    def system(self) -> AsyncSystem:
        return AsyncSystem(self._raw_client, self._server)

    @cached_property
    def task_types(self) -> AsyncTaskTypes:
        return AsyncTaskTypes(self._raw_client, self._server)

    @cached_property
    def tasks(self) -> AsyncTasks:
        return AsyncTasks(self._raw_client, self._server)

    @cached_property
    def teams(self) -> AsyncTeams:
        return AsyncTeams(self._raw_client, self._server)

    @cached_property
    def users(self) -> AsyncUsers:
        return AsyncUsers(self._raw_client, self._server)

    @cached_property
    def webhooks_api(self) -> AsyncWebhooksApi:
        return AsyncWebhooksApi(self._raw_client, self._server)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncActClient
