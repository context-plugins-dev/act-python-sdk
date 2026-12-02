from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

WebhooksGet8857Fc56ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _WebhooksGet8857Fc56Error:
    def map(self, status_code: int, content: bytes) -> WebhooksGet8857Fc56ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


webhooks_get8857_fc56_error_mapper: Final[ErrorMapper[WebhooksGet8857Fc56ErrorBody]] = _WebhooksGet8857Fc56Error()
