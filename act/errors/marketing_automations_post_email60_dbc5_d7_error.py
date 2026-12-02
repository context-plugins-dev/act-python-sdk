from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MarketingAutomationsPostEmail60Dbc5D7ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MarketingAutomationsPostEmail60Dbc5D7Error:
    def map(self, status_code: int, content: bytes) -> MarketingAutomationsPostEmail60Dbc5D7ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


marketing_automations_post_email60_dbc5_d7_error_mapper: Final[
    ErrorMapper[MarketingAutomationsPostEmail60Dbc5D7ErrorBody]
] = _MarketingAutomationsPostEmail60Dbc5D7Error()
