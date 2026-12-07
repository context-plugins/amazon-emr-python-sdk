<!-- Generated file — do not edit; regenerated with the SDK. -->

# AutoTerminationPolicyApi — operations

Accessor: `client.auto_termination_policy_api` · Source: `amazon_emr/apis/auto_termination_policy_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.auto_termination_policy_api.get_auto_termination_policy

- **Route**: `POST /#GetAutoTerminationPolicy`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def get_auto_termination_policy(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetOrStr` | `amazon_emr/models/enums/x_amz_target.py` |

### client.auto_termination_policy_api.put_auto_termination_policy

- **Route**: `POST /#PutAutoTerminationPolicy`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def put_auto_termination_policy(x_amz_target: XAmzTargetPutAutoTerminationPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetPutAutoTerminationPolicyOrStr` | `amazon_emr/models/enums/x_amz_target_put_auto_termination_policy.py` |

### client.auto_termination_policy_api.remove_auto_termination_policy

- **Route**: `POST /#RemoveAutoTerminationPolicy`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def remove_auto_termination_policy(x_amz_target: XAmzTargetRemoveAutoTerminationPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveAutoTerminationPolicyOrStr` | `amazon_emr/models/enums/x_amz_target_remove_auto_termination_policy.py` |

