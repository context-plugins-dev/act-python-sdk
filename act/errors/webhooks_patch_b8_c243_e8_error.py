from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

WebhooksPatchB8C243E8ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _WebhooksPatchB8C243E8Error:
    def map(self, status_code: int, content: bytes) -> WebhooksPatchB8C243E8ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


webhooks_patch_b8_c243_e8_error_mapper: Final[
    ErrorMapper[WebhooksPatchB8C243E8ErrorBody]
] = _WebhooksPatchB8C243E8Error()
