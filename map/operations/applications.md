<!-- Generated file — do not edit; regenerated with the SDK. -->

# Applications — operations

Accessor: `client.applications` · Source: `amazon_emr/apis/applications.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.applications.create_application

- **Route**: `POST /applications`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_application(*, body: ApplicationsRequest | ApplicationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateApplicationResponse`
- **Returns (raw)**: `ApiResult[CreateApplicationResponse, CreateApplicationErrorBody]`
- **Error**: `CreateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessResourceNotFoundException` [404] · `ConflictException` [409] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationsRequest` | `amazon_emr/models/applications_request.py` |
| `ApplicationsRequestDict` | `amazon_emr/models/applications_request.py` |
| `CreateApplicationResponse` | `amazon_emr/models/create_application_response.py` |
| `CreateApplicationErrorBody` | `amazon_emr/errors/create_application_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `ConflictException` | `amazon_emr/models/conflict_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.applications.delete_application

- **Route**: `DELETE /applications/{applicationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_application(application_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], DeleteApplicationErrorBody]`
- **Error**: `DeleteApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessResourceNotFoundException` [404] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteApplicationErrorBody` | `amazon_emr/errors/delete_application_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.applications.get_application

- **Route**: `GET /applications/{applicationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_application(application_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId`
- **Returns (parsed)**: `GetApplicationResponse`
- **Returns (raw)**: `ApiResult[GetApplicationResponse, GetApplicationErrorBody]`
- **Error**: `GetApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessResourceNotFoundException` [404] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetApplicationResponse` | `amazon_emr/models/get_application_response.py` |
| `GetApplicationErrorBody` | `amazon_emr/errors/get_application_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.applications.list_applications

- **Route**: `GET /applications`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_applications(*, next_token: str | None = None, max_results: int | None = None, states: list[str] | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `next_token` — query `nextToken` · `max_results` — query `maxResults` · `states` — query
- **Returns (parsed)**: `ListApplicationsResponse`
- **Returns (raw)**: `ApiResult[ListApplicationsResponse, ListApplicationsErrorBody]`
- **Error**: `ListApplicationsErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListApplicationsResponse` | `amazon_emr/models/list_applications_response.py` |
| `ListApplicationsErrorBody` | `amazon_emr/errors/list_applications_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.applications.update_application

- **Route**: `PATCH /applications/{applicationId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_application(application_id: str, *, body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `body` — JSON body
- **Returns (parsed)**: `UpdateApplicationResponse`
- **Returns (raw)**: `ApiResult[UpdateApplicationResponse, UpdateApplicationErrorBody]`
- **Error**: `UpdateApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessResourceNotFoundException` [404] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationsRequestUpdateApplication` | `amazon_emr/models/applications_request_update_application.py` |
| `ApplicationsRequestUpdateApplicationDict` | `amazon_emr/models/applications_request_update_application.py` |
| `UpdateApplicationResponse` | `amazon_emr/models/update_application_response.py` |
| `UpdateApplicationErrorBody` | `amazon_emr/errors/update_application_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

