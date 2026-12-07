<!-- Generated file — do not edit; regenerated with the SDK. -->

# Jobruns — operations

Accessor: `client.jobruns` · Source: `amazon_emr/apis/jobruns.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.jobruns.cancel_job_run

- **Route**: `DELETE /virtualclusters/{virtualClusterId}/jobruns/{id}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def cancel_job_run(id_: str, virtual_cluster_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `virtual_cluster_id`
- **Params**: `id_` — path `id` · `virtual_cluster_id` — path `virtualClusterId`
- **Returns (parsed)**: `CancelJobRunResponse`
- **Returns (raw)**: `ApiResult[CancelJobRunResponse, CancelJobRunErrorBody]`
- **Error**: `CancelJobRunErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `CancelJobRunResponse` | `amazon_emr/models/cancel_job_run_response.py` |
| `CancelJobRunErrorBody` | `amazon_emr/errors/cancel_job_run_error.py` |
| `ValidationException` | `amazon_emr/models/validation_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.jobruns.cancel_job_run_amazon_emr_jobruns_api

- **Route**: `DELETE /applications/{applicationId}/jobruns/{jobRunId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def cancel_job_run_amazon_emr_jobruns_api(application_id: str, job_run_id: str, *, shutdown_grace_period_in_seconds: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `job_run_id`
- **Params**: `application_id` — path `applicationId` · `job_run_id` — path `jobRunId` · `shutdown_grace_period_in_seconds` — query `shutdownGracePeriodInSeconds`
- **Returns (parsed)**: `EmrServerlessCancelJobRunResponse`
- **Returns (raw)**: `ApiResult[EmrServerlessCancelJobRunResponse, CancelJobRunAmazonEmrJobrunsApiErrorBody]`
- **Error**: `CancelJobRunAmazonEmrJobrunsApiErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessResourceNotFoundException` [404] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EmrServerlessCancelJobRunResponse` | `amazon_emr/models/emr_serverless_cancel_job_run_response.py` |
| `CancelJobRunAmazonEmrJobrunsApiErrorBody` | `amazon_emr/errors/cancel_job_run_amazon_emr_jobruns_api_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.jobruns.describe_job_run

- **Route**: `GET /virtualclusters/{virtualClusterId}/jobruns/{id}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def describe_job_run(id_: str, virtual_cluster_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `virtual_cluster_id`
- **Params**: `id_` — path `id` · `virtual_cluster_id` — path `virtualClusterId`
- **Returns (parsed)**: `DescribeJobRunResponse`
- **Returns (raw)**: `ApiResult[DescribeJobRunResponse, DescribeJobRunErrorBody]`
- **Error**: `DescribeJobRunErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeJobRunResponse` | `amazon_emr/models/describe_job_run_response.py` |
| `DescribeJobRunErrorBody` | `amazon_emr/errors/describe_job_run_error.py` |
| `ResourceNotFoundException` | `amazon_emr/models/resource_not_found_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.jobruns.get_job_run

- **Route**: `GET /applications/{applicationId}/jobruns/{jobRunId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_job_run(application_id: str, job_run_id: str, *, attempt: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `job_run_id`
- **Params**: `application_id` — path `applicationId` · `job_run_id` — path `jobRunId` · `attempt` — query
- **Returns (parsed)**: `GetJobRunResponse`
- **Returns (raw)**: `ApiResult[GetJobRunResponse, GetJobRunErrorBody]`
- **Error**: `GetJobRunErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessResourceNotFoundException` [404] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetJobRunResponse` | `amazon_emr/models/get_job_run_response.py` |
| `GetJobRunErrorBody` | `amazon_emr/errors/get_job_run_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.jobruns.list_job_runs

- **Route**: `GET /virtualclusters/{virtualClusterId}/jobruns`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def list_job_runs(virtual_cluster_id: str, *, created_before: RFC3339DateTime | None = None, created_after: RFC3339DateTime | None = None, name: str | None = None, states: list[StateListJobRunsOrStr] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `virtual_cluster_id`
- **Params**: `virtual_cluster_id` — path `virtualClusterId` · `created_before` — query `createdBefore` · `created_after` — query `createdAfter` · `name` — query · `states` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListJobRunsResponse`
- **Returns (raw)**: `ApiResult[ListJobRunsResponse, ListJobRunsErrorBody]`
- **Error**: `ListJobRunsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StateListJobRunsOrStr` | `amazon_emr/models/enums/state_list_job_runs.py` |
| `ListJobRunsResponse` | `amazon_emr/models/list_job_runs_response.py` |
| `ListJobRunsErrorBody` | `amazon_emr/errors/list_job_runs_error.py` |
| `ValidationException` | `amazon_emr/models/validation_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.jobruns.list_job_runs_amazon_emr_jobruns_api

- **Route**: `GET /applications/{applicationId}/jobruns`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_job_runs_amazon_emr_jobruns_api(application_id: str, *, next_token: str | None = None, max_results: int | None = None, created_at_after: RFC3339DateTime | None = None, created_at_before: RFC3339DateTime | None = None, states: list[str] | None = None, mode: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `created_at_after` — query `createdAtAfter` · `created_at_before` — query `createdAtBefore` · `states` — query · `mode` — query
- **Returns (parsed)**: `EmrServerlessListJobRunsResponse`
- **Returns (raw)**: `ApiResult[EmrServerlessListJobRunsResponse, ListJobRunsAmazonEmrJobrunsApiErrorBody]`
- **Error**: `ListJobRunsAmazonEmrJobrunsApiErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `EmrServerlessListJobRunsResponse` | `amazon_emr/models/emr_serverless_list_job_runs_response.py` |
| `ListJobRunsAmazonEmrJobrunsApiErrorBody` | `amazon_emr/errors/list_job_runs_amazon_emr_jobruns_api_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.jobruns.start_job_run

- **Route**: `POST /virtualclusters/{virtualClusterId}/jobruns`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def start_job_run(virtual_cluster_id: str, *, body: VirtualclustersJobrunsRequest | VirtualclustersJobrunsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `virtual_cluster_id`
- **Params**: `virtual_cluster_id` — path `virtualClusterId` · `body` — JSON body
- **Returns (parsed)**: `StartJobRunResponse`
- **Returns (raw)**: `ApiResult[StartJobRunResponse, StartJobRunErrorBody]`
- **Error**: `StartJobRunErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VirtualclustersJobrunsRequest` | `amazon_emr/models/virtualclusters_jobruns_request.py` |
| `VirtualclustersJobrunsRequestDict` | `amazon_emr/models/virtualclusters_jobruns_request.py` |
| `StartJobRunResponse` | `amazon_emr/models/start_job_run_response.py` |
| `StartJobRunErrorBody` | `amazon_emr/errors/start_job_run_error.py` |
| `ResourceNotFoundException` | `amazon_emr/models/resource_not_found_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.jobruns.start_job_run_amazon_emr_jobruns_api

- **Route**: `POST /applications/{applicationId}/jobruns`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_job_run_amazon_emr_jobruns_api(application_id: str, *, body: ApplicationsJobrunsRequest | ApplicationsJobrunsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `body` — JSON body
- **Returns (parsed)**: `EmrServerlessStartJobRunResponse`
- **Returns (raw)**: `ApiResult[EmrServerlessStartJobRunResponse, StartJobRunAmazonEmrJobrunsApiErrorBody]`
- **Error**: `StartJobRunAmazonEmrJobrunsApiErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessResourceNotFoundException` [404] · `ConflictException` [409] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationsJobrunsRequest` | `amazon_emr/models/applications_jobruns_request.py` |
| `ApplicationsJobrunsRequestDict` | `amazon_emr/models/applications_jobruns_request.py` |
| `EmrServerlessStartJobRunResponse` | `amazon_emr/models/emr_serverless_start_job_run_response.py` |
| `StartJobRunAmazonEmrJobrunsApiErrorBody` | `amazon_emr/errors/start_job_run_amazon_emr_jobruns_api_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `ConflictException` | `amazon_emr/models/conflict_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

