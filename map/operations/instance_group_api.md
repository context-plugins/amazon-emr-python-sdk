<!-- Generated file — do not edit; regenerated with the SDK. -->

# InstanceGroupApi — operations

Accessor: `client.instance_group_api` · Source: `amazon_emr/apis/instance_group_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.instance_group_api.add_instance_groups

- **Route**: `POST /#AddInstanceGroups`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def add_instance_groups(x_amz_target: XAmzTargetAmazonEmrInstanceGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddInstanceGroupsErrorBody]`
- **Error**: `AddInstanceGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEmrInstanceGroupApiOrStr` | `amazon_emr/models/enums/x_amz_target_amazon_emr_instance_group_api.py` |
| `AddInstanceGroupsErrorBody` | `amazon_emr/errors/add_instance_groups_error.py` |

### client.instance_group_api.list_instance_groups

- **Route**: `POST /#ListInstanceGroups`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def list_instance_groups(x_amz_target: XAmzTargetListInstanceGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListInstanceGroupsErrorBody]`
- **Error**: `ListInstanceGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListInstanceGroupsOrStr` | `amazon_emr/models/enums/x_amz_target_list_instance_groups.py` |
| `ListInstanceGroupsErrorBody` | `amazon_emr/errors/list_instance_groups_error.py` |

### client.instance_group_api.modify_instance_groups

- **Route**: `POST /#ModifyInstanceGroups`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def modify_instance_groups(x_amz_target: XAmzTargetModifyInstanceGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyInstanceGroupsErrorBody]`
- **Error**: `ModifyInstanceGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyInstanceGroupsOrStr` | `amazon_emr/models/enums/x_amz_target_modify_instance_groups.py` |
| `ModifyInstanceGroupsErrorBody` | `amazon_emr/errors/modify_instance_groups_error.py` |

