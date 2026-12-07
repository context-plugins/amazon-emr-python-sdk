<!-- Generated file — do not edit; regenerated with the SDK. -->

# Clusters — operations

Accessor: `client.clusters` · Source: `amazon_emr/apis/clusters.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.clusters.describe_cluster

- **Route**: `POST /#DescribeCluster`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def describe_cluster(x_amz_target: XAmzTargetAmazonEmrClustersApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeClusterErrorBody]`
- **Error**: `DescribeClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEmrClustersApiOrStr` | `amazon_emr/models/enums/x_amz_target_amazon_emr_clusters_api.py` |
| `DescribeClusterErrorBody` | `amazon_emr/errors/describe_cluster_error.py` |

### client.clusters.list_clusters

- **Route**: `POST /#ListClusters`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def list_clusters(x_amz_target: XAmzTargetListClustersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListClustersErrorBody]`
- **Error**: `ListClustersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListClustersOrStr` | `amazon_emr/models/enums/x_amz_target_list_clusters.py` |
| `ListClustersErrorBody` | `amazon_emr/errors/list_clusters_error.py` |

### client.clusters.modify_cluster

- **Route**: `POST /#ModifyCluster`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def modify_cluster(x_amz_target: XAmzTargetModifyClusterOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ModifyClusterErrorBody]`
- **Error**: `ModifyClusterErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetModifyClusterOrStr` | `amazon_emr/models/enums/x_amz_target_modify_cluster.py` |
| `ModifyClusterErrorBody` | `amazon_emr/errors/modify_cluster_error.py` |

### client.clusters.run_job_flow

- **Route**: `POST /#RunJobFlow`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def run_job_flow(x_amz_target: XAmzTargetRunJobFlowOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RunJobFlowErrorBody]`
- **Error**: `RunJobFlowErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRunJobFlowOrStr` | `amazon_emr/models/enums/x_amz_target_run_job_flow.py` |
| `RunJobFlowErrorBody` | `amazon_emr/errors/run_job_flow_error.py` |

