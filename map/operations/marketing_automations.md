<!-- Generated file — do not edit; regenerated with the SDK. -->

# MarketingAutomations — operations

Accessor: `client.marketing_automations` · Source: `act/apis/marketing_automations.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.marketing_automations.marketing_automations_get_campaign_results_2_dd93_c76

- **Route**: `GET /api/contacts/{id}/campaign-results`
- **Signature**: `def marketing_automations_get_campaign_results_2_dd93_c76(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `list[ActWebApiModelsMarketingAutomationCampaignResult]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsMarketingAutomationCampaignResult], MarketingAutomationsGetCampaignResults2Dd93C76ErrorBody]`
- **Error**: `MarketingAutomationsGetCampaignResults2Dd93C76ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMarketingAutomationCampaignResult` | `act/models/act_web_api_models_marketing_automation_campaign_result.py` |
| `MarketingAutomationsGetCampaignResults2Dd93C76ErrorBody` | `act/errors/marketing_automations_get_campaign_results2_dd93_c76_error.py` |

### client.marketing_automations.marketing_automations_get_campaign_29_de6_bdc

- **Route**: `GET /api/contacts/{id}/campaigns`
- **Signature**: `def marketing_automations_get_campaign_29_de6_bdc(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `list[ActWebApiModelsMarketingAutomationCampaign]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsMarketingAutomationCampaign], MarketingAutomationsGetCampaign29De6BdcErrorBody]`
- **Error**: `MarketingAutomationsGetCampaign29De6BdcErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMarketingAutomationCampaign` | `act/models/act_web_api_models_marketing_automation_campaign.py` |
| `MarketingAutomationsGetCampaign29De6BdcErrorBody` | `act/errors/marketing_automations_get_campaign29_de6_bdc_error.py` |

### client.marketing_automations.marketing_automations_post_email_60_dbc5_d7

- **Route**: `POST /api/MarketingAutomations`
- **Signature**: `def marketing_automations_post_email_60_dbc5_d7(email_id: str, campaign_id: str, campaign_name: str, *, id_: str | None = None, contacts: list[str] | None = None, receiver_email: str | None = None, sender_email: str | None = None, send_date: RFC3339DateTime | None = None, subject: str | None = None, url: str | None = None, jump_url: str | None = None, clicks: bool | None = None, click_date: RFC3339DateTime | None = None, opens: bool | None = None, open_date: RFC3339DateTime | None = None, bounced: bool | None = None, unsubscribed: bool | None = None, complained: bool | None = None, is_private: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `email_id`, `campaign_id`, `campaign_name`
- **Params**: `email_id` — form field `emailId` · `campaign_id` — form field `campaignId` · `campaign_name` — form field `campaignName` · `id_` — form field `id` · `contacts` — form field · `receiver_email` — form field `receiverEmail` · `sender_email` — form field `senderEmail` · `send_date` — form field `sendDate` · `subject` — form field · `url` — form field · `jump_url` — form field `jumpUrl` · `clicks` — form field · `click_date` — form field `clickDate` · `opens` — form field · `open_date` — form field `openDate` · `bounced` — form field · `unsubscribed` — form field · `complained` — form field · `is_private` — form field `isPrivate`
- **Returns (parsed)**: `ActWebApiModelsMarketingAutomationMarketingAutomationEmail`
- **Returns (raw)**: `ApiResult[ActWebApiModelsMarketingAutomationMarketingAutomationEmail, MarketingAutomationsPostEmail60Dbc5D7ErrorBody]`
- **Error**: `MarketingAutomationsPostEmail60Dbc5D7ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsMarketingAutomationMarketingAutomationEmail` | `act/models/act_web_api_models_marketing_automation_marketing_automation_email.py` |
| `MarketingAutomationsPostEmail60Dbc5D7ErrorBody` | `act/errors/marketing_automations_post_email60_dbc5_d7_error.py` |

