from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

WebhooksSuspendA12B132DErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _WebhooksSuspendA12B132DError:
    def map(self, status_code: int, content: bytes) -> WebhooksSuspendA12B132DErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


webhooks_suspend_a12_b132_d_error_mapper: Final[
    ErrorMapper[WebhooksSuspendA12B132DErrorBody]
] = _WebhooksSuspendA12B132DError()
