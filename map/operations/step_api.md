<!-- Generated file — do not edit; regenerated with the SDK. -->

# StepApi — operations

Accessor: `client.step_api` · Source: `amazon_emr/apis/step_api.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.step_api.cancel_steps

- **Route**: `POST /#CancelSteps`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def cancel_steps(x_amz_target: XAmzTargetAmazonEmrStepApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CancelStepsErrorBody]`
- **Error**: `CancelStepsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEmrStepApiOrStr` | `amazon_emr/models/enums/x_amz_target_amazon_emr_step_api.py` |
| `CancelStepsErrorBody` | `amazon_emr/errors/cancel_steps_error.py` |

### client.step_api.describe_step

- **Route**: `POST /#DescribeStep`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def describe_step(x_amz_target: XAmzTargetDescribeStepOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeStepErrorBody]`
- **Error**: `DescribeStepErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeStepOrStr` | `amazon_emr/models/enums/x_amz_target_describe_step.py` |
| `DescribeStepErrorBody` | `amazon_emr/errors/describe_step_error.py` |

### client.step_api.list_steps

- **Route**: `POST /#ListSteps`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def list_steps(x_amz_target: XAmzTargetListStepsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListStepsErrorBody]`
- **Error**: `ListStepsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListStepsOrStr` | `amazon_emr/models/enums/x_amz_target_list_steps.py` |
| `ListStepsErrorBody` | `amazon_emr/errors/list_steps_error.py` |

