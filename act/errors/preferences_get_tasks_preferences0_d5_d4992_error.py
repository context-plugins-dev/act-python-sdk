from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

PreferencesGetTasksPreferences0D5D4992ErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _PreferencesGetTasksPreferences0D5D4992Error:
    def map(self, status_code: int, content: bytes) -> PreferencesGetTasksPreferences0D5D4992ErrorBody:
        match status_code:
            case 401 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


preferences_get_tasks_preferences0_d5_d4992_error_mapper: Final[
    ErrorMapper[PreferencesGetTasksPreferences0D5D4992ErrorBody]
] = _PreferencesGetTasksPreferences0D5D4992Error()
