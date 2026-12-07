<!-- Generated file — do not edit; regenerated with the SDK. -->

# ManagedScalingPolicyApi — operations

Accessor: `client.managed_scaling_policy_api` · Source: `amazon_emr/apis/managed_scaling_policy_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.managed_scaling_policy_api.get_managed_scaling_policy

- **Route**: `POST /#GetManagedScalingPolicy`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def get_managed_scaling_policy(x_amz_target: XAmzTargetAmazonEmrManagedScalingPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEmrManagedScalingPolicyApiOrStr` | `amazon_emr/models/enums/x_amz_target_amazon_emr_managed_scaling_policy_api.py` |

### client.managed_scaling_policy_api.put_managed_scaling_policy

- **Route**: `POST /#PutManagedScalingPolicy`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def put_managed_scaling_policy(x_amz_target: XAmzTargetPutManagedScalingPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetPutManagedScalingPolicyOrStr` | `amazon_emr/models/enums/x_amz_target_put_managed_scaling_policy.py` |

### client.managed_scaling_policy_api.remove_managed_scaling_policy

- **Route**: `POST /#RemoveManagedScalingPolicy`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def remove_managed_scaling_policy(x_amz_target: XAmzTargetRemoveManagedScalingPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveManagedScalingPolicyOrStr` | `amazon_emr/models/enums/x_amz_target_remove_managed_scaling_policy.py` |

