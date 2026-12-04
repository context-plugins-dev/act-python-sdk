<!-- Generated file — do not edit; regenerated with the SDK. -->

# Opportunities — operations

Accessor: `client.opportunities` · Source: `act/apis/opportunities.py` · 45 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded, and an operation with no table mentions nothing but builtins and those.

### client.opportunities.opportunities_delete_associated_opportunities_from_company_041429_a2

- **Route**: `DELETE /api/companies/{companyId}/associated-opportunities`
- **Signature**: `def opportunities_delete_associated_opportunities_from_company_041429_a2(company_id: str, *, opportunities: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`
- **Params**: `company_id` — path `companyId` · `opportunities` — form field
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OpportunitiesDeleteAssociatedOpportunitiesFromCompany041429A2ErrorBody]`
- **Error**: `OpportunitiesDeleteAssociatedOpportunitiesFromCompany041429A2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `OpportunitiesDeleteAssociatedOpportunitiesFromCompany041429A2ErrorBody` | `act/errors/opportunities_delete_associated_opportunities_from_company041429_a2_error.py` |

### client.opportunities.opportunities_delete_associated_opportunities_from_company_dbeae28_f

- **Route**: `DELETE /api/companies/{companyId}/associated-opportunities/{opportunityId}`
- **Signature**: `def opportunities_delete_associated_opportunities_from_company_dbeae28_f(company_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`, `opportunity_id`
- **Params**: `company_id` — path `companyId` · `opportunity_id` — path `opportunityId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OpportunitiesDeleteAssociatedOpportunitiesFromCompanyDbeae28FErrorBody]`
- **Error**: `OpportunitiesDeleteAssociatedOpportunitiesFromCompanyDbeae28FErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `OpportunitiesDeleteAssociatedOpportunitiesFromCompanyDbeae28FErrorBody` | `act/errors/opportunities_delete_associated_opportunities_from_company_dbeae28_f_error.py` |

### client.opportunities.opportunities_delete_associated_opportunities_from_contact_5_c2_f219_c

- **Route**: `DELETE /api/contacts/{contactId}/associated-opportunities/{opportunityId}`
- **Signature**: `def opportunities_delete_associated_opportunities_from_contact_5_c2_f219_c(contact_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`, `opportunity_id`
- **Params**: `contact_id` — path `contactId` · `opportunity_id` — path `opportunityId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OpportunitiesDeleteAssociatedOpportunitiesFromContact5C2F219CErrorBody]`
- **Error**: `OpportunitiesDeleteAssociatedOpportunitiesFromContact5C2F219CErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `OpportunitiesDeleteAssociatedOpportunitiesFromContact5C2F219CErrorBody` | `act/errors/opportunities_delete_associated_opportunities_from_contact5_c2_f219_c_error.py` |

### client.opportunities.opportunities_delete_associated_opportunities_from_contact_73_bca205

- **Route**: `DELETE /api/contacts/{contactId}/associated-opportunities`
- **Signature**: `def opportunities_delete_associated_opportunities_from_contact_73_bca205(contact_id: str, *, opportunities: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `opportunities` — form field
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OpportunitiesDeleteAssociatedOpportunitiesFromContact73Bca205ErrorBody]`
- **Error**: `OpportunitiesDeleteAssociatedOpportunitiesFromContact73Bca205ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `OpportunitiesDeleteAssociatedOpportunitiesFromContact73Bca205ErrorBody` | `act/errors/opportunities_delete_associated_opportunities_from_contact73_bca205_error.py` |

### client.opportunities.opportunities_delete_associated_opportunities_from_group_83_f48409

- **Route**: `DELETE /api/groups/{groupId}/associated-opportunities`
- **Signature**: `def opportunities_delete_associated_opportunities_from_group_83_f48409(group_id: str, *, opportunities: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupId` · `opportunities` — form field
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi], OpportunitiesDeleteAssociatedOpportunitiesFromGroup83F48409ErrorBody]`
- **Error**: `OpportunitiesDeleteAssociatedOpportunitiesFromGroup83F48409ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesDeleteAssociatedOpportunitiesFromGroup83F48409ErrorBody` | `act/errors/opportunities_delete_associated_opportunities_from_group83_f48409_error.py` |

### client.opportunities.opportunities_delete_associated_opportunities_from_group_fdc315_ea

- **Route**: `DELETE /api/groups/{groupId}/associated-opportunities/{opportunityId}`
- **Signature**: `def opportunities_delete_associated_opportunities_from_group_fdc315_ea(group_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`, `opportunity_id`
- **Params**: `group_id` — path `groupId` · `opportunity_id` — path `opportunityId`
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi], OpportunitiesDeleteAssociatedOpportunitiesFromGroupFdc315EaErrorBody]`
- **Error**: `OpportunitiesDeleteAssociatedOpportunitiesFromGroupFdc315EaErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesDeleteAssociatedOpportunitiesFromGroupFdc315EaErrorBody` | `act/errors/opportunities_delete_associated_opportunities_from_group_fdc315_ea_error.py` |

### client.opportunities.opportunities_delete_opportunity_process_97684_f2_c

- **Route**: `DELETE /api/opportunities/processes/{processId}`
- **Signature**: `def opportunities_delete_opportunity_process_97684_f2_c(process_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `process_id`
- **Params**: `process_id` — path `processId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OpportunitiesDeleteOpportunityProcess97684F2CErrorBody]`
- **Error**: `OpportunitiesDeleteOpportunityProcess97684F2CErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `OpportunitiesDeleteOpportunityProcess97684F2CErrorBody` | `act/errors/opportunities_delete_opportunity_process97684_f2_c_error.py` |

### client.opportunities.opportunities_delete_opportunity_product_82_b0765_d

- **Route**: `DELETE /api/opportunities/{opportunityId}/products/{productId}`
- **Signature**: `def opportunities_delete_opportunity_product_82_b0765_d(opportunity_id: str, product_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`, `product_id`
- **Params**: `opportunity_id` — path `opportunityId` · `product_id` — path `productId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OpportunitiesDeleteOpportunityProduct82B0765DErrorBody]`
- **Error**: `OpportunitiesDeleteOpportunityProduct82B0765DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `OpportunitiesDeleteOpportunityProduct82B0765DErrorBody` | `act/errors/opportunities_delete_opportunity_product82_b0765_d_error.py` |

### client.opportunities.opportunities_delete_opportunity_stage_fbc359_ae

- **Route**: `DELETE /api/opportunities/stages/{stageId}`
- **Signature**: `def opportunities_delete_opportunity_stage_fbc359_ae(stage_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `stage_id`
- **Params**: `stage_id` — path `stageId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OpportunitiesDeleteOpportunityStageFbc359AeErrorBody]`
- **Error**: `OpportunitiesDeleteOpportunityStageFbc359AeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `OpportunitiesDeleteOpportunityStageFbc359AeErrorBody` | `act/errors/opportunities_delete_opportunity_stage_fbc359_ae_error.py` |

