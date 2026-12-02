from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

WebhooksPostEe3Ccfa8ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _WebhooksPostEe3Ccfa8Error:
    def map(self, status_code: int, content: bytes) -> WebhooksPostEe3Ccfa8ErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


webhooks_post_ee3_ccfa8_error_mapper: Final[ErrorMapper[WebhooksPostEe3Ccfa8ErrorBody]] = _WebhooksPostEe3Ccfa8Error()
