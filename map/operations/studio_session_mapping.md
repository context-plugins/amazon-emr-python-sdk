<!-- Generated file — do not edit; regenerated with the SDK. -->

# StudioSessionMapping — operations

Accessor: `client.studio_session_mapping` · Source: `amazon_emr/apis/studio_session_mapping.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.studio_session_mapping.create_studio_session_mapping

- **Route**: `POST /#CreateStudioSessionMapping`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def create_studio_session_mapping(x_amz_target: XAmzTargetAmazonEmrStudioSessionMappingApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateStudioSessionMappingErrorBody]`
- **Error**: `CreateStudioSessionMappingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEmrStudioSessionMappingApiOrStr` | `amazon_emr/models/enums/x_amz_target_amazon_emr_studio_session_mapping_api.py` |
| `CreateStudioSessionMappingErrorBody` | `amazon_emr/errors/create_studio_session_mapping_error.py` |

### client.studio_session_mapping.delete_studio_session_mapping

- **Route**: `POST /#DeleteStudioSessionMapping`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def delete_studio_session_mapping(x_amz_target: XAmzTargetDeleteStudioSessionMappingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteStudioSessionMappingErrorBody]`
- **Error**: `DeleteStudioSessionMappingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteStudioSessionMappingOrStr` | `amazon_emr/models/enums/x_amz_target_delete_studio_session_mapping.py` |
| `DeleteStudioSessionMappingErrorBody` | `amazon_emr/errors/delete_studio_session_mapping_error.py` |

### client.studio_session_mapping.get_studio_session_mapping

- **Route**: `POST /#GetStudioSessionMapping`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def get_studio_session_mapping(x_amz_target: XAmzTargetGetStudioSessionMappingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetStudioSessionMappingErrorBody]`
- **Error**: `GetStudioSessionMappingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetStudioSessionMappingOrStr` | `amazon_emr/models/enums/x_amz_target_get_studio_session_mapping.py` |
| `GetStudioSessionMappingErrorBody` | `amazon_emr/errors/get_studio_session_mapping_error.py` |

### client.studio_session_mapping.list_studio_session_mappings

- **Route**: `POST /#ListStudioSessionMappings`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def list_studio_session_mappings(x_amz_target: XAmzTargetListStudioSessionMappingsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListStudioSessionMappingsErrorBody]`
- **Error**: `ListStudioSessionMappingsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListStudioSessionMappingsOrStr` | `amazon_emr/models/enums/x_amz_target_list_studio_session_mappings.py` |
| `ListStudioSessionMappingsErrorBody` | `amazon_emr/errors/list_studio_session_mappings_error.py` |

### client.studio_session_mapping.update_studio_session_mapping

- **Route**: `POST /#UpdateStudioSessionMapping`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def update_studio_session_mapping(x_amz_target: XAmzTargetUpdateStudioSessionMappingOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateStudioSessionMappingErrorBody]`
- **Error**: `UpdateStudioSessionMappingErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateStudioSessionMappingOrStr` | `amazon_emr/models/enums/x_amz_target_update_studio_session_mapping.py` |
| `UpdateStudioSessionMappingErrorBody` | `amazon_emr/errors/update_studio_session_mapping_error.py` |

