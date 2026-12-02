from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError

AnalyticsGetKpiData4Dfff7FbErrorBody: TypeAlias = RawError


@dataclass(frozen=True, slots=True)
class _AnalyticsGetKpiData4Dfff7FbError:
    def map(self, status_code: int, content: bytes) -> AnalyticsGetKpiData4Dfff7FbErrorBody:
        match status_code:
            case 400 | 401 | 404 | 500:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


analytics_get_kpi_data4_dfff7_fb_error_mapper: Final[
    ErrorMapper[AnalyticsGetKpiData4Dfff7FbErrorBody]
] = _AnalyticsGetKpiData4Dfff7FbError()
