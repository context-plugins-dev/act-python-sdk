from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

ContactsPutHotLeadSubscription2249F5F4ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _ContactsPutHotLeadSubscription2249F5F4Error:
    def map(self, status_code: int, content: bytes) -> ContactsPutHotLeadSubscription2249F5F4ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


contacts_put_hot_lead_subscription2249_f5_f4_error_mapper: Final[
    ErrorMapper[ContactsPutHotLeadSubscription2249F5F4ErrorBody]
] = _ContactsPutHotLeadSubscription2249F5F4Error()
