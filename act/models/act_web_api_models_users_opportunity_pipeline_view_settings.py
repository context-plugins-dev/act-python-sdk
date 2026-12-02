from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .act_web_api_models_users_currency_settings import (
    ActWebApiModelsUsersCurrencySettings,
    ActWebApiModelsUsersCurrencySettingsDict,
)


class ActWebApiModelsUsersOpportunityPipelineViewSettings(SdkBaseModel):
    user_id: Optional[str] = Field(default=UNSET, alias="userId")
    fiscal_year_start_month: Optional[int] = Field(default=UNSET, alias="fiscalYearStartMonth")
    currency_settings: Optional[ActWebApiModelsUsersCurrencySettings] = Field(default=UNSET, alias="currencySettings")
    filter_preferences: Optional[str] = Field(default=UNSET, alias="filterPreferences")


class ActWebApiModelsUsersOpportunityPipelineViewSettingsDict(TypedDict):
    user_id: NotRequired[str]
    fiscal_year_start_month: NotRequired[int]
    currency_settings: NotRequired[ActWebApiModelsUsersCurrencySettingsDict]
    filter_preferences: NotRequired[str]
