from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

WebhooksContinue511537A0ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _WebhooksContinue511537A0Error:
    def map(self, status_code: int, content: bytes) -> WebhooksContinue511537A0ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


webhooks_continue511537_a0_error_mapper: Final[
    ErrorMapper[WebhooksContinue511537A0ErrorBody]
] = _WebhooksContinue511537A0Error()
