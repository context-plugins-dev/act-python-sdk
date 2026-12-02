from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

WebhooksGet3F017Bc6ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _WebhooksGet3F017Bc6Error:
    def map(self, status_code: int, content: bytes) -> WebhooksGet3F017Bc6ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


webhooks_get3_f017_bc6_error_mapper: Final[ErrorMapper[WebhooksGet3F017Bc6ErrorBody]] = _WebhooksGet3F017Bc6Error()
