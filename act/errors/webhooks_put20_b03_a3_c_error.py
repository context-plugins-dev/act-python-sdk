from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

WebhooksPut20B03A3CErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _WebhooksPut20B03A3CError:
    def map(self, status_code: int, content: bytes) -> WebhooksPut20B03A3CErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


webhooks_put20_b03_a3_c_error_mapper: Final[ErrorMapper[WebhooksPut20B03A3CErrorBody]] = _WebhooksPut20B03A3CError()
