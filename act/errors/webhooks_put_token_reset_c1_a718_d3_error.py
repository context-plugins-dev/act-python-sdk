from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

WebhooksPutTokenResetC1A718D3ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _WebhooksPutTokenResetC1A718D3Error:
    def map(self, status_code: int, content: bytes) -> WebhooksPutTokenResetC1A718D3ErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


webhooks_put_token_reset_c1_a718_d3_error_mapper: Final[
    ErrorMapper[WebhooksPutTokenResetC1A718D3ErrorBody]
] = _WebhooksPutTokenResetC1A718D3Error()
