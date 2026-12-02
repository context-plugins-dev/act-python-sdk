from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

MarketingAutomationsGetCampaign29De6BdcErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _MarketingAutomationsGetCampaign29De6BdcError:
    def map(self, status_code: int, content: bytes) -> MarketingAutomationsGetCampaign29De6BdcErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


marketing_automations_get_campaign29_de6_bdc_error_mapper: Final[
    ErrorMapper[MarketingAutomationsGetCampaign29De6BdcErrorBody]
] = _MarketingAutomationsGetCampaign29De6BdcError()
