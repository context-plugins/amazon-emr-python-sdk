<!-- Generated file — do not edit; regenerated with the SDK. -->

# StudioApi — operations

Accessor: `client.studio_api` · Source: `amazon_emr/apis/studio_api.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.studio_api.create_studio

- **Route**: `POST /#CreateStudio`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def create_studio(x_amz_target: XAmzTargetAmazonEmrStudioApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateStudioErrorBody]`
- **Error**: `CreateStudioErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEmrStudioApiOrStr` | `amazon_emr/models/enums/x_amz_target_amazon_emr_studio_api.py` |
| `CreateStudioErrorBody` | `amazon_emr/errors/create_studio_error.py` |

### client.studio_api.delete_studio

- **Route**: `POST /#DeleteStudio`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def delete_studio(x_amz_target: XAmzTargetDeleteStudioOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteStudioErrorBody]`
- **Error**: `DeleteStudioErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDeleteStudioOrStr` | `amazon_emr/models/enums/x_amz_target_delete_studio.py` |
| `DeleteStudioErrorBody` | `amazon_emr/errors/delete_studio_error.py` |

### client.studio_api.describe_studio

- **Route**: `POST /#DescribeStudio`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def describe_studio(x_amz_target: XAmzTargetDescribeStudioOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeStudioErrorBody]`
- **Error**: `DescribeStudioErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeStudioOrStr` | `amazon_emr/models/enums/x_amz_target_describe_studio.py` |
| `DescribeStudioErrorBody` | `amazon_emr/errors/describe_studio_error.py` |

### client.studio_api.list_studios

- **Route**: `POST /#ListStudios`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def list_studios(x_amz_target: XAmzTargetListStudiosOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListStudiosErrorBody]`
- **Error**: `ListStudiosErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListStudiosOrStr` | `amazon_emr/models/enums/x_amz_target_list_studios.py` |
| `ListStudiosErrorBody` | `amazon_emr/errors/list_studios_error.py` |

### client.studio_api.update_studio

- **Route**: `POST /#UpdateStudio`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def update_studio(x_amz_target: XAmzTargetUpdateStudioOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateStudioErrorBody]`
- **Error**: `UpdateStudioErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetUpdateStudioOrStr` | `amazon_emr/models/enums/x_amz_target_update_studio.py` |
| `UpdateStudioErrorBody` | `amazon_emr/errors/update_studio_error.py` |

