from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PreferencesPutTasksPreferences33Bb4F54ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PreferencesPutTasksPreferences33Bb4F54Error:
    def map(self, status_code: int, content: bytes) -> PreferencesPutTasksPreferences33Bb4F54ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


preferences_put_tasks_preferences33_bb4_f54_error_mapper: Final[
    ErrorMapper[PreferencesPutTasksPreferences33Bb4F54ErrorBody]
] = _PreferencesPutTasksPreferences33Bb4F54Error()
