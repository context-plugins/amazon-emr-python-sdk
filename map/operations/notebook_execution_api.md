<!-- Generated file — do not edit; regenerated with the SDK. -->

# NotebookExecutionApi — operations

Accessor: `client.notebook_execution_api` · Source: `amazon_emr/apis/notebook_execution_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.notebook_execution_api.describe_notebook_execution

- **Route**: `POST /#DescribeNotebookExecution`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def describe_notebook_execution(x_amz_target: XAmzTargetAmazonEmrNotebookExecutionApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeNotebookExecutionErrorBody]`
- **Error**: `DescribeNotebookExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEmrNotebookExecutionApiOrStr` | `amazon_emr/models/enums/x_amz_target_amazon_emr_notebook_execution_api.py` |
| `DescribeNotebookExecutionErrorBody` | `amazon_emr/errors/describe_notebook_execution_error.py` |

### client.notebook_execution_api.list_notebook_executions

- **Route**: `POST /#ListNotebookExecutions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def list_notebook_executions(x_amz_target: XAmzTargetListNotebookExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListNotebookExecutionsErrorBody]`
- **Error**: `ListNotebookExecutionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListNotebookExecutionsOrStr` | `amazon_emr/models/enums/x_amz_target_list_notebook_executions.py` |
| `ListNotebookExecutionsErrorBody` | `amazon_emr/errors/list_notebook_executions_error.py` |

### client.notebook_execution_api.start_notebook_execution

- **Route**: `POST /#StartNotebookExecution`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def start_notebook_execution(x_amz_target: XAmzTargetStartNotebookExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartNotebookExecutionErrorBody]`
- **Error**: `StartNotebookExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartNotebookExecutionOrStr` | `amazon_emr/models/enums/x_amz_target_start_notebook_execution.py` |
| `StartNotebookExecutionErrorBody` | `amazon_emr/errors/start_notebook_execution_error.py` |

### client.notebook_execution_api.stop_notebook_execution

- **Route**: `POST /#StopNotebookExecution`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def stop_notebook_execution(x_amz_target: XAmzTargetStopNotebookExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StopNotebookExecutionErrorBody]`
- **Error**: `StopNotebookExecutionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStopNotebookExecutionOrStr` | `amazon_emr/models/enums/x_amz_target_stop_notebook_execution.py` |
| `StopNotebookExecutionErrorBody` | `amazon_emr/errors/stop_notebook_execution_error.py` |