### client.opportunities.opportunities_delete_opportunity_c205_c3_a0

- **Route**: `DELETE /api/opportunities/{opportunityId}`
- **Signature**: `def opportunities_delete_opportunity_c205_c3_a0(opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], OpportunitiesDeleteOpportunityC205C3A0ErrorBody]`
- **Error**: `OpportunitiesDeleteOpportunityC205C3A0ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `OpportunitiesDeleteOpportunityC205C3A0ErrorBody` | `act/errors/opportunities_delete_opportunity_c205_c3_a0_error.py` |

### client.opportunities.opportunities_get_associated_opportunities_from_company_d898_e4_cf

- **Route**: `GET /api/companies/{companyId}/associated-opportunities`
- **Signature**: `def opportunities_get_associated_opportunities_from_company_d898_e4_cf(company_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`
- **Params**: `company_id` — path `companyId`
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi], OpportunitiesGetAssociatedOpportunitiesFromCompanyD898E4CfErrorBody]`
- **Error**: `OpportunitiesGetAssociatedOpportunitiesFromCompanyD898E4CfErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesGetAssociatedOpportunitiesFromCompanyD898E4CfErrorBody` | `act/errors/opportunities_get_associated_opportunities_from_company_d898_e4_cf_error.py` |

### client.opportunities.opportunities_get_associated_opportunities_from_contact_dfc33_eae

- **Route**: `GET /api/contacts/{contactId}/associated-opportunities`
- **Signature**: `def opportunities_get_associated_opportunities_from_contact_dfc33_eae(contact_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId`
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi], OpportunitiesGetAssociatedOpportunitiesFromContactDfc33EaeErrorBody]`
- **Error**: `OpportunitiesGetAssociatedOpportunitiesFromContactDfc33EaeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesGetAssociatedOpportunitiesFromContactDfc33EaeErrorBody` | `act/errors/opportunities_get_associated_opportunities_from_contact_dfc33_eae_error.py` |

### client.opportunities.opportunities_get_associated_opportunities_from_custom_entity_caf7_b8_d5

- **Route**: `GET /api/{entityName}/{id}/associated-opportunities`
- **Signature**: `def opportunities_get_associated_opportunities_from_custom_entity_caf7_b8_d5(entity_name: str, id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `entity_name`, `id_`
- **Params**: `entity_name` — path `entityName` · `id_` — path `id`
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi], OpportunitiesGetAssociatedOpportunitiesFromCustomEntityCaf7B8D5ErrorBody]`
- **Error**: `OpportunitiesGetAssociatedOpportunitiesFromCustomEntityCaf7B8D5ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesGetAssociatedOpportunitiesFromCustomEntityCaf7B8D5ErrorBody` | `act/errors/opportunities_get_associated_opportunities_from_custom_entity_caf7_b8_d5_error.py` |

### client.opportunities.opportunities_get_associated_opportunities_from_group_fdd26_ab8

- **Route**: `GET /api/groups/{groupId}/associated-opportunities`
- **Signature**: `def opportunities_get_associated_opportunities_from_group_fdd26_ab8(group_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupId`
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi], OpportunitiesGetAssociatedOpportunitiesFromGroupFdd26Ab8ErrorBody]`
- **Error**: `OpportunitiesGetAssociatedOpportunitiesFromGroupFdd26Ab8ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesGetAssociatedOpportunitiesFromGroupFdd26Ab8ErrorBody` | `act/errors/opportunities_get_associated_opportunities_from_group_fdd26_ab8_error.py` |

### client.opportunities.opportunities_get_lookup_bee648_b9

- **Route**: `GET /api/opportunities/lookup`
- **Signature**: `def opportunities_get_lookup_bee648_b9(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], RawError]`
- **Error**: `RawError` — **Case B**

### client.opportunities.opportunities_get_opportunities_dc941_a41

- **Route**: `GET /api/opportunities`
- **Signature**: `def opportunities_get_opportunities_dc941_a41(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi], OpportunitiesGetOpportunitiesDc941A41ErrorBody]`
- **Error**: `OpportunitiesGetOpportunitiesDc941A41ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesGetOpportunitiesDc941A41ErrorBody` | `act/errors/opportunities_get_opportunities_dc941_a41_error.py` |

### client.opportunities.opportunities_get_opportunity_access_level_8_d67555_d

- **Route**: `GET /api/opportunities/{opportunityId}/access`
- **Signature**: `def opportunities_get_opportunity_access_level_8_d67555_d(opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId`
- **Returns (parsed)**: `ActWebApiModelsContactsAccessLevel`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsAccessLevel, OpportunitiesGetOpportunityAccessLevel8D67555DErrorBody]`
- **Error**: `OpportunitiesGetOpportunityAccessLevel8D67555DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsContactsAccessLevel` | `act/models/act_web_api_models_contacts_access_level.py` |
| `OpportunitiesGetOpportunityAccessLevel8D67555DErrorBody` | `act/errors/opportunities_get_opportunity_access_level8_d67555_d_error.py` |

### client.opportunities.opportunities_get_opportunity_list_cda0_cd53

- **Route**: `GET /api/opportunity-lists`
- **Signature**: `def opportunities_get_opportunity_list_cda0_cd53(ids: list[str], *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `ids`
- **Params**: `ids` — query
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi], OpportunitiesGetOpportunityListCda0Cd53ErrorBody]`
- **Error**: `OpportunitiesGetOpportunityListCda0Cd53ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesGetOpportunityListCda0Cd53ErrorBody` | `act/errors/opportunities_get_opportunity_list_cda0_cd53_error.py` |

### client.opportunities.opportunities_get_opportunity_process_d2_caf9_ee

- **Route**: `GET /api/opportunities/processes/{processId}`
- **Signature**: `def opportunities_get_opportunity_process_d2_caf9_ee(process_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `process_id`
- **Params**: `process_id` — path `processId`
- **Returns (parsed)**: `ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi, OpportunitiesGetOpportunityProcessD2Caf9EeErrorBody]`
- **Error**: `OpportunitiesGetOpportunityProcessD2Caf9EeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_process_act_web_api_opportunities_api.py` |
| `OpportunitiesGetOpportunityProcessD2Caf9EeErrorBody` | `act/errors/opportunities_get_opportunity_process_d2_caf9_ee_error.py` |

### client.opportunities.opportunities_get_opportunity_processes_5865_e751

- **Route**: `GET /api/opportunities/processes`
- **Signature**: `def opportunities_get_opportunity_processes_5865_e751(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi], OpportunitiesGetOpportunityProcesses5865E751ErrorBody]`
- **Error**: `OpportunitiesGetOpportunityProcesses5865E751ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_process_act_web_api_opportunities_api.py` |
| `OpportunitiesGetOpportunityProcesses5865E751ErrorBody` | `act/errors/opportunities_get_opportunity_processes5865_e751_error.py` |

### client.opportunities.opportunities_get_opportunity_product_b07_eb976

- **Route**: `GET /api/opportunities/{opportunityId}/products/{productId}`
- **Signature**: `def opportunities_get_opportunity_product_b07_eb976(opportunity_id: str, product_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`, `product_id`
- **Params**: `opportunity_id` — path `opportunityId` · `product_id` — path `productId`
- **Returns (parsed)**: `ActWebApiModelsOpportunitiesOpportunityProduct`
- **Returns (raw)**: `ApiResult[ActWebApiModelsOpportunitiesOpportunityProduct, OpportunitiesGetOpportunityProductB07Eb976ErrorBody]`
- **Error**: `OpportunitiesGetOpportunityProductB07Eb976ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityProduct` | `act/models/act_web_api_models_opportunities_opportunity_product.py` |
| `OpportunitiesGetOpportunityProductB07Eb976ErrorBody` | `act/errors/opportunities_get_opportunity_product_b07_eb976_error.py` |

### client.opportunities.opportunities_get_opportunity_products_8_e133_cee

- **Route**: `GET /api/opportunities/{opportunityId}/products`
- **Signature**: `def opportunities_get_opportunity_products_8_e133_cee(opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId`
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesOpportunityProduct]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesOpportunityProduct], OpportunitiesGetOpportunityProducts8E133CeeErrorBody]`
- **Error**: `OpportunitiesGetOpportunityProducts8E133CeeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityProduct` | `act/models/act_web_api_models_opportunities_opportunity_product.py` |
| `OpportunitiesGetOpportunityProducts8E133CeeErrorBody` | `act/errors/opportunities_get_opportunity_products8_e133_cee_error.py` |

### client.opportunities.opportunities_get_opportunity_stage_acc53_b3_a

- **Route**: `GET /api/opportunities/stages/{stageId}`
- **Signature**: `def opportunities_get_opportunity_stage_acc53_b3_a(stage_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `stage_id`
- **Params**: `stage_id` — path `stageId`
- **Returns (parsed)**: `ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi, OpportunitiesGetOpportunityStageAcc53B3AErrorBody]`
- **Error**: `OpportunitiesGetOpportunityStageAcc53B3AErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_stage_act_web_api_opportunities_api.py` |
| `OpportunitiesGetOpportunityStageAcc53B3AErrorBody` | `act/errors/opportunities_get_opportunity_stage_acc53_b3_a_error.py` |

### client.opportunities.opportunities_get_opportunity_stages_by_process_b86_a73_fe

- **Route**: `GET /api/opportunities/processes/{processId}/stages`
- **Signature**: `def opportunities_get_opportunity_stages_by_process_b86_a73_fe(process_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `process_id`
- **Params**: `process_id` — path `processId`
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi], OpportunitiesGetOpportunityStagesByProcessB86A73FeErrorBody]`
- **Error**: `OpportunitiesGetOpportunityStagesByProcessB86A73FeErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_stage_act_web_api_opportunities_api.py` |
| `OpportunitiesGetOpportunityStagesByProcessB86A73FeErrorBody` | `act/errors/opportunities_get_opportunity_stages_by_process_b86_a73_fe_error.py` |

### client.opportunities.opportunities_get_opportunity_stages_6_d9_c2133

- **Route**: `GET /api/opportunities/stages`
- **Signature**: `def opportunities_get_opportunity_stages_6_d9_c2133(*, request_options: RequestOptionsOrDict | None = None)`
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi], OpportunitiesGetOpportunityStages6D9C2133ErrorBody]`
- **Error**: `OpportunitiesGetOpportunityStages6D9C2133ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_stage_act_web_api_opportunities_api.py` |
| `OpportunitiesGetOpportunityStages6D9C2133ErrorBody` | `act/errors/opportunities_get_opportunity_stages6_d9_c2133_error.py` |

### client.opportunities.opportunities_get_opportunity_e0756909

- **Route**: `GET /api/opportunities/{opportunityId}`
- **Signature**: `def opportunities_get_opportunity_e0756909(opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId`
- **Returns (parsed)**: `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi, OpportunitiesGetOpportunityE0756909ErrorBody]`
- **Error**: `OpportunitiesGetOpportunityE0756909ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesGetOpportunityE0756909ErrorBody` | `act/errors/opportunities_get_opportunity_e0756909_error.py` |

### client.opportunities.opportunities_patch_opportunity_process_06_a5_ec19

- **Route**: `PATCH /api/opportunities/processes/{processId}`
- **Signature**: `def opportunities_patch_opportunity_process_06_a5_ec19(process_id: str, *, id_: str | None = None, name: str | None = None, description: str | None = None, status: StatusActWebApiGroupsApiOrStr | None = None, stages_count: int | None = None, stages: list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi | ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `process_id`
- **Params**: `process_id` — path `processId` · `id_` — form field `id` · `name` — form field · `description` — form field · `status` — form field · `stages_count` — form field `stagesCount` · `stages` — form field
- **Returns (parsed)**: `ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi, OpportunitiesPatchOpportunityProcess06A5Ec19ErrorBody]`
- **Error**: `OpportunitiesPatchOpportunityProcess06A5Ec19ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `StatusActWebApiGroupsApiOrStr` | `act/models/enums/status_act_web_api_groups_api.py` |
| `ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_stage_act_web_api_opportunities_api.py` |
| `ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict` | `act/models/act_web_api_models_opportunities_stage_act_web_api_opportunities_api.py` |
| `ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_process_act_web_api_opportunities_api.py` |
| `OpportunitiesPatchOpportunityProcess06A5Ec19ErrorBody` | `act/errors/opportunities_patch_opportunity_process06_a5_ec19_error.py` |

### client.opportunities.opportunities_patch_opportunity_product_647_e55_bb

- **Route**: `PATCH /api/opportunities/{opportunityId}/products/{productId}`
- **Signature**: `def opportunities_patch_opportunity_product_647_e55_bb(opportunity_id_template: str, product_id_template: str, *, id_: str | None = None, name: str | None = None, cost: float | None = None, create_date: RFC3339DateTime | None = None, discount: float | None = None, discount_price: float | None = None, edit_date: RFC3339DateTime | None = None, item_number: str | None = None, opportunity_id: str | None = None, price: float | None = None, product_id: str | None = None, quantity: float | None = None, type_: str | None = None, total: float | None = None, is_quickbooks_product: bool | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id_template`, `product_id_template`
- **Params**: `opportunity_id_template` — path `opportunityId` · `product_id_template` — path `productId` · `id_` — form field `id` · `name` — form field · `cost` — form field · `create_date` — form field `createDate` · `discount` — form field · `discount_price` — form field `discountPrice` · `edit_date` — form field `editDate` · `item_number` — form field `itemNumber` · `opportunity_id` — form field `opportunityID` · `price` — form field · `product_id` — form field `productID` · `quantity` — form field · `type_` — form field `type` · `total` — form field · `is_quickbooks_product` — form field `isQuickbooksProduct` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsOpportunitiesOpportunityProduct`
- **Returns (raw)**: `ApiResult[ActWebApiModelsOpportunitiesOpportunityProduct, OpportunitiesPatchOpportunityProduct647E55BbErrorBody]`
- **Error**: `OpportunitiesPatchOpportunityProduct647E55BbErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityProduct` | `act/models/act_web_api_models_opportunities_opportunity_product.py` |
| `OpportunitiesPatchOpportunityProduct647E55BbErrorBody` | `act/errors/opportunities_patch_opportunity_product647_e55_bb_error.py` |

### client.opportunities.opportunities_patch_opportunity_stage_33_fd1_f55

- **Route**: `PATCH /api/opportunities/stages/{stageId}`
- **Signature**: `def opportunities_patch_opportunity_stage_33_fd1_f55(stage_id: str, *, id_: str | None = None, name: str | None = None, description: str | None = None, probability: int | None = None, number: int | None = None, process: ActWebApiModelsOpportunitiesProcessVariantAziqqt | ActWebApiModelsOpportunitiesProcessVariantAziqqtDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `stage_id`
- **Params**: `stage_id` — path `stageId` · `id_` — form field `id` · `name` — form field · `description` — form field · `probability` — form field · `number` — form field · `process` — form field
- **Returns (parsed)**: `ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi, OpportunitiesPatchOpportunityStage33Fd1F55ErrorBody]`
- **Error**: `OpportunitiesPatchOpportunityStage33Fd1F55ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesProcessVariantAziqqt` | `act/models/act_web_api_models_opportunities_process_variant_aziqqt.py` |
| `ActWebApiModelsOpportunitiesProcessVariantAziqqtDict` | `act/models/act_web_api_models_opportunities_process_variant_aziqqt.py` |
| `ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_stage_act_web_api_opportunities_api.py` |
| `OpportunitiesPatchOpportunityStage33Fd1F55ErrorBody` | `act/errors/opportunities_patch_opportunity_stage33_fd1_f55_error.py` |

### client.opportunities.opportunities_patch_opportunity_254_e3997

- **Route**: `PATCH /api/opportunities/{opportunityId}`
- **Signature**: `def opportunities_patch_opportunity_254_e3997(opportunity_id: str, *, id_: str | None = None, name: str | None = None, actual_close_date: RFC3339DateTime | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, competitor: str | None = None, contact_names: str | None = None, contacts: list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None = None, creator: str | None = None, days_open: int | None = None, days_in_stage: int | None = None, estimated_close_date: RFC3339DateTime | None = None, stage_start_date: RFC3339DateTime | None = None, gross_margin: float | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, is_private: bool | None = None, acl: str | None = None, open_date: RFC3339DateTime | None = None, probability: int | None = None, product_total: float | None = None, product: str | None = None, reason: str | None = None, source: str | None = None, source_id: str | None = None, stage: ActWebApiModelsOpportunitiesStageVariantVthvwc | ActWebApiModelsOpportunitiesStageVariantVthvwcDict | None = None, status: StatusOpenOrStr | None = None, status_name: str | None = None, import_date: RFC3339DateTime | None = None, total_per_company: float | None = None, total_per_contact: float | None = None, total_per_group: float | None = None, weighted_total: float | None = None, quickbooks_invoice_id: str | None = None, related_entities_resolver: bool | None = None, record_manager_id: str | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId` · `id_` — form field `id` · `name` — form field · `actual_close_date` — form field `actualCloseDate` · `companies` — form field · `competitor` — form field · `contact_names` — form field `contactNames` · `contacts` — form field · `creator` — form field · `days_open` — form field `daysOpen` · `days_in_stage` — form field `daysInStage` · `estimated_close_date` — form field `estimatedCloseDate` · `stage_start_date` — form field `stageStartDate` · `gross_margin` — form field `grossMargin` · `groups` — form field · `is_private` — form field `isPrivate` · `acl` — form field · `open_date` — form field `openDate` · `probability` — form field · `product_total` — form field `productTotal` · `product` — form field · `reason` — form field · `source` — form field · `source_id` — form field `sourceId` · `stage` — form field · `status` — form field · `status_name` — form field `statusName` · `import_date` — form field `importDate` · `total_per_company` — form field `totalPerCompany` · `total_per_contact` — form field `totalPerContact` · `total_per_group` — form field `totalPerGroup` · `weighted_total` — form field `weightedTotal` · `quickbooks_invoice_id` — form field `quickbooksInvoiceId` · `related_entities_resolver` — form field `relatedEntitiesResolver` · `record_manager_id` — form field `recordManagerID` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi, OpportunitiesPatchOpportunity254E3997ErrorBody]`
- **Error**: `OpportunitiesPatchOpportunity254E3997ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCompaniesEmbeddedCompany` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsCompaniesEmbeddedCompanyDict` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsContactsEmbeddedContact` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsContactsEmbeddedContactDict` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsGroupsEmbeddedGroup` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsGroupsEmbeddedGroupDict` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsOpportunitiesStageVariantVthvwc` | `act/models/act_web_api_models_opportunities_stage_variant_vthvwc.py` |
| `ActWebApiModelsOpportunitiesStageVariantVthvwcDict` | `act/models/act_web_api_models_opportunities_stage_variant_vthvwc.py` |
| `StatusOpenOrStr` | `act/models/enums/status_open.py` |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesPatchOpportunity254E3997ErrorBody` | `act/errors/opportunities_patch_opportunity254_e3997_error.py` |

### client.opportunities.opportunities_post_opportunity_process_4_f592_a0_c

- **Route**: `POST /api/opportunities/processes`
- **Signature**: `def opportunities_post_opportunity_process_4_f592_a0_c(*, name: str | None = None, status: StatusVariantHzilgyOrStr | None = None, description: str | None = None, stages: list[ActWebApiModelsOpportunitiesStageInfo | ActWebApiModelsOpportunitiesStageInfoDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `name` — form field · `status` — form field · `description` — form field · `stages` — form field
- **Returns (parsed)**: `ActWebApiModelsOpportunitiesProcessRequest`
- **Returns (raw)**: `ApiResult[ActWebApiModelsOpportunitiesProcessRequest, OpportunitiesPostOpportunityProcess4F592A0CErrorBody]`
- **Error**: `OpportunitiesPostOpportunityProcess4F592A0CErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `StatusVariantHzilgyOrStr` | `act/models/enums/status_variant_hzilgy.py` |
| `ActWebApiModelsOpportunitiesStageInfo` | `act/models/act_web_api_models_opportunities_stage_info.py` |
| `ActWebApiModelsOpportunitiesStageInfoDict` | `act/models/act_web_api_models_opportunities_stage_info.py` |
| `ActWebApiModelsOpportunitiesProcessRequest` | `act/models/act_web_api_models_opportunities_process_request.py` |
| `OpportunitiesPostOpportunityProcess4F592A0CErrorBody` | `act/errors/opportunities_post_opportunity_process4_f592_a0_c_error.py` |

### client.opportunities.opportunities_post_opportunity_product_128_dc173

- **Route**: `POST /api/opportunities/{opportunityId}/products`
- **Signature**: `def opportunities_post_opportunity_product_128_dc173(opportunity_id_template: str, *, id_: str | None = None, name: str | None = None, cost: float | None = None, create_date: RFC3339DateTime | None = None, discount: float | None = None, discount_price: float | None = None, edit_date: RFC3339DateTime | None = None, item_number: str | None = None, opportunity_id: str | None = None, price: float | None = None, product_id: str | None = None, quantity: float | None = None, type_: str | None = None, total: float | None = None, is_quickbooks_product: bool | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id_template`
- **Params**: `opportunity_id_template` — path `opportunityId` · `id_` — form field `id` · `name` — form field · `cost` — form field · `create_date` — form field `createDate` · `discount` — form field · `discount_price` — form field `discountPrice` · `edit_date` — form field `editDate` · `item_number` — form field `itemNumber` · `opportunity_id` — form field `opportunityID` · `price` — form field · `product_id` — form field `productID` · `quantity` — form field · `type_` — form field `type` · `total` — form field · `is_quickbooks_product` — form field `isQuickbooksProduct` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsOpportunitiesOpportunityProduct`
- **Returns (raw)**: `ApiResult[ActWebApiModelsOpportunitiesOpportunityProduct, OpportunitiesPostOpportunityProduct128Dc173ErrorBody]`
- **Error**: `OpportunitiesPostOpportunityProduct128Dc173ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityProduct` | `act/models/act_web_api_models_opportunities_opportunity_product.py` |
| `OpportunitiesPostOpportunityProduct128Dc173ErrorBody` | `act/errors/opportunities_post_opportunity_product128_dc173_error.py` |

### client.opportunities.opportunities_post_opportunity_stage_b14_f6438

- **Route**: `POST /api/opportunities/processes/{processId}/stages`
- **Signature**: `def opportunities_post_opportunity_stage_b14_f6438(process_id: str, *, name: str | None = None, description: str | None = None, probability: int | None = None, number: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `process_id`
- **Params**: `process_id` — path `processId` · `name` — form field · `description` — form field · `probability` — form field · `number` — form field
- **Returns (parsed)**: `ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi, OpportunitiesPostOpportunityStageB14F6438ErrorBody]`
- **Error**: `OpportunitiesPostOpportunityStageB14F6438ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_stage_act_web_api_opportunities_api.py` |
| `OpportunitiesPostOpportunityStageB14F6438ErrorBody` | `act/errors/opportunities_post_opportunity_stage_b14_f6438_error.py` |

### client.opportunities.opportunities_post_opportunity_a5_efcd6_e

- **Route**: `POST /api/opportunities`
- **Signature**: `def opportunities_post_opportunity_a5_efcd6_e(*, id_: str | None = None, name: str | None = None, actual_close_date: RFC3339DateTime | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, competitor: str | None = None, contact_names: str | None = None, contacts: list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None = None, creator: str | None = None, days_open: int | None = None, days_in_stage: int | None = None, estimated_close_date: RFC3339DateTime | None = None, stage_start_date: RFC3339DateTime | None = None, gross_margin: float | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, is_private: bool | None = None, acl: str | None = None, open_date: RFC3339DateTime | None = None, probability: int | None = None, product_total: float | None = None, product: str | None = None, reason: str | None = None, source: str | None = None, source_id: str | None = None, stage: ActWebApiModelsOpportunitiesStageVariantVthvwc | ActWebApiModelsOpportunitiesStageVariantVthvwcDict | None = None, status: StatusOpenOrStr | None = None, status_name: str | None = None, import_date: RFC3339DateTime | None = None, total_per_company: float | None = None, total_per_contact: float | None = None, total_per_group: float | None = None, weighted_total: float | None = None, quickbooks_invoice_id: str | None = None, related_entities_resolver: bool | None = None, record_manager_id: str | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `id_` — form field `id` · `name` — form field · `actual_close_date` — form field `actualCloseDate` · `companies` — form field · `competitor` — form field · `contact_names` — form field `contactNames` · `contacts` — form field · `creator` — form field · `days_open` — form field `daysOpen` · `days_in_stage` — form field `daysInStage` · `estimated_close_date` — form field `estimatedCloseDate` · `stage_start_date` — form field `stageStartDate` · `gross_margin` — form field `grossMargin` · `groups` — form field · `is_private` — form field `isPrivate` · `acl` — form field · `open_date` — form field `openDate` · `probability` — form field · `product_total` — form field `productTotal` · `product` — form field · `reason` — form field · `source` — form field · `source_id` — form field `sourceId` · `stage` — form field · `status` — form field · `status_name` — form field `statusName` · `import_date` — form field `importDate` · `total_per_company` — form field `totalPerCompany` · `total_per_contact` — form field `totalPerContact` · `total_per_group` — form field `totalPerGroup` · `weighted_total` — form field `weightedTotal` · `quickbooks_invoice_id` — form field `quickbooksInvoiceId` · `related_entities_resolver` — form field `relatedEntitiesResolver` · `record_manager_id` — form field `recordManagerID` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi, OpportunitiesPostOpportunityA5Efcd6EErrorBody]`
- **Error**: `OpportunitiesPostOpportunityA5Efcd6EErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCompaniesEmbeddedCompany` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsCompaniesEmbeddedCompanyDict` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsContactsEmbeddedContact` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsContactsEmbeddedContactDict` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsGroupsEmbeddedGroup` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsGroupsEmbeddedGroupDict` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsOpportunitiesStageVariantVthvwc` | `act/models/act_web_api_models_opportunities_stage_variant_vthvwc.py` |
| `ActWebApiModelsOpportunitiesStageVariantVthvwcDict` | `act/models/act_web_api_models_opportunities_stage_variant_vthvwc.py` |
| `StatusOpenOrStr` | `act/models/enums/status_open.py` |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesPostOpportunityA5Efcd6EErrorBody` | `act/errors/opportunities_post_opportunity_a5_efcd6_e_error.py` |

### client.opportunities.opportunities_put_associated_opportunities_to_company_9_e6_c3979

- **Route**: `PUT /api/companies/{companyId}/associated-opportunities`
- **Signature**: `def opportunities_put_associated_opportunities_to_company_9_e6_c3979(company_id: str, *, phone_format: PhoneFormatOrStr | None = None, opportunities: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`
- **Params**: `company_id` — path `companyId` · `phone_format` — query `phoneFormat` · `opportunities` — form field
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi], OpportunitiesPutAssociatedOpportunitiesToCompany9E6C3979ErrorBody]`
- **Error**: `OpportunitiesPutAssociatedOpportunitiesToCompany9E6C3979ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesPutAssociatedOpportunitiesToCompany9E6C3979ErrorBody` | `act/errors/opportunities_put_associated_opportunities_to_company9_e6_c3979_error.py` |

### client.opportunities.opportunities_put_associated_opportunities_to_company_b42852_b2

- **Route**: `PUT /api/companies/{companyId}/associated-opportunities/{opportunityId}`
- **Signature**: `def opportunities_put_associated_opportunities_to_company_b42852_b2(company_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `company_id`, `opportunity_id`
- **Params**: `company_id` — path `companyId` · `opportunity_id` — path `opportunityId`
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi], OpportunitiesPutAssociatedOpportunitiesToCompanyB42852B2ErrorBody]`
- **Error**: `OpportunitiesPutAssociatedOpportunitiesToCompanyB42852B2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesPutAssociatedOpportunitiesToCompanyB42852B2ErrorBody` | `act/errors/opportunities_put_associated_opportunities_to_company_b42852_b2_error.py` |

### client.opportunities.opportunities_put_associated_opportunities_to_contact_11_f1253_c

- **Route**: `PUT /api/contacts/{contactId}/associated-opportunities/{opportunityId}`
- **Signature**: `def opportunities_put_associated_opportunities_to_contact_11_f1253_c(contact_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`, `opportunity_id`
- **Params**: `contact_id` — path `contactId` · `opportunity_id` — path `opportunityId`
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi], OpportunitiesPutAssociatedOpportunitiesToContact11F1253CErrorBody]`
- **Error**: `OpportunitiesPutAssociatedOpportunitiesToContact11F1253CErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesPutAssociatedOpportunitiesToContact11F1253CErrorBody` | `act/errors/opportunities_put_associated_opportunities_to_contact11_f1253_c_error.py` |

### client.opportunities.opportunities_put_associated_opportunities_to_contact_a692_e128

- **Route**: `PUT /api/contacts/{contactId}/associated-opportunities`
- **Signature**: `def opportunities_put_associated_opportunities_to_contact_a692_e128(contact_id: str, *, opportunities: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `contact_id`
- **Params**: `contact_id` — path `contactId` · `opportunities` — form field
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi], OpportunitiesPutAssociatedOpportunitiesToContactA692E128ErrorBody]`
- **Error**: `OpportunitiesPutAssociatedOpportunitiesToContactA692E128ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesPutAssociatedOpportunitiesToContactA692E128ErrorBody` | `act/errors/opportunities_put_associated_opportunities_to_contact_a692_e128_error.py` |

### client.opportunities.opportunities_put_associated_opportunities_to_group_1_af6_f015

- **Route**: `PUT /api/groups/{groupId}/associated-opportunities`
- **Signature**: `def opportunities_put_associated_opportunities_to_group_1_af6_f015(group_id: str, *, phone_format: PhoneFormatOrStr | None = None, opportunities: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`
- **Params**: `group_id` — path `groupId` · `phone_format` — query `phoneFormat` · `opportunities` — form field
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi], OpportunitiesPutAssociatedOpportunitiesToGroup1Af6F015ErrorBody]`
- **Error**: `OpportunitiesPutAssociatedOpportunitiesToGroup1Af6F015ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `PhoneFormatOrStr` | `act/models/enums/phone_format.py` |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesPutAssociatedOpportunitiesToGroup1Af6F015ErrorBody` | `act/errors/opportunities_put_associated_opportunities_to_group1_af6_f015_error.py` |

### client.opportunities.opportunities_put_associated_opportunities_to_group_5_bc8251_d

- **Route**: `PUT /api/groups/{groupId}/associated-opportunities/{opportunityId}`
- **Signature**: `def opportunities_put_associated_opportunities_to_group_5_bc8251_d(group_id: str, opportunity_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `group_id`, `opportunity_id`
- **Params**: `group_id` — path `groupId` · `opportunity_id` — path `opportunityId`
- **Returns (parsed)**: `list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi]`
- **Returns (raw)**: `ApiResult[list[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi], OpportunitiesPutAssociatedOpportunitiesToGroup5Bc8251DErrorBody]`
- **Error**: `OpportunitiesPutAssociatedOpportunitiesToGroup5Bc8251DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesPutAssociatedOpportunitiesToGroup5Bc8251DErrorBody` | `act/errors/opportunities_put_associated_opportunities_to_group5_bc8251_d_error.py` |

### client.opportunities.opportunities_put_opportunity_accessors_9206_d7_e6

- **Route**: `PUT /api/opportunities/{opportunityId}/access`
- **Signature**: `def opportunities_put_opportunity_accessors_9206_d7_e6(opportunity_id: str, *, type_: TypeOrStr | None = None, accessors: list[ActWebApiModelsUsersAccessor | ActWebApiModelsUsersAccessorDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId` · `type_` — form field `type` · `accessors` — form field
- **Returns (parsed)**: `ActWebApiModelsContactsAccessLevel`
- **Returns (raw)**: `ApiResult[ActWebApiModelsContactsAccessLevel, OpportunitiesPutOpportunityAccessors9206D7E6ErrorBody]`
- **Error**: `OpportunitiesPutOpportunityAccessors9206D7E6ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `TypeOrStr` | `act/models/enums/type.py` |
| `ActWebApiModelsUsersAccessor` | `act/models/act_web_api_models_users_accessor.py` |
| `ActWebApiModelsUsersAccessorDict` | `act/models/act_web_api_models_users_accessor.py` |
| `ActWebApiModelsContactsAccessLevel` | `act/models/act_web_api_models_contacts_access_level.py` |
| `OpportunitiesPutOpportunityAccessors9206D7E6ErrorBody` | `act/errors/opportunities_put_opportunity_accessors9206_d7_e6_error.py` |

### client.opportunities.opportunities_put_opportunity_process_2391_cbff

- **Route**: `PUT /api/opportunities/processes/{processId}`
- **Signature**: `def opportunities_put_opportunity_process_2391_cbff(process_id: str, *, id_: str | None = None, name: str | None = None, description: str | None = None, status: StatusActWebApiGroupsApiOrStr | None = None, stages_count: int | None = None, stages: list[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi | ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict] | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `process_id`
- **Params**: `process_id` — path `processId` · `id_` — form field `id` · `name` — form field · `description` — form field · `status` — form field · `stages_count` — form field `stagesCount` · `stages` — form field
- **Returns (parsed)**: `ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi, OpportunitiesPutOpportunityProcess2391CbffErrorBody]`
- **Error**: `OpportunitiesPutOpportunityProcess2391CbffErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `StatusActWebApiGroupsApiOrStr` | `act/models/enums/status_act_web_api_groups_api.py` |
| `ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_stage_act_web_api_opportunities_api.py` |
| `ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApiDict` | `act/models/act_web_api_models_opportunities_stage_act_web_api_opportunities_api.py` |
| `ActWebApiModelsOpportunitiesProcessActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_process_act_web_api_opportunities_api.py` |
| `OpportunitiesPutOpportunityProcess2391CbffErrorBody` | `act/errors/opportunities_put_opportunity_process2391_cbff_error.py` |

### client.opportunities.opportunities_put_opportunity_product_9_e7_ea7_c6

- **Route**: `PUT /api/opportunities/{opportunityId}/products/{productId}`
- **Signature**: `def opportunities_put_opportunity_product_9_e7_ea7_c6(opportunity_id_template: str, product_id_template: str, *, id_: str | None = None, name: str | None = None, cost: float | None = None, create_date: RFC3339DateTime | None = None, discount: float | None = None, discount_price: float | None = None, edit_date: RFC3339DateTime | None = None, item_number: str | None = None, opportunity_id: str | None = None, price: float | None = None, product_id: str | None = None, quantity: float | None = None, type_: str | None = None, total: float | None = None, is_quickbooks_product: bool | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id_template`, `product_id_template`
- **Params**: `opportunity_id_template` — path `opportunityId` · `product_id_template` — path `productId` · `id_` — form field `id` · `name` — form field · `cost` — form field · `create_date` — form field `createDate` · `discount` — form field · `discount_price` — form field `discountPrice` · `edit_date` — form field `editDate` · `item_number` — form field `itemNumber` · `opportunity_id` — form field `opportunityID` · `price` — form field · `product_id` — form field `productID` · `quantity` — form field · `type_` — form field `type` · `total` — form field · `is_quickbooks_product` — form field `isQuickbooksProduct` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsOpportunitiesOpportunityProduct`
- **Returns (raw)**: `ApiResult[ActWebApiModelsOpportunitiesOpportunityProduct, OpportunitiesPutOpportunityProduct9E7Ea7C6ErrorBody]`
- **Error**: `OpportunitiesPutOpportunityProduct9E7Ea7C6ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesOpportunityProduct` | `act/models/act_web_api_models_opportunities_opportunity_product.py` |
| `OpportunitiesPutOpportunityProduct9E7Ea7C6ErrorBody` | `act/errors/opportunities_put_opportunity_product9_e7_ea7_c6_error.py` |

### client.opportunities.opportunities_put_opportunity_stage_c1_a3196_d

- **Route**: `PUT /api/opportunities/stages/{stageId}`
- **Signature**: `def opportunities_put_opportunity_stage_c1_a3196_d(stage_id: str, *, id_: str | None = None, name: str | None = None, description: str | None = None, probability: int | None = None, number: int | None = None, process: ActWebApiModelsOpportunitiesProcessVariantAziqqt | ActWebApiModelsOpportunitiesProcessVariantAziqqtDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `stage_id`
- **Params**: `stage_id` — path `stageId` · `id_` — form field `id` · `name` — form field · `description` — form field · `probability` — form field · `number` — form field · `process` — form field
- **Returns (parsed)**: `ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi, OpportunitiesPutOpportunityStageC1A3196DErrorBody]`
- **Error**: `OpportunitiesPutOpportunityStageC1A3196DErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsOpportunitiesProcessVariantAziqqt` | `act/models/act_web_api_models_opportunities_process_variant_aziqqt.py` |
| `ActWebApiModelsOpportunitiesProcessVariantAziqqtDict` | `act/models/act_web_api_models_opportunities_process_variant_aziqqt.py` |
| `ActWebApiModelsOpportunitiesStageActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_stage_act_web_api_opportunities_api.py` |
| `OpportunitiesPutOpportunityStageC1A3196DErrorBody` | `act/errors/opportunities_put_opportunity_stage_c1_a3196_d_error.py` |

### client.opportunities.opportunities_put_opportunity_a7_a0_ec30

- **Route**: `PUT /api/opportunities/{opportunityId}`
- **Signature**: `def opportunities_put_opportunity_a7_a0_ec30(opportunity_id: str, *, id_: str | None = None, name: str | None = None, actual_close_date: RFC3339DateTime | None = None, companies: list[ActWebApiModelsCompaniesEmbeddedCompany | ActWebApiModelsCompaniesEmbeddedCompanyDict] | None = None, competitor: str | None = None, contact_names: str | None = None, contacts: list[ActWebApiModelsContactsEmbeddedContact | ActWebApiModelsContactsEmbeddedContactDict] | None = None, creator: str | None = None, days_open: int | None = None, days_in_stage: int | None = None, estimated_close_date: RFC3339DateTime | None = None, stage_start_date: RFC3339DateTime | None = None, gross_margin: float | None = None, groups: list[ActWebApiModelsGroupsEmbeddedGroup | ActWebApiModelsGroupsEmbeddedGroupDict] | None = None, is_private: bool | None = None, acl: str | None = None, open_date: RFC3339DateTime | None = None, probability: int | None = None, product_total: float | None = None, product: str | None = None, reason: str | None = None, source: str | None = None, source_id: str | None = None, stage: ActWebApiModelsOpportunitiesStageVariantVthvwc | ActWebApiModelsOpportunitiesStageVariantVthvwcDict | None = None, status: StatusOpenOrStr | None = None, status_name: str | None = None, import_date: RFC3339DateTime | None = None, total_per_company: float | None = None, total_per_contact: float | None = None, total_per_group: float | None = None, weighted_total: float | None = None, quickbooks_invoice_id: str | None = None, related_entities_resolver: bool | None = None, record_manager_id: str | None = None, custom_fields: dict[str, dict[str, Any]] | None = None, created: RFC3339DateTime | None = None, edited: RFC3339DateTime | None = None, edited_by: str | None = None, record_manager: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `opportunity_id`
- **Params**: `opportunity_id` — path `opportunityId` · `id_` — form field `id` · `name` — form field · `actual_close_date` — form field `actualCloseDate` · `companies` — form field · `competitor` — form field · `contact_names` — form field `contactNames` · `contacts` — form field · `creator` — form field · `days_open` — form field `daysOpen` · `days_in_stage` — form field `daysInStage` · `estimated_close_date` — form field `estimatedCloseDate` · `stage_start_date` — form field `stageStartDate` · `gross_margin` — form field `grossMargin` · `groups` — form field · `is_private` — form field `isPrivate` · `acl` — form field · `open_date` — form field `openDate` · `probability` — form field · `product_total` — form field `productTotal` · `product` — form field · `reason` — form field · `source` — form field · `source_id` — form field `sourceId` · `stage` — form field · `status` — form field · `status_name` — form field `statusName` · `import_date` — form field `importDate` · `total_per_company` — form field `totalPerCompany` · `total_per_contact` — form field `totalPerContact` · `total_per_group` — form field `totalPerGroup` · `weighted_total` — form field `weightedTotal` · `quickbooks_invoice_id` — form field `quickbooksInvoiceId` · `related_entities_resolver` — form field `relatedEntitiesResolver` · `record_manager_id` — form field `recordManagerID` · `custom_fields` — form field `customFields` · `created` — form field · `edited` — form field · `edited_by` — form field `editedBy` · `record_manager` — form field `recordManager`
- **Returns (parsed)**: `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi`
- **Returns (raw)**: `ApiResult[ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi, OpportunitiesPutOpportunityA7A0Ec30ErrorBody]`
- **Error**: `OpportunitiesPutOpportunityA7A0Ec30ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 401, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActWebApiModelsCompaniesEmbeddedCompany` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsCompaniesEmbeddedCompanyDict` | `act/models/act_web_api_models_companies_embedded_company.py` |
| `ActWebApiModelsContactsEmbeddedContact` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsContactsEmbeddedContactDict` | `act/models/act_web_api_models_contacts_embedded_contact.py` |
| `ActWebApiModelsGroupsEmbeddedGroup` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsGroupsEmbeddedGroupDict` | `act/models/act_web_api_models_groups_embedded_group.py` |
| `ActWebApiModelsOpportunitiesStageVariantVthvwc` | `act/models/act_web_api_models_opportunities_stage_variant_vthvwc.py` |
| `ActWebApiModelsOpportunitiesStageVariantVthvwcDict` | `act/models/act_web_api_models_opportunities_stage_variant_vthvwc.py` |
| `StatusOpenOrStr` | `act/models/enums/status_open.py` |
| `ActWebApiModelsOpportunitiesOpportunityActWebApiOpportunitiesApi` | `act/models/act_web_api_models_opportunities_opportunity_act_web_api_opportunities_api.py` |
| `OpportunitiesPutOpportunityA7A0Ec30ErrorBody` | `act/errors/opportunities_put_opportunity_a7_a0_ec30_error.py` |

