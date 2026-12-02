from __future__ import annotations

from collections.abc import Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.activity_series import ActivitySeries
from .apis.analytics import Analytics
from .apis.calendar import Calendar
from .apis.companies import Companies
from .apis.configurations import Configurations
from .apis.contacts import Contacts
from .apis.cors import Cors
from .apis.custom_entities import CustomEntities
from .apis.database import Database
from .apis.document_types import DocumentTypes
from .apis.documents import Documents
from .apis.geographics import Geographics
from .apis.groups import Groups
from .apis.history import History
from .apis.history_types import HistoryTypes
from .apis.import_api import ImportApi
from .apis.marketing_automations import MarketingAutomations
from .apis.metadata_info import MetadataInfo
from .apis.notes import Notes
from .apis.opportunities import Opportunities
from .apis.preferences import Preferences
from .apis.products import Products
from .apis.secondary_contacts import SecondaryContacts
from .apis.supplemental_files import SupplementalFiles
from .apis.sync_data import SyncData
from .apis.system import System
from .apis.task_types import TaskTypes
from .apis.tasks import Tasks
from .apis.teams import Teams
from .apis.users import Users
from .apis.webhooks_api import WebhooksApi
from .base_client import DEFAULT_TIMEOUT, BaseActClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    param,
)


class ActClient(BaseActClient[RawClient]):
    def __init__(
        self,
        *,
        base_url: str | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
    ) -> None:
        super().__init__(
            base_url=base_url, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
    def activity_series(self) -> ActivitySeries:
        return ActivitySeries(self._raw_client, self._server)

    @cached_property
    def analytics(self) -> Analytics:
        return Analytics(self._raw_client, self._server)

    @cached_property
    def cors(self) -> Cors:
        return Cors(self._raw_client, self._server)

    @cached_property
    def calendar(self) -> Calendar:
        return Calendar(self._raw_client, self._server)

    @cached_property
    def companies(self) -> Companies:
        return Companies(self._raw_client, self._server)

    @cached_property
    def configurations(self) -> Configurations:
        return Configurations(self._raw_client, self._server)

    @cached_property
    def contacts(self) -> Contacts:
        return Contacts(self._raw_client, self._server)

    @cached_property
    def custom_entities(self) -> CustomEntities:
        return CustomEntities(self._raw_client, self._server)

    @cached_property
    def database(self) -> Database:
        return Database(self._raw_client, self._server)

    @cached_property
    def document_types(self) -> DocumentTypes:
        return DocumentTypes(self._raw_client, self._server)

    @cached_property
    def documents(self) -> Documents:
        return Documents(self._raw_client, self._server)

    @cached_property
    def geographics(self) -> Geographics:
        return Geographics(self._raw_client, self._server)

    @cached_property
    def groups(self) -> Groups:
        return Groups(self._raw_client, self._server)

    @cached_property
    def history(self) -> History:
        return History(self._raw_client, self._server)

    @cached_property
    def history_types(self) -> HistoryTypes:
        return HistoryTypes(self._raw_client, self._server)

    @cached_property
    def import_api(self) -> ImportApi:
        return ImportApi(self._raw_client, self._server)

    @cached_property
    def marketing_automations(self) -> MarketingAutomations:
        return MarketingAutomations(self._raw_client, self._server)

    @cached_property
    def metadata_info(self) -> MetadataInfo:
        return MetadataInfo(self._raw_client, self._server)

    @cached_property
    def notes(self) -> Notes:
        return Notes(self._raw_client, self._server)

    @cached_property
    def opportunities(self) -> Opportunities:
        return Opportunities(self._raw_client, self._server)

    @cached_property
    def preferences(self) -> Preferences:
        return Preferences(self._raw_client, self._server)

    @cached_property
    def products(self) -> Products:
        return Products(self._raw_client, self._server)

    @cached_property
    def secondary_contacts(self) -> SecondaryContacts:
        return SecondaryContacts(self._raw_client, self._server)

    @cached_property
    def supplemental_files(self) -> SupplementalFiles:
        return SupplementalFiles(self._raw_client, self._server)

    @cached_property
    def sync_data(self) -> SyncData:
        return SyncData(self._raw_client, self._server)

    @cached_property
    def system(self) -> System:
        return System(self._raw_client, self._server)

    @cached_property
    def task_types(self) -> TaskTypes:
        return TaskTypes(self._raw_client, self._server)

    @cached_property
    def tasks(self) -> Tasks:
        return Tasks(self._raw_client, self._server)

    @cached_property
    def teams(self) -> Teams:
        return Teams(self._raw_client, self._server)

    @cached_property
    def users(self) -> Users:
        return Users(self._raw_client, self._server)

    @cached_property
    def webhooks_api(self) -> WebhooksApi:
        return WebhooksApi(self._raw_client, self._server)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = ActClient
