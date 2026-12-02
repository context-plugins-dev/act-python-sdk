from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

WebhooksDelete649F8293ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _WebhooksDelete649F8293Error:
    def map(self, status_code: int, content: bytes) -> WebhooksDelete649F8293ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


webhooks_delete649_f8293_error_mapper: Final[
    ErrorMapper[WebhooksDelete649F8293ErrorBody]
] = _WebhooksDelete649F8293Error()
