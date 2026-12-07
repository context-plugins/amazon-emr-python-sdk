<!-- Generated file — do not edit; regenerated with the SDK. -->

# JobTemplates — operations

Accessor: `client.job_templates` · Source: `amazon_emr/apis/job_templates.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.job_templates.create_job_template

- **Route**: `POST /jobtemplates`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def create_job_template(*, body: JobtemplatesRequest | JobtemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateJobTemplateResponse`
- **Returns (raw)**: `ApiResult[CreateJobTemplateResponse, CreateJobTemplateErrorBody]`
- **Error**: `CreateJobTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `JobtemplatesRequest` | `amazon_emr/models/jobtemplates_request.py` |
| `JobtemplatesRequestDict` | `amazon_emr/models/jobtemplates_request.py` |
| `CreateJobTemplateResponse` | `amazon_emr/models/create_job_template_response.py` |
| `CreateJobTemplateErrorBody` | `amazon_emr/errors/create_job_template_error.py` |
| `ResourceNotFoundException` | `amazon_emr/models/resource_not_found_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.job_templates.delete_job_template

- **Route**: `DELETE /jobtemplates/{id}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def delete_job_template(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DeleteJobTemplateResponse`
- **Returns (raw)**: `ApiResult[DeleteJobTemplateResponse, DeleteJobTemplateErrorBody]`
- **Error**: `DeleteJobTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteJobTemplateResponse` | `amazon_emr/models/delete_job_template_response.py` |
| `DeleteJobTemplateErrorBody` | `amazon_emr/errors/delete_job_template_error.py` |
| `ValidationException` | `amazon_emr/models/validation_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.job_templates.describe_job_template

- **Route**: `GET /jobtemplates/{id}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def describe_job_template(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DescribeJobTemplateResponse`
- **Returns (raw)**: `ApiResult[DescribeJobTemplateResponse, DescribeJobTemplateErrorBody]`
- **Error**: `DescribeJobTemplateErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeJobTemplateResponse` | `amazon_emr/models/describe_job_template_response.py` |
| `DescribeJobTemplateErrorBody` | `amazon_emr/errors/describe_job_template_error.py` |
| `ResourceNotFoundException` | `amazon_emr/models/resource_not_found_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.job_templates.list_job_templates

- **Route**: `GET /jobtemplates`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def list_job_templates(*, created_after: RFC3339DateTime | None = None, created_before: RFC3339DateTime | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `created_after` — query `createdAfter` · `created_before` — query `createdBefore` · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListJobTemplatesResponse`
- **Returns (raw)**: `ApiResult[ListJobTemplatesResponse, ListJobTemplatesErrorBody]`
- **Error**: `ListJobTemplatesErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListJobTemplatesResponse` | `amazon_emr/models/list_job_templates_response.py` |
| `ListJobTemplatesErrorBody` | `amazon_emr/errors/list_job_templates_error.py` |
| `ValidationException` | `amazon_emr/models/validation_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

