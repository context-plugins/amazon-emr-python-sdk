<!-- Generated file — do not edit; regenerated with the SDK. -->

# VirtualClusters — operations

Accessor: `client.virtual_clusters` · Source: `amazon_emr/apis/virtual_clusters.py` · 5 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.virtual_clusters.create_virtual_cluster

- **Route**: `POST /virtualclusters`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def create_virtual_cluster(*, body: VirtualclustersRequest | VirtualclustersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `body` — JSON body
- **Returns (parsed)**: `CreateVirtualClusterResponse`
- **Returns (raw)**: `ApiResult[CreateVirtualClusterResponse, CreateVirtualClusterErrorBody]`
- **Error**: `CreateVirtualClusterErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [400] · `EksRequestThrottledException` [429] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VirtualclustersRequest` | `amazon_emr/models/virtualclusters_request.py` |
| `VirtualclustersRequestDict` | `amazon_emr/models/virtualclusters_request.py` |
| `CreateVirtualClusterResponse` | `amazon_emr/models/create_virtual_cluster_response.py` |
| `CreateVirtualClusterErrorBody` | `amazon_emr/errors/create_virtual_cluster_error.py` |
| `ResourceNotFoundException` | `amazon_emr/models/resource_not_found_exception.py` |
| `EksRequestThrottledException` | `amazon_emr/models/eks_request_throttled_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.virtual_clusters.delete_virtual_cluster

- **Route**: `DELETE /virtualclusters/{id}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def delete_virtual_cluster(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DeleteVirtualClusterResponse`
- **Returns (raw)**: `ApiResult[DeleteVirtualClusterResponse, DeleteVirtualClusterErrorBody]`
- **Error**: `DeleteVirtualClusterErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DeleteVirtualClusterResponse` | `amazon_emr/models/delete_virtual_cluster_response.py` |
| `DeleteVirtualClusterErrorBody` | `amazon_emr/errors/delete_virtual_cluster_error.py` |
| `ValidationException` | `amazon_emr/models/validation_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.virtual_clusters.describe_virtual_cluster

- **Route**: `GET /virtualclusters/{id}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def describe_virtual_cluster(id_: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id`
- **Returns (parsed)**: `DescribeVirtualClusterResponse`
- **Returns (raw)**: `ApiResult[DescribeVirtualClusterResponse, DescribeVirtualClusterErrorBody]`
- **Error**: `DescribeVirtualClusterErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `DescribeVirtualClusterResponse` | `amazon_emr/models/describe_virtual_cluster_response.py` |
| `DescribeVirtualClusterErrorBody` | `amazon_emr/errors/describe_virtual_cluster_error.py` |
| `ResourceNotFoundException` | `amazon_emr/models/resource_not_found_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.virtual_clusters.list_virtual_clusters

- **Route**: `GET /virtualclusters`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def list_virtual_clusters(*, container_provider_id: str | None = None, container_provider_type: ContainerProviderTypeOrStr | None = None, created_after: RFC3339DateTime | None = None, created_before: RFC3339DateTime | None = None, states: list[StateListVirtualClustersOrStr] | None = None, max_results: int | None = None, next_token: str | None = None, eks_access_entry_integrated: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
- **Params**: `container_provider_id` — query `containerProviderId` · `container_provider_type` — query `containerProviderType` · `created_after` — query `createdAfter` · `created_before` — query `createdBefore` · `states` — query · `max_results` — query `maxResults` · `next_token` — query `nextToken` · `eks_access_entry_integrated` — query `eksAccessEntryIntegrated`
- **Returns (parsed)**: `ListVirtualClustersResponse`
- **Returns (raw)**: `ApiResult[ListVirtualClustersResponse, ListVirtualClustersErrorBody]`
- **Error**: `ListVirtualClustersErrorBody` — **Case A (typed)**
- **Error arms**: `ValidationException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ContainerProviderTypeOrStr` | `amazon_emr/models/enums/container_provider_type.py` |
| `StateListVirtualClustersOrStr` | `amazon_emr/models/enums/state_list_virtual_clusters.py` |
| `ListVirtualClustersResponse` | `amazon_emr/models/list_virtual_clusters_response.py` |
| `ListVirtualClustersErrorBody` | `amazon_emr/errors/list_virtual_clusters_error.py` |
| `ValidationException` | `amazon_emr/models/validation_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.virtual_clusters.update_virtual_cluster

- **Route**: `PATCH /virtualclusters/{id}`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def update_virtual_cluster(id_: str, *, body: VirtualclustersRequestUpdateVirtualCluster | VirtualclustersRequestUpdateVirtualClusterDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `id_`
- **Params**: `id_` — path `id` · `body` — JSON body
- **Returns (parsed)**: `UpdateVirtualClusterResponse`
- **Returns (raw)**: `ApiResult[UpdateVirtualClusterResponse, UpdateVirtualClusterErrorBody]`
- **Error**: `UpdateVirtualClusterErrorBody` — **Case A (typed)**
- **Error arms**: `ResourceNotFoundException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VirtualclustersRequestUpdateVirtualCluster` | `amazon_emr/models/virtualclusters_request_update_virtual_cluster.py` |
| `VirtualclustersRequestUpdateVirtualClusterDict` | `amazon_emr/models/virtualclusters_request_update_virtual_cluster.py` |
| `UpdateVirtualClusterResponse` | `amazon_emr/models/update_virtual_cluster_response.py` |
| `UpdateVirtualClusterErrorBody` | `amazon_emr/errors/update_virtual_cluster_error.py` |
| `ResourceNotFoundException` | `amazon_emr/models/resource_not_found_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

