<!-- Generated file — do not edit; regenerated with the SDK. -->

# Endpoints — operations

Accessor: `client.endpoints` · Source: `amazon_emr/apis/endpoints.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.endpoints.create_managed_endpoint

- **Route**: `POST /virtualclusters/{virtualClusterId}/endpoints`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def create_managed_endpoint(virtual_cluster_id: str, *, body: VirtualclustersEndpointsRequest | VirtualclustersEndpointsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `virtual_cluster_id`
- **Params**: `virtual_cluster_id` — path `virtualClusterId` · `body` — JSON body
- **Returns (parsed)**: `CreateManagedEndpointResponse`
- **Returns (raw)**: `ApiResult[CreateManagedEndpointResponse, CreateManagedEndpointErrorBody]`
- **Error**: `CreateManagedEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VirtualclustersEndpointsRequest` | `amazon_emr/models/virtualclusters_endpoints_request.py` |
| `VirtualclustersEndpointsRequestDict` | `amazon_emr/models/virtualclusters_endpoints_request.py` |
| `CreateManagedEndpointResponse` | `amazon_emr/models/create_managed_endpoint_response.py` |
| `CreateManagedEndpointErrorBody` | `amazon_emr/errors/create_managed_endpoint_error.py` |
| `ResourceNotFoundException` | `amazon_emr/models/resource_not_found_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.endpoints.delete_managed_endpoint

- **Route**: `DELETE /virtualclusters/{virtualClusterId}/endpoints/{id}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def delete_managed_endpoint(id_: str, virtual_cluster_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `virtual_cluster_id`
- **Params**: `id_` — path `id` · `virtual_cluster_id` — path `virtualClusterId`
- **Returns (parsed)**: `DeleteManagedEndpointResponse`
- **Returns (raw)**: `ApiResult[DeleteManagedEndpointResponse, DeleteManagedEndpointErrorBody]`
- **Error**: `DeleteManagedEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteManagedEndpointResponse` | `amazon_emr/models/delete_managed_endpoint_response.py` |
| `DeleteManagedEndpointErrorBody` | `amazon_emr/errors/delete_managed_endpoint_error.py` |
| `ValidationException` | `amazon_emr/models/validation_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.endpoints.describe_managed_endpoint

- **Route**: `GET /virtualclusters/{virtualClusterId}/endpoints/{id}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def describe_managed_endpoint(id_: str, virtual_cluster_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`, `virtual_cluster_id`
- **Params**: `id_` — path `id` · `virtual_cluster_id` — path `virtualClusterId`
- **Returns (parsed)**: `DescribeManagedEndpointResponse`
- **Returns (raw)**: `ApiResult[DescribeManagedEndpointResponse, DescribeManagedEndpointErrorBody]`
- **Error**: `DescribeManagedEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeManagedEndpointResponse` | `amazon_emr/models/describe_managed_endpoint_response.py` |
| `DescribeManagedEndpointErrorBody` | `amazon_emr/errors/describe_managed_endpoint_error.py` |
| `ResourceNotFoundException` | `amazon_emr/models/resource_not_found_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.endpoints.get_session_endpoint

- **Route**: `GET /applications/{applicationId}/sessions/{sessionId}/endpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_session_endpoint(application_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `session_id`
- **Params**: `application_id` — path `applicationId` · `session_id` — path `sessionId`
- **Returns (parsed)**: `GetSessionEndpointResponse`
- **Returns (raw)**: `ApiResult[GetSessionEndpointResponse, GetSessionEndpointErrorBody]`
- **Error**: `GetSessionEndpointErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessResourceNotFoundException` [404] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSessionEndpointResponse` | `amazon_emr/models/get_session_endpoint_response.py` |
| `GetSessionEndpointErrorBody` | `amazon_emr/errors/get_session_endpoint_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.endpoints.list_managed_endpoints

- **Route**: `GET /virtualclusters/{virtualClusterId}/endpoints`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def list_managed_endpoints(virtual_cluster_id: str, *, created_before: RFC3339DateTime | None = None, created_after: RFC3339DateTime | None = None, types: list[str] | None = None, states: list[StateListManagedEndpointsOrStr] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `virtual_cluster_id`
- **Params**: `virtual_cluster_id` — path `virtualClusterId` · `created_before` — query `createdBefore` · `created_after` — query `createdAfter` · `types` — query · `states` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken`
- **Returns (parsed)**: `ListManagedEndpointsResponse`
- **Returns (raw)**: `ApiResult[ListManagedEndpointsResponse, ListManagedEndpointsErrorBody]`
- **Error**: `ListManagedEndpointsErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StateListManagedEndpointsOrStr` | `amazon_emr/models/enums/state_list_managed_endpoints.py` |
| `ListManagedEndpointsResponse` | `amazon_emr/models/list_managed_endpoints_response.py` |
| `ListManagedEndpointsErrorBody` | `amazon_emr/errors/list_managed_endpoints_error.py` |
| `ValidationException` | `amazon_emr/models/validation_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

