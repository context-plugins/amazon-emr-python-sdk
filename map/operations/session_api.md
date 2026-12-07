<!-- Generated file — do not edit; regenerated with the SDK. -->

# SessionApi — operations

Accessor: `client.session_api` · Source: `amazon_emr/apis/session_api.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.session_api.get_session

- **Route**: `POST /#GetSession`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def get_session(x_amz_target: XAmzTargetAmazonEmrSessionApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSessionErrorBody]`
- **Error**: `GetSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEmrSessionApiOrStr` | `amazon_emr/models/enums/x_amz_target_amazon_emr_session_api.py` |
| `GetSessionErrorBody` | `amazon_emr/errors/get_session_error.py` |

### client.session_api.get_session_amazon_emr_session_api

- **Route**: `GET /applications/{applicationId}/sessions/{sessionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_session_amazon_emr_session_api(application_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `session_id`
- **Params**: `application_id` — path `applicationId` · `session_id` — path `sessionId`
- **Returns (parsed)**: `GetSessionResponse`
- **Returns (raw)**: `ApiResult[GetSessionResponse, GetSessionAmazonEmrSessionApiErrorBody]`
- **Error**: `GetSessionAmazonEmrSessionApiErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessResourceNotFoundException` [404] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSessionResponse` | `amazon_emr/models/get_session_response.py` |
| `GetSessionAmazonEmrSessionApiErrorBody` | `amazon_emr/errors/get_session_amazon_emr_session_api_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.session_api.list_sessions

- **Route**: `POST /#ListSessions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def list_sessions(x_amz_target: XAmzTargetListSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSessionsErrorBody]`
- **Error**: `ListSessionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSessionsOrStr` | `amazon_emr/models/enums/x_amz_target_list_sessions.py` |
| `ListSessionsErrorBody` | `amazon_emr/errors/list_sessions_error.py` |

### client.session_api.list_sessions_amazon_emr_session_api

- **Route**: `GET /applications/{applicationId}/sessions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_sessions_amazon_emr_session_api(application_id: str, *, next_token: str | None = None, max_results: int | None = None, states: list[str] | None = None, created_at_after: RFC3339DateTime | None = None, created_at_before: RFC3339DateTime | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `next_token` — query `nextToken` · `max_results` — query `maxResults` · `states` — query · `created_at_after` — query `createdAtAfter` · `created_at_before` — query `createdAtBefore`
- **Returns (parsed)**: `ListSessionsResponse`
- **Returns (raw)**: `ApiResult[ListSessionsResponse, ListSessionsAmazonEmrSessionApiErrorBody]`
- **Error**: `ListSessionsAmazonEmrSessionApiErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessResourceNotFoundException` [404] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListSessionsResponse` | `amazon_emr/models/list_sessions_response.py` |
| `ListSessionsAmazonEmrSessionApiErrorBody` | `amazon_emr/errors/list_sessions_amazon_emr_session_api_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.session_api.start_session

- **Route**: `POST /#StartSession`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def start_session(x_amz_target: XAmzTargetStartSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, StartSessionErrorBody]`
- **Error**: `StartSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetStartSessionOrStr` | `amazon_emr/models/enums/x_amz_target_start_session.py` |
| `StartSessionErrorBody` | `amazon_emr/errors/start_session_error.py` |

### client.session_api.start_session_amazon_emr_session_api

- **Route**: `POST /applications/{applicationId}/sessions`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_session_amazon_emr_session_api(application_id: str, *, body: ApplicationsSessionsRequest | ApplicationsSessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId` · `body` — JSON body
- **Returns (parsed)**: `StartSessionResponse`
- **Returns (raw)**: `ApiResult[StartSessionResponse, StartSessionAmazonEmrSessionApiErrorBody]`
- **Error**: `StartSessionAmazonEmrSessionApiErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `ServiceQuotaExceededException` [402] · `EmrServerlessResourceNotFoundException` [404] · `ConflictException` [409] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ApplicationsSessionsRequest` | `amazon_emr/models/applications_sessions_request.py` |
| `ApplicationsSessionsRequestDict` | `amazon_emr/models/applications_sessions_request.py` |
| `StartSessionResponse` | `amazon_emr/models/start_session_response.py` |
| `StartSessionAmazonEmrSessionApiErrorBody` | `amazon_emr/errors/start_session_amazon_emr_session_api_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_emr/models/service_quota_exceeded_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `ConflictException` | `amazon_emr/models/conflict_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.session_api.terminate_session2

- **Route**: `DELETE /applications/{applicationId}/sessions/{sessionId}`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def terminate_session2(application_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `session_id`
- **Params**: `application_id` — path `applicationId` · `session_id` — path `sessionId`
- **Returns (parsed)**: `TerminateSessionResponse`
- **Returns (raw)**: `ApiResult[TerminateSessionResponse, TerminateSession2ErrorBody]`
- **Error**: `TerminateSession2ErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessResourceNotFoundException` [404] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `TerminateSessionResponse` | `amazon_emr/models/terminate_session_response.py` |
| `TerminateSession2ErrorBody` | `amazon_emr/errors/terminate_session2_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

