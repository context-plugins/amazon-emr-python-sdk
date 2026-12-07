# Reference

**Parsed** endpoints return the typed payload and raise `ApiError` on a documented non-2xx. For the raw endpoints, see [Raw API Reference](raw-api-reference.md).

> Source: [AmazonEmrClient](amazon_emr/client.py)

## Applications

> Source: [Applications](amazon_emr/apis/applications.py)

<details>
<summary><code>def create_application(*, body: ApplicationsRequest | ApplicationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateApplicationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.create_application()
    # TODO: Handle 'response' of type CreateApplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.create_application()
    # TODO: Handle 'response' of type CreateApplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[ApplicationsRequest](amazon_emr/models/applications_request.py) \| [ApplicationsRequestDict](amazon_emr/models/applications_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateApplicationResponse](amazon_emr/models/create_application_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[CreateApplicationErrorBody](amazon_emr/errors/create_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_emr/models/conflict_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_application(application_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an application. An application has to be in a stopped or created state in order to be deleted.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.delete_application("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.delete_application("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application that will be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DeleteApplicationErrorBody](amazon_emr/errors/delete_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_application(application_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetApplicationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays detailed information about a specified application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.get_application("some example string")
    # TODO: Handle 'response' of type GetApplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.get_application("some example string")
    # TODO: Handle 'response' of type GetApplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application that will be described. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetApplicationResponse](amazon_emr/models/get_application_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[GetApplicationErrorBody](amazon_emr/errors/get_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_applications(*, next_token: str | None = None, max_results: int | None = None, states: list[str] | None = None, request_options: RequestOptionsOrDict | None = None) -> ListApplicationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists applications based on a set of parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.list_applications()
    # TODO: Handle 'response' of type ListApplicationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationsErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.list_applications()
    # TODO: Handle 'response' of type ListApplicationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListApplicationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of application results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of applications that can be listed.<br>**Default**: <code>None</code> |
| <code>states</code> | <code>list&#91;str&#93; \| None</code> | An optional filter for application states. Note that if this filter contains multiple states, the resulting list will be grouped by the state.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListApplicationsResponse](amazon_emr/models/list_applications_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListApplicationsErrorBody](amazon_emr/errors/list_applications_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_application(application_id: str, *, body: ApplicationsRequestUpdateApplication | ApplicationsRequestUpdateApplicationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateApplicationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a specified application. An application has to be in a stopped or created state in order to be updated.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.applications.update_application("some example string")
    # TODO: Handle 'response' of type UpdateApplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.applications.update_application("some example string")
    # TODO: Handle 'response' of type UpdateApplicationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application to update. |
| <code>body</code> | <code>[ApplicationsRequestUpdateApplication](amazon_emr/models/applications_request_update_application.py) \| [ApplicationsRequestUpdateApplicationDict](amazon_emr/models/applications_request_update_application.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateApplicationResponse](amazon_emr/models/update_application_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[UpdateApplicationErrorBody](amazon_emr/errors/update_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AutoTerminationPolicyApi

> Source: [AutoTerminationPolicyApi](amazon_emr/apis/auto_termination_policy_api.py)

<details>
<summary><code>def get_auto_termination_policy(x_amz_target: XAmzTargetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the auto-termination policy for an Amazon EMR cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.auto_termination_policy_api.get_auto_termination_policy(
        XAmzTarget.ELASTIC_MAP_REDUCE_GET_AUTO_TERMINATION_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.auto_termination_policy_api.get_auto_termination_policy(
        XAmzTarget.ELASTIC_MAP_REDUCE_GET_AUTO_TERMINATION_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetOrStr](amazon_emr/models/enums/x_amz_target.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[RawError](amazon_emr/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_auto_termination_policy(x_amz_target: XAmzTargetPutAutoTerminationPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Auto-termination is supported in Amazon EMR releases 5.30.0 and 6.1.0 and later. For more information, see Using an auto-termination policy. Creates or updates an auto-termination policy for an Amazon EMR cluster. An auto-termination policy defines the amount of idle time in seconds after which a cluster automatically terminates. For alternative cluster termination options, see Control cluster termination.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.auto_termination_policy_api.put_auto_termination_policy(
        XAmzTargetPutAutoTerminationPolicy.ELASTIC_MAP_REDUCE_PUT_AUTO_TERMINATION_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.auto_termination_policy_api.put_auto_termination_policy(
        XAmzTargetPutAutoTerminationPolicy.ELASTIC_MAP_REDUCE_PUT_AUTO_TERMINATION_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutAutoTerminationPolicyOrStr](amazon_emr/models/enums/x_amz_target_put_auto_termination_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[RawError](amazon_emr/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_auto_termination_policy(x_amz_target: XAmzTargetRemoveAutoTerminationPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes an auto-termination policy from an Amazon EMR cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.auto_termination_policy_api.remove_auto_termination_policy(
        XAmzTargetRemoveAutoTerminationPolicy.ELASTIC_MAP_REDUCE_REMOVE_AUTO_TERMINATION_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.auto_termination_policy_api.remove_auto_termination_policy(
        XAmzTargetRemoveAutoTerminationPolicy.ELASTIC_MAP_REDUCE_REMOVE_AUTO_TERMINATION_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveAutoTerminationPolicyOrStr](amazon_emr/models/enums/x_amz_target_remove_auto_termination_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[RawError](amazon_emr/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## Clusters

> Source: [Clusters](amazon_emr/apis/clusters.py)

<details>
<summary><code>def describe_cluster(x_amz_target: XAmzTargetAmazonEmrClustersApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides cluster-level details including status, hardware and software configuration, VPC settings, and so on.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.clusters.describe_cluster(XAmzTargetAmazonEmrClustersApi.ELASTIC_MAP_REDUCE_DESCRIBE_CLUSTER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeClusterErrorBody
```

**Async**

```python
try:
    await async_client.clusters.describe_cluster(XAmzTargetAmazonEmrClustersApi.ELASTIC_MAP_REDUCE_DESCRIBE_CLUSTER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEmrClustersApiOrStr](amazon_emr/models/enums/x_amz_target_amazon_emr_clusters_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DescribeClusterErrorBody](amazon_emr/errors/describe_cluster_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_clusters(x_amz_target: XAmzTargetListClustersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the status of all clusters visible to this Amazon Web Services account. Allows you to filter the list of clusters based on certain criteria; for example, filtering by cluster creation date and time or by status. This call returns a maximum of 50 clusters in unsorted order per call, but returns a marker to track the paging of the cluster list across multiple ListClusters calls.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.clusters.list_clusters(XAmzTargetListClusters.ELASTIC_MAP_REDUCE_LIST_CLUSTERS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClustersErrorBody
```

**Async**

```python
try:
    await async_client.clusters.list_clusters(XAmzTargetListClusters.ELASTIC_MAP_REDUCE_LIST_CLUSTERS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListClustersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListClustersOrStr](amazon_emr/models/enums/x_amz_target_list_clusters.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListClustersErrorBody](amazon_emr/errors/list_clusters_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_cluster(x_amz_target: XAmzTargetModifyClusterOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the number of steps that can be executed concurrently for the cluster specified using ClusterID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.clusters.modify_cluster(XAmzTargetModifyCluster.ELASTIC_MAP_REDUCE_MODIFY_CLUSTER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyClusterErrorBody
```

**Async**

```python
try:
    await async_client.clusters.modify_cluster(XAmzTargetModifyCluster.ELASTIC_MAP_REDUCE_MODIFY_CLUSTER)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyClusterOrStr](amazon_emr/models/enums/x_amz_target_modify_cluster.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ModifyClusterErrorBody](amazon_emr/errors/modify_cluster_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def run_job_flow(x_amz_target: XAmzTargetRunJobFlowOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

RunJobFlow creates and starts running a new cluster (job flow). The cluster runs the steps specified. After the steps complete, the cluster stops and the HDFS partition is lost. To prevent loss of data, configure the last step of the job flow to store results in Amazon S3. If the JobFlowInstancesConfig KeepJobFlowAliveWhenNoSteps parameter is set to TRUE, the cluster transitions to the WAITING state rather than shutting down after the steps have completed. For additional protection, you can set the JobFlowInstancesConfig TerminationProtected parameter to TRUE to lock the cluster and prevent it from being terminated by API call, user intervention, or in the event of a job flow error. A maximum of 256 steps are allowed in each job flow. If your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to process your data. You can bypass the 256-step limitation in various ways, including using the SSH shell to connect to the master node and submitting queries directly to the software running on the master node, such as Hive and Hadoop. For long-running clusters, we recommend that you periodically store your results. The instance fleets co

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.clusters.run_job_flow(XAmzTargetRunJobFlow.ELASTIC_MAP_REDUCE_RUN_JOB_FLOW)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RunJobFlowErrorBody
```

**Async**

```python
try:
    await async_client.clusters.run_job_flow(XAmzTargetRunJobFlow.ELASTIC_MAP_REDUCE_RUN_JOB_FLOW)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RunJobFlowErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRunJobFlowOrStr](amazon_emr/models/enums/x_amz_target_run_job_flow.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[RunJobFlowErrorBody](amazon_emr/errors/run_job_flow_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Endpoints

> Source: [Endpoints](amazon_emr/apis/endpoints.py)

<details>
<summary><code>def create_managed_endpoint(virtual_cluster_id: str, *, body: VirtualclustersEndpointsRequest | VirtualclustersEndpointsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateManagedEndpointResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a managed endpoint. A managed endpoint is a gateway that connects Amazon EMR Studio to Amazon EMR on EKS so that Amazon EMR Studio can communicate with your virtual cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.endpoints.create_managed_endpoint("some example string")
    # TODO: Handle 'response' of type CreateManagedEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateManagedEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.endpoints.create_managed_endpoint("some example string")
    # TODO: Handle 'response' of type CreateManagedEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateManagedEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>virtual_cluster_id</code> | <code>str</code> | The ID of the virtual cluster for which a managed endpoint is created. |
| <code>body</code> | <code>[VirtualclustersEndpointsRequest](amazon_emr/models/virtualclusters_endpoints_request.py) \| [VirtualclustersEndpointsRequestDict](amazon_emr/models/virtualclusters_endpoints_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateManagedEndpointResponse](amazon_emr/models/create_managed_endpoint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[CreateManagedEndpointErrorBody](amazon_emr/errors/create_managed_endpoint_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ResourceNotFoundException](amazon_emr/models/resource_not_found_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_managed_endpoint(id_: str, virtual_cluster_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteManagedEndpointResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a managed endpoint. A managed endpoint is a gateway that connects Amazon EMR Studio to Amazon EMR on EKS so that Amazon EMR Studio can communicate with your virtual cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.endpoints.delete_managed_endpoint("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteManagedEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteManagedEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.endpoints.delete_managed_endpoint("some example string", "some example string")
    # TODO: Handle 'response' of type DeleteManagedEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteManagedEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the managed endpoint. |
| <code>virtual_cluster_id</code> | <code>str</code> | The ID of the endpoint's virtual cluster. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteManagedEndpointResponse](amazon_emr/models/delete_managed_endpoint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DeleteManagedEndpointErrorBody](amazon_emr/errors/delete_managed_endpoint_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_emr/models/validation_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_managed_endpoint(id_: str, virtual_cluster_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeManagedEndpointResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays detailed information about a managed endpoint. A managed endpoint is a gateway that connects Amazon EMR Studio to Amazon EMR on EKS so that Amazon EMR Studio can communicate with your virtual cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.endpoints.describe_managed_endpoint("some example string", "some example string")
    # TODO: Handle 'response' of type DescribeManagedEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeManagedEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.endpoints.describe_managed_endpoint("some example string", "some example string")
    # TODO: Handle 'response' of type DescribeManagedEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeManagedEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | This output displays ID of the managed endpoint. |
| <code>virtual_cluster_id</code> | <code>str</code> | The ID of the endpoint's virtual cluster. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeManagedEndpointResponse](amazon_emr/models/describe_managed_endpoint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DescribeManagedEndpointErrorBody](amazon_emr/errors/describe_managed_endpoint_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ResourceNotFoundException](amazon_emr/models/resource_not_found_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_session_endpoint(application_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetSessionEndpointResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the session endpoint URL and a time-limited authentication token for the specified session. Use the endpoint and token to connect a client to the session. Call this operation again when the authentication token expires to obtain a new token.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.endpoints.get_session_endpoint("some example string", "some example string")
    # TODO: Handle 'response' of type GetSessionEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionEndpointErrorBody
```

**Async**

```python
try:
    response = await async_client.endpoints.get_session_endpoint("some example string", "some example string")
    # TODO: Handle 'response' of type GetSessionEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionEndpointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application that the session belongs to. |
| <code>session_id</code> | <code>str</code> | The ID of the session. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetSessionEndpointResponse](amazon_emr/models/get_session_endpoint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[GetSessionEndpointErrorBody](amazon_emr/errors/get_session_endpoint_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_managed_endpoints(virtual_cluster_id: str, *, created_before: RFC3339DateTime | None = None, created_after: RFC3339DateTime | None = None, types: list[str] | None = None, states: list[StateListManagedEndpointsOrStr] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListManagedEndpointsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists managed endpoints based on a set of parameters. A managed endpoint is a gateway that connects Amazon EMR Studio to Amazon EMR on EKS so that Amazon EMR Studio can communicate with your virtual cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.endpoints.list_managed_endpoints("some example string")
    # TODO: Handle 'response' of type ListManagedEndpointsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListManagedEndpointsErrorBody
```

**Async**

```python
try:
    response = await async_client.endpoints.list_managed_endpoints("some example string")
    # TODO: Handle 'response' of type ListManagedEndpointsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListManagedEndpointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>virtual_cluster_id</code> | <code>str</code> | The ID of the virtual cluster. |
| <code>created_before</code> | <code>RFC3339DateTime \| None</code> | The date and time before which the endpoints are created.<br>**Default**: <code>None</code> |
| <code>created_after</code> | <code>RFC3339DateTime \| None</code> | The date and time after which the endpoints are created.<br>**Default**: <code>None</code> |
| <code>types</code> | <code>list&#91;str&#93; \| None</code> | The types of the managed endpoints.<br>**Default**: <code>None</code> |
| <code>states</code> | <code>list&#91;[StateListManagedEndpointsOrStr](amazon_emr/models/enums/state_list_managed_endpoints.py)&#93; \| None</code> | The states of the managed endpoints.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of managed endpoints that can be listed.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of managed endpoints to return.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListManagedEndpointsResponse](amazon_emr/models/list_managed_endpoints_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListManagedEndpointsErrorBody](amazon_emr/errors/list_managed_endpoints_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_emr/models/validation_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## InstanceFleetApi

> Source: [InstanceFleetApi](amazon_emr/apis/instance_fleet_api.py)

<details>
<summary><code>def add_instance_fleet(x_amz_target: XAmzTargetAmazonEmrInstanceFleetApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds an instance fleet to a running cluster. The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.instance_fleet_api.add_instance_fleet(
        XAmzTargetAmazonEmrInstanceFleetApi.ELASTIC_MAP_REDUCE_ADD_INSTANCE_FLEET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddInstanceFleetErrorBody
```

**Async**

```python
try:
    await async_client.instance_fleet_api.add_instance_fleet(
        XAmzTargetAmazonEmrInstanceFleetApi.ELASTIC_MAP_REDUCE_ADD_INSTANCE_FLEET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddInstanceFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEmrInstanceFleetApiOrStr](amazon_emr/models/enums/x_amz_target_amazon_emr_instance_fleet_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[AddInstanceFleetErrorBody](amazon_emr/errors/add_instance_fleet_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_instance_fleets(x_amz_target: XAmzTargetListInstanceFleetsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all available details about the instance fleets in a cluster. The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.instance_fleet_api.list_instance_fleets(XAmzTargetListInstanceFleets.ELASTIC_MAP_REDUCE_LIST_INSTANCE_FLEETS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstanceFleetsErrorBody
```

**Async**

```python
try:
    await async_client.instance_fleet_api.list_instance_fleets(
        XAmzTargetListInstanceFleets.ELASTIC_MAP_REDUCE_LIST_INSTANCE_FLEETS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstanceFleetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListInstanceFleetsOrStr](amazon_emr/models/enums/x_amz_target_list_instance_fleets.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListInstanceFleetsErrorBody](amazon_emr/errors/list_instance_fleets_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_instance_fleet(x_amz_target: XAmzTargetModifyInstanceFleetOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Modifies the target On-Demand and target Spot capacities for the instance fleet with the specified InstanceFleetID within the cluster specified using ClusterID. The call either succeeds or fails atomically. The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.instance_fleet_api.modify_instance_fleet(
        XAmzTargetModifyInstanceFleet.ELASTIC_MAP_REDUCE_MODIFY_INSTANCE_FLEET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyInstanceFleetErrorBody
```

**Async**

```python
try:
    await async_client.instance_fleet_api.modify_instance_fleet(
        XAmzTargetModifyInstanceFleet.ELASTIC_MAP_REDUCE_MODIFY_INSTANCE_FLEET
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyInstanceFleetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyInstanceFleetOrStr](amazon_emr/models/enums/x_amz_target_modify_instance_fleet.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ModifyInstanceFleetErrorBody](amazon_emr/errors/modify_instance_fleet_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## InstanceGroupApi

> Source: [InstanceGroupApi](amazon_emr/apis/instance_group_api.py)

<details>
<summary><code>def add_instance_groups(x_amz_target: XAmzTargetAmazonEmrInstanceGroupApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds one or more instance groups to a running cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.instance_group_api.add_instance_groups(
        XAmzTargetAmazonEmrInstanceGroupApi.ELASTIC_MAP_REDUCE_ADD_INSTANCE_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddInstanceGroupsErrorBody
```

**Async**

```python
try:
    await async_client.instance_group_api.add_instance_groups(
        XAmzTargetAmazonEmrInstanceGroupApi.ELASTIC_MAP_REDUCE_ADD_INSTANCE_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddInstanceGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEmrInstanceGroupApiOrStr](amazon_emr/models/enums/x_amz_target_amazon_emr_instance_group_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[AddInstanceGroupsErrorBody](amazon_emr/errors/add_instance_groups_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_instance_groups(x_amz_target: XAmzTargetListInstanceGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides all available details about the instance groups in a cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.instance_group_api.list_instance_groups(XAmzTargetListInstanceGroups.ELASTIC_MAP_REDUCE_LIST_INSTANCE_GROUPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstanceGroupsErrorBody
```

**Async**

```python
try:
    await async_client.instance_group_api.list_instance_groups(
        XAmzTargetListInstanceGroups.ELASTIC_MAP_REDUCE_LIST_INSTANCE_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstanceGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListInstanceGroupsOrStr](amazon_emr/models/enums/x_amz_target_list_instance_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListInstanceGroupsErrorBody](amazon_emr/errors/list_instance_groups_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def modify_instance_groups(x_amz_target: XAmzTargetModifyInstanceGroupsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

ModifyInstanceGroups modifies the number of nodes and configuration settings of an instance group. The input parameters include the new target instance count for the group and the instance group ID. The call will either succeed or fail atomically.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.instance_group_api.modify_instance_groups(
        XAmzTargetModifyInstanceGroups.ELASTIC_MAP_REDUCE_MODIFY_INSTANCE_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyInstanceGroupsErrorBody
```

**Async**

```python
try:
    await async_client.instance_group_api.modify_instance_groups(
        XAmzTargetModifyInstanceGroups.ELASTIC_MAP_REDUCE_MODIFY_INSTANCE_GROUPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ModifyInstanceGroupsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetModifyInstanceGroupsOrStr](amazon_emr/models/enums/x_amz_target_modify_instance_groups.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ModifyInstanceGroupsErrorBody](amazon_emr/errors/modify_instance_groups_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## JobTemplates

> Source: [JobTemplates](amazon_emr/apis/job_templates.py)

<details>
<summary><code>def create_job_template(*, body: JobtemplatesRequest | JobtemplatesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateJobTemplateResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a job template. Job template stores values of StartJobRun API request in a template and can be used to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values, enforcing certain values in StartJobRun API request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.job_templates.create_job_template()
    # TODO: Handle 'response' of type CreateJobTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateJobTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.job_templates.create_job_template()
    # TODO: Handle 'response' of type CreateJobTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateJobTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[JobtemplatesRequest](amazon_emr/models/jobtemplates_request.py) \| [JobtemplatesRequestDict](amazon_emr/models/jobtemplates_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateJobTemplateResponse](amazon_emr/models/create_job_template_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[CreateJobTemplateErrorBody](amazon_emr/errors/create_job_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ResourceNotFoundException](amazon_emr/models/resource_not_found_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_job_template(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteJobTemplateResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a job template. Job template stores values of StartJobRun API request in a template and can be used to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values, enforcing certain values in StartJobRun API request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.job_templates.delete_job_template("some example string")
    # TODO: Handle 'response' of type DeleteJobTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteJobTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.job_templates.delete_job_template("some example string")
    # TODO: Handle 'response' of type DeleteJobTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteJobTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the job template that will be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteJobTemplateResponse](amazon_emr/models/delete_job_template_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DeleteJobTemplateErrorBody](amazon_emr/errors/delete_job_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_emr/models/validation_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_job_template(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeJobTemplateResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays detailed information about a specified job template. Job template stores values of StartJobRun API request in a template and can be used to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values, enforcing certain values in StartJobRun API request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.job_templates.describe_job_template("some example string")
    # TODO: Handle 'response' of type DescribeJobTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeJobTemplateErrorBody
```

**Async**

```python
try:
    response = await async_client.job_templates.describe_job_template("some example string")
    # TODO: Handle 'response' of type DescribeJobTemplateResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeJobTemplateErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the job template that will be described. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeJobTemplateResponse](amazon_emr/models/describe_job_template_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DescribeJobTemplateErrorBody](amazon_emr/errors/describe_job_template_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ResourceNotFoundException](amazon_emr/models/resource_not_found_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_job_templates(*, created_after: RFC3339DateTime | None = None, created_before: RFC3339DateTime | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListJobTemplatesResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists job templates based on a set of parameters. Job template stores values of StartJobRun API request in a template and can be used to start a job run. Job template allows two use cases: avoid repeating recurring StartJobRun API request values, enforcing certain values in StartJobRun API request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.job_templates.list_job_templates()
    # TODO: Handle 'response' of type ListJobTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobTemplatesErrorBody
```

**Async**

```python
try:
    response = await async_client.job_templates.list_job_templates()
    # TODO: Handle 'response' of type ListJobTemplatesResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobTemplatesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>created_after</code> | <code>RFC3339DateTime \| None</code> | The date and time after which the job templates were created.<br>**Default**: <code>None</code> |
| <code>created_before</code> | <code>RFC3339DateTime \| None</code> | The date and time before which the job templates were created.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of job templates that can be listed.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of job templates to return.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListJobTemplatesResponse](amazon_emr/models/list_job_templates_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListJobTemplatesErrorBody](amazon_emr/errors/list_job_templates_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_emr/models/validation_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Jobruns

> Source: [Jobruns](amazon_emr/apis/jobruns.py)

<details>
<summary><code>def cancel_job_run(id_: str, virtual_cluster_id: str, *, request_options: RequestOptionsOrDict | None = None) -> CancelJobRunResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a job run. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that you submit to Amazon EMR on EKS.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobruns.cancel_job_run("some example string", "some example string")
    # TODO: Handle 'response' of type CancelJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelJobRunErrorBody
```

**Async**

```python
try:
    response = await async_client.jobruns.cancel_job_run("some example string", "some example string")
    # TODO: Handle 'response' of type CancelJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelJobRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the job run to cancel. |
| <code>virtual_cluster_id</code> | <code>str</code> | The ID of the virtual cluster for which the job run will be canceled. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CancelJobRunResponse](amazon_emr/models/cancel_job_run_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[CancelJobRunErrorBody](amazon_emr/errors/cancel_job_run_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_emr/models/validation_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_job_run_amazon_emr_jobruns_api(application_id: str, job_run_id: str, *, shutdown_grace_period_in_seconds: int | None = None, request_options: RequestOptionsOrDict | None = None) -> EmrServerlessCancelJobRunResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a job run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobruns.cancel_job_run_amazon_emr_jobruns_api("some example string", "some example string")
    # TODO: Handle 'response' of type EmrServerlessCancelJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelJobRunAmazonEmrJobrunsApiErrorBody
```

**Async**

```python
try:
    response = await async_client.jobruns.cancel_job_run_amazon_emr_jobruns_api(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type EmrServerlessCancelJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelJobRunAmazonEmrJobrunsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application on which the job run will be canceled. |
| <code>job_run_id</code> | <code>str</code> | The ID of the job run to cancel. |
| <code>shutdown_grace_period_in_seconds</code> | <code>int \| None</code> | The duration in seconds to wait before forcefully terminating the job after cancellation is requested.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EmrServerlessCancelJobRunResponse](amazon_emr/models/emr_serverless_cancel_job_run_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[CancelJobRunAmazonEmrJobrunsApiErrorBody](amazon_emr/errors/cancel_job_run_amazon_emr_jobruns_api_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_job_run(id_: str, virtual_cluster_id: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeJobRunResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays detailed information about a job run. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that you submit to Amazon EMR on EKS.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobruns.describe_job_run("some example string", "some example string")
    # TODO: Handle 'response' of type DescribeJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeJobRunErrorBody
```

**Async**

```python
try:
    response = await async_client.jobruns.describe_job_run("some example string", "some example string")
    # TODO: Handle 'response' of type DescribeJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeJobRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the job run request. |
| <code>virtual_cluster_id</code> | <code>str</code> | The ID of the virtual cluster for which the job run is submitted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeJobRunResponse](amazon_emr/models/describe_job_run_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DescribeJobRunErrorBody](amazon_emr/errors/describe_job_run_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ResourceNotFoundException](amazon_emr/models/resource_not_found_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_job_run(application_id: str, job_run_id: str, *, attempt: int | None = None, request_options: RequestOptionsOrDict | None = None) -> GetJobRunResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays detailed information about a job run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobruns.get_job_run("some example string", "some example string")
    # TODO: Handle 'response' of type GetJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetJobRunErrorBody
```

**Async**

```python
try:
    response = await async_client.jobruns.get_job_run("some example string", "some example string")
    # TODO: Handle 'response' of type GetJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetJobRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application on which the job run is submitted. |
| <code>job_run_id</code> | <code>str</code> | The ID of the job run. |
| <code>attempt</code> | <code>int \| None</code> | An optimal parameter that indicates the amount of attempts for the job. If not specified, this value defaults to the attempt of the latest job.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetJobRunResponse](amazon_emr/models/get_job_run_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[GetJobRunErrorBody](amazon_emr/errors/get_job_run_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_job_runs(virtual_cluster_id: str, *, created_before: RFC3339DateTime | None = None, created_after: RFC3339DateTime | None = None, name: str | None = None, states: list[StateListJobRunsOrStr] | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListJobRunsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists job runs based on a set of parameters. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that you submit to Amazon EMR on EKS.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobruns.list_job_runs("some example string")
    # TODO: Handle 'response' of type ListJobRunsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobRunsErrorBody
```

**Async**

```python
try:
    response = await async_client.jobruns.list_job_runs("some example string")
    # TODO: Handle 'response' of type ListJobRunsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobRunsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>virtual_cluster_id</code> | <code>str</code> | The ID of the virtual cluster for which to list the job run. |
| <code>created_before</code> | <code>RFC3339DateTime \| None</code> | The date and time before which the job runs were submitted.<br>**Default**: <code>None</code> |
| <code>created_after</code> | <code>RFC3339DateTime \| None</code> | The date and time after which the job runs were submitted.<br>**Default**: <code>None</code> |
| <code>name</code> | <code>str \| None</code> | The name of the job run.<br>**Default**: <code>None</code> |
| <code>states</code> | <code>list&#91;[StateListJobRunsOrStr](amazon_emr/models/enums/state_list_job_runs.py)&#93; \| None</code> | The states of the job run.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of job runs that can be listed.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of job runs to return.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListJobRunsResponse](amazon_emr/models/list_job_runs_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListJobRunsErrorBody](amazon_emr/errors/list_job_runs_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_emr/models/validation_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_job_runs_amazon_emr_jobruns_api(application_id: str, *, next_token: str | None = None, max_results: int | None = None, created_at_after: RFC3339DateTime | None = None, created_at_before: RFC3339DateTime | None = None, states: list[str] | None = None, mode: str | None = None, request_options: RequestOptionsOrDict | None = None) -> EmrServerlessListJobRunsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists job runs based on a set of parameters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobruns.list_job_runs_amazon_emr_jobruns_api("some example string")
    # TODO: Handle 'response' of type EmrServerlessListJobRunsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobRunsAmazonEmrJobrunsApiErrorBody
```

**Async**

```python
try:
    response = await async_client.jobruns.list_job_runs_amazon_emr_jobruns_api("some example string")
    # TODO: Handle 'response' of type EmrServerlessListJobRunsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobRunsAmazonEmrJobrunsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application for which to list the job run. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of job run results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of job runs that can be listed.<br>**Default**: <code>None</code> |
| <code>created_at_after</code> | <code>RFC3339DateTime \| None</code> | The lower bound of the option to filter by creation date and time.<br>**Default**: <code>None</code> |
| <code>created_at_before</code> | <code>RFC3339DateTime \| None</code> | The upper bound of the option to filter by creation date and time.<br>**Default**: <code>None</code> |
| <code>states</code> | <code>list&#91;str&#93; \| None</code> | An optional filter for job run states. Note that if this filter contains multiple states, the resulting list will be grouped by the state.<br>**Default**: <code>None</code> |
| <code>mode</code> | <code>str \| None</code> | The mode of the job runs to list.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EmrServerlessListJobRunsResponse](amazon_emr/models/emr_serverless_list_job_runs_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListJobRunsAmazonEmrJobrunsApiErrorBody](amazon_emr/errors/list_job_runs_amazon_emr_jobruns_api_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_job_run(virtual_cluster_id: str, *, body: VirtualclustersJobrunsRequest | VirtualclustersJobrunsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartJobRunResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a job run. A job run is a unit of work, such as a Spark jar, PySpark script, or SparkSQL query, that you submit to Amazon EMR on EKS.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobruns.start_job_run("some example string")
    # TODO: Handle 'response' of type StartJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartJobRunErrorBody
```

**Async**

```python
try:
    response = await async_client.jobruns.start_job_run("some example string")
    # TODO: Handle 'response' of type StartJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartJobRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>virtual_cluster_id</code> | <code>str</code> | The virtual cluster ID for which the job run request is submitted. |
| <code>body</code> | <code>[VirtualclustersJobrunsRequest](amazon_emr/models/virtualclusters_jobruns_request.py) \| [VirtualclustersJobrunsRequestDict](amazon_emr/models/virtualclusters_jobruns_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartJobRunResponse](amazon_emr/models/start_job_run_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[StartJobRunErrorBody](amazon_emr/errors/start_job_run_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ResourceNotFoundException](amazon_emr/models/resource_not_found_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_job_run_amazon_emr_jobruns_api(application_id: str, *, body: ApplicationsJobrunsRequest | ApplicationsJobrunsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> EmrServerlessStartJobRunResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a job run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.jobruns.start_job_run_amazon_emr_jobruns_api("some example string")
    # TODO: Handle 'response' of type EmrServerlessStartJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartJobRunAmazonEmrJobrunsApiErrorBody
```

**Async**

```python
try:
    response = await async_client.jobruns.start_job_run_amazon_emr_jobruns_api("some example string")
    # TODO: Handle 'response' of type EmrServerlessStartJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartJobRunAmazonEmrJobrunsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application on which to run the job. |
| <code>body</code> | <code>[ApplicationsJobrunsRequest](amazon_emr/models/applications_jobruns_request.py) \| [ApplicationsJobrunsRequestDict](amazon_emr/models/applications_jobruns_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[EmrServerlessStartJobRunResponse](amazon_emr/models/emr_serverless_start_job_run_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[StartJobRunAmazonEmrJobrunsApiErrorBody](amazon_emr/errors/start_job_run_amazon_emr_jobruns_api_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_emr/models/conflict_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ManagedScalingPolicyApi

> Source: [ManagedScalingPolicyApi](amazon_emr/apis/managed_scaling_policy_api.py)

<details>
<summary><code>def get_managed_scaling_policy(x_amz_target: XAmzTargetAmazonEmrManagedScalingPolicyApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetches the attached managed scaling policy for an Amazon EMR cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.managed_scaling_policy_api.get_managed_scaling_policy(
        XAmzTargetAmazonEmrManagedScalingPolicyApi.ELASTIC_MAP_REDUCE_GET_MANAGED_SCALING_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.managed_scaling_policy_api.get_managed_scaling_policy(
        XAmzTargetAmazonEmrManagedScalingPolicyApi.ELASTIC_MAP_REDUCE_GET_MANAGED_SCALING_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEmrManagedScalingPolicyApiOrStr](amazon_emr/models/enums/x_amz_target_amazon_emr_managed_scaling_policy_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[RawError](amazon_emr/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_managed_scaling_policy(x_amz_target: XAmzTargetPutManagedScalingPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates a managed scaling policy for an Amazon EMR cluster. The managed scaling policy defines the limits for resources, such as Amazon EC2 instances that can be added or terminated from a cluster. The policy only applies to the core and task nodes. The master node cannot be scaled after initial configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.managed_scaling_policy_api.put_managed_scaling_policy(
        XAmzTargetPutManagedScalingPolicy.ELASTIC_MAP_REDUCE_PUT_MANAGED_SCALING_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.managed_scaling_policy_api.put_managed_scaling_policy(
        XAmzTargetPutManagedScalingPolicy.ELASTIC_MAP_REDUCE_PUT_MANAGED_SCALING_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutManagedScalingPolicyOrStr](amazon_emr/models/enums/x_amz_target_put_managed_scaling_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[RawError](amazon_emr/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_managed_scaling_policy(x_amz_target: XAmzTargetRemoveManagedScalingPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a managed scaling policy from a specified Amazon EMR cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.managed_scaling_policy_api.remove_managed_scaling_policy(
        XAmzTargetRemoveManagedScalingPolicy.ELASTIC_MAP_REDUCE_REMOVE_MANAGED_SCALING_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.managed_scaling_policy_api.remove_managed_scaling_policy(
        XAmzTargetRemoveManagedScalingPolicy.ELASTIC_MAP_REDUCE_REMOVE_MANAGED_SCALING_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveManagedScalingPolicyOrStr](amazon_emr/models/enums/x_amz_target_remove_managed_scaling_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[RawError](amazon_emr/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

## NotebookExecutionApi

> Source: [NotebookExecutionApi](amazon_emr/apis/notebook_execution_api.py)

<details>
<summary><code>def describe_notebook_execution(x_amz_target: XAmzTargetAmazonEmrNotebookExecutionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides details of a notebook execution.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.notebook_execution_api.describe_notebook_execution(
        XAmzTargetAmazonEmrNotebookExecutionApi.ELASTIC_MAP_REDUCE_DESCRIBE_NOTEBOOK_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeNotebookExecutionErrorBody
```

**Async**

```python
try:
    await async_client.notebook_execution_api.describe_notebook_execution(
        XAmzTargetAmazonEmrNotebookExecutionApi.ELASTIC_MAP_REDUCE_DESCRIBE_NOTEBOOK_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeNotebookExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEmrNotebookExecutionApiOrStr](amazon_emr/models/enums/x_amz_target_amazon_emr_notebook_execution_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DescribeNotebookExecutionErrorBody](amazon_emr/errors/describe_notebook_execution_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_notebook_executions(x_amz_target: XAmzTargetListNotebookExecutionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides summaries of all notebook executions. You can filter the list based on multiple criteria such as status, time range, and editor id. Returns a maximum of 50 notebook executions and a marker to track the paging of a longer notebook execution list across multiple ListNotebookExecutions calls.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.notebook_execution_api.list_notebook_executions(
        XAmzTargetListNotebookExecutions.ELASTIC_MAP_REDUCE_LIST_NOTEBOOK_EXECUTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNotebookExecutionsErrorBody
```

**Async**

```python
try:
    await async_client.notebook_execution_api.list_notebook_executions(
        XAmzTargetListNotebookExecutions.ELASTIC_MAP_REDUCE_LIST_NOTEBOOK_EXECUTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListNotebookExecutionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListNotebookExecutionsOrStr](amazon_emr/models/enums/x_amz_target_list_notebook_executions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListNotebookExecutionsErrorBody](amazon_emr/errors/list_notebook_executions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_notebook_execution(x_amz_target: XAmzTargetStartNotebookExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a notebook execution.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.notebook_execution_api.start_notebook_execution(
        XAmzTargetStartNotebookExecution.ELASTIC_MAP_REDUCE_START_NOTEBOOK_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartNotebookExecutionErrorBody
```

**Async**

```python
try:
    await async_client.notebook_execution_api.start_notebook_execution(
        XAmzTargetStartNotebookExecution.ELASTIC_MAP_REDUCE_START_NOTEBOOK_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartNotebookExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartNotebookExecutionOrStr](amazon_emr/models/enums/x_amz_target_start_notebook_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[StartNotebookExecutionErrorBody](amazon_emr/errors/start_notebook_execution_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_notebook_execution(x_amz_target: XAmzTargetStopNotebookExecutionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a notebook execution.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.notebook_execution_api.stop_notebook_execution(
        XAmzTargetStopNotebookExecution.ELASTIC_MAP_REDUCE_STOP_NOTEBOOK_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopNotebookExecutionErrorBody
```

**Async**

```python
try:
    await async_client.notebook_execution_api.stop_notebook_execution(
        XAmzTargetStopNotebookExecution.ELASTIC_MAP_REDUCE_STOP_NOTEBOOK_EXECUTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopNotebookExecutionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStopNotebookExecutionOrStr](amazon_emr/models/enums/x_amz_target_stop_notebook_execution.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[StopNotebookExecutionErrorBody](amazon_emr/errors/stop_notebook_execution_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_emr/apis/operations.py)

<details>
<summary><code>def add_job_flow_steps(x_amz_target: XAmzTargetAddJobFlowStepsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

AddJobFlowSteps adds new steps to a running cluster. A maximum of 256 steps are allowed in each job flow. If your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to process your data. You can bypass the 256-step limitation in various ways, including using SSH to connect to the master node and submitting queries directly to the software running on the master node, such as Hive and Hadoop. A step specifies the location of a JAR file stored either on the master node of the cluster or in Amazon S3. Each step is performed by the main function of the main class of the JAR file. The main class can be specified either in the manifest of the JAR or by using the MainFunction parameter of the step. Amazon EMR executes each step in the order listed. For a step to be considered complete, the main function must exit with a zero exit code and all Hadoop jobs started while the step was running must have completed and run successfully. You can only add steps to a cluster that is in one of the following states: STARTING, BOOTSTRAPPING, RUNNING, or WAITING. The string values passed into HadoopJarStep object cannot exceed a total of 10240 charact

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.add_job_flow_steps(XAmzTargetAddJobFlowSteps.ELASTIC_MAP_REDUCE_ADD_JOB_FLOW_STEPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddJobFlowStepsErrorBody
```

**Async**

```python
try:
    await async_client.operations.add_job_flow_steps(XAmzTargetAddJobFlowSteps.ELASTIC_MAP_REDUCE_ADD_JOB_FLOW_STEPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddJobFlowStepsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAddJobFlowStepsOrStr](amazon_emr/models/enums/x_amz_target_add_job_flow_steps.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[AddJobFlowStepsErrorBody](amazon_emr/errors/add_job_flow_steps_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def add_tags(x_amz_target: XAmzTargetAddTagsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds tags to an Amazon EMR resource, such as a cluster or an Amazon EMR Studio. Tags make it easier to associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation costs. For more information, see Tag Clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.add_tags(XAmzTargetAddTags.ELASTIC_MAP_REDUCE_ADD_TAGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddTagsErrorBody
```

**Async**

```python
try:
    await async_client.operations.add_tags(XAmzTargetAddTags.ELASTIC_MAP_REDUCE_ADD_TAGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAddTagsOrStr](amazon_emr/models/enums/x_amz_target_add_tags.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[AddTagsErrorBody](amazon_emr/errors/add_tags_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_persistent_app_ui(x_amz_target: XAmzTargetCreatePersistentAppUiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a persistent application user interface.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.create_persistent_app_ui(
        XAmzTargetCreatePersistentAppUi.ELASTIC_MAP_REDUCE_CREATE_PERSISTENT_APP_UI
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePersistentAppUiErrorBody
```

**Async**

```python
try:
    await async_client.operations.create_persistent_app_ui(
        XAmzTargetCreatePersistentAppUi.ELASTIC_MAP_REDUCE_CREATE_PERSISTENT_APP_UI
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreatePersistentAppUiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetCreatePersistentAppUiOrStr](amazon_emr/models/enums/x_amz_target_create_persistent_app_ui.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[CreatePersistentAppUiErrorBody](amazon_emr/errors/create_persistent_app_ui_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_job_flows(x_amz_target: XAmzTargetDescribeJobFlowsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

This API is no longer supported and will eventually be removed. We recommend you use ListClusters, DescribeCluster, ListSteps, ListInstanceGroups and ListBootstrapActions instead. DescribeJobFlows returns a list of job flows that match all of the supplied parameters. The parameters can include a list of job flow IDs, job flow states, and restrictions on job flow creation date and time. Regardless of supplied parameters, only job flows created within the last two months are returned. If no parameters are supplied, then job flows matching either of the following criteria are returned: Job flows created and completed in the last two weeks Job flows created within the last two months that are in one of the following states: RUNNING, WAITING, SHUTTING_DOWN, STARTING Amazon EMR can return a maximum of 512 job flow descriptions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.describe_job_flows(XAmzTargetDescribeJobFlows.ELASTIC_MAP_REDUCE_DESCRIBE_JOB_FLOWS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeJobFlowsErrorBody
```

**Async**

```python
try:
    await async_client.operations.describe_job_flows(XAmzTargetDescribeJobFlows.ELASTIC_MAP_REDUCE_DESCRIBE_JOB_FLOWS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeJobFlowsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeJobFlowsOrStr](amazon_emr/models/enums/x_amz_target_describe_job_flows.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DescribeJobFlowsErrorBody](amazon_emr/errors/describe_job_flows_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_persistent_app_ui(x_amz_target: XAmzTargetDescribePersistentAppUiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes a persistent application user interface.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.describe_persistent_app_ui(
        XAmzTargetDescribePersistentAppUi.ELASTIC_MAP_REDUCE_DESCRIBE_PERSISTENT_APP_UI
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePersistentAppUiErrorBody
```

**Async**

```python
try:
    await async_client.operations.describe_persistent_app_ui(
        XAmzTargetDescribePersistentAppUi.ELASTIC_MAP_REDUCE_DESCRIBE_PERSISTENT_APP_UI
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribePersistentAppUiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribePersistentAppUiOrStr](amazon_emr/models/enums/x_amz_target_describe_persistent_app_ui.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DescribePersistentAppUiErrorBody](amazon_emr/errors/describe_persistent_app_ui_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_release_label(x_amz_target: XAmzTargetDescribeReleaseLabelOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides Amazon EMR release label details, such as the releases available the Region where the API request is run, and the available applications for a specific Amazon EMR release label. Can also list Amazon EMR releases that support a specified version of Spark.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.describe_release_label(XAmzTargetDescribeReleaseLabel.ELASTIC_MAP_REDUCE_DESCRIBE_RELEASE_LABEL)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeReleaseLabelErrorBody
```

**Async**

```python
try:
    await async_client.operations.describe_release_label(
        XAmzTargetDescribeReleaseLabel.ELASTIC_MAP_REDUCE_DESCRIBE_RELEASE_LABEL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeReleaseLabelErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeReleaseLabelOrStr](amazon_emr/models/enums/x_amz_target_describe_release_label.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DescribeReleaseLabelErrorBody](amazon_emr/errors/describe_release_label_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_block_public_access_configuration(x_amz_target: XAmzTargetGetBlockPublicAccessConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the Amazon EMR block public access configuration for your Amazon Web Services account in the current Region. For more information see Configure Block Public Access for Amazon EMR in the Amazon EMR Management Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_block_public_access_configuration(
        XAmzTargetGetBlockPublicAccessConfiguration.ELASTIC_MAP_REDUCE_GET_BLOCK_PUBLIC_ACCESS_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBlockPublicAccessConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_block_public_access_configuration(
        XAmzTargetGetBlockPublicAccessConfiguration.ELASTIC_MAP_REDUCE_GET_BLOCK_PUBLIC_ACCESS_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetBlockPublicAccessConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetBlockPublicAccessConfigurationOrStr](amazon_emr/models/enums/x_amz_target_get_block_public_access_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[GetBlockPublicAccessConfigurationErrorBody](amazon_emr/errors/get_block_public_access_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_cluster_session_credentials(x_amz_target: XAmzTargetGetClusterSessionCredentialsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides temporary, HTTP basic credentials that are associated with a given runtime IAM role and used by a cluster with fine-grained access control activated. You can use these credentials to connect to cluster endpoints that support username and password authentication.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_cluster_session_credentials(
        XAmzTargetGetClusterSessionCredentials.ELASTIC_MAP_REDUCE_GET_CLUSTER_SESSION_CREDENTIALS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClusterSessionCredentialsErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_cluster_session_credentials(
        XAmzTargetGetClusterSessionCredentials.ELASTIC_MAP_REDUCE_GET_CLUSTER_SESSION_CREDENTIALS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetClusterSessionCredentialsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetClusterSessionCredentialsOrStr](amazon_emr/models/enums/x_amz_target_get_cluster_session_credentials.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[GetClusterSessionCredentialsErrorBody](amazon_emr/errors/get_cluster_session_credentials_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_dashboard_for_job_run(application_id: str, job_run_id: str, *, attempt: int | None = None, access_system_profile_logs: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> GetDashboardForJobRunResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates and returns a URL that you can use to access the application UIs for a job run. For jobs in a running state, the application UI is a live user interface such as the Spark or Tez web UI. For completed jobs, the application UI is a persistent application user interface such as the Spark History Server or persistent Tez UI. The URL is valid for one hour after you generate it. To access the application UI after that hour elapses, you must invoke the API again to generate a new URL.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_dashboard_for_job_run("some example string", "some example string")
    # TODO: Handle 'response' of type GetDashboardForJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDashboardForJobRunErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_dashboard_for_job_run("some example string", "some example string")
    # TODO: Handle 'response' of type GetDashboardForJobRunResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetDashboardForJobRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application. |
| <code>job_run_id</code> | <code>str</code> | The ID of the job run. |
| <code>attempt</code> | <code>int \| None</code> | An optimal parameter that indicates the amount of attempts for the job. If not specified, this value defaults to the attempt of the latest job.<br>**Default**: <code>None</code> |
| <code>access_system_profile_logs</code> | <code>bool \| None</code> | Allows access to system profile logs for Lake Formation-enabled jobs. Default is false.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetDashboardForJobRunResponse](amazon_emr/models/get_dashboard_for_job_run_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[GetDashboardForJobRunErrorBody](amazon_emr/errors/get_dashboard_for_job_run_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_managed_endpoint_session_credentials(endpoint_identifier: str, virtual_cluster_identifier: str, *, body: VirtualclustersEndpointsCredentialsRequest | VirtualclustersEndpointsCredentialsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> GetManagedEndpointSessionCredentialsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Generate a session token to connect to a managed endpoint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_managed_endpoint_session_credentials("some example string", "some example string")
    # TODO: Handle 'response' of type GetManagedEndpointSessionCredentialsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetManagedEndpointSessionCredentialsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_managed_endpoint_session_credentials(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetManagedEndpointSessionCredentialsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetManagedEndpointSessionCredentialsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>endpoint_identifier</code> | <code>str</code> | The ARN of the managed endpoint for which the request is submitted. |
| <code>virtual_cluster_identifier</code> | <code>str</code> | The ARN of the Virtual Cluster which the Managed Endpoint belongs to. |
| <code>body</code> | <code>[VirtualclustersEndpointsCredentialsRequest](amazon_emr/models/virtualclusters_endpoints_credentials_request.py) \| [VirtualclustersEndpointsCredentialsRequestDict](amazon_emr/models/virtualclusters_endpoints_credentials_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetManagedEndpointSessionCredentialsResponse](amazon_emr/models/get_managed_endpoint_session_credentials_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[GetManagedEndpointSessionCredentialsErrorBody](amazon_emr/errors/get_managed_endpoint_session_credentials_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[RequestThrottledException](amazon_emr/models/request_throttled_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_on_cluster_app_ui_presigned_url(x_amz_target: XAmzTargetAmazonEmrOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The presigned URL properties for the cluster's application user interface.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_on_cluster_app_ui_presigned_url(
        XAmzTargetAmazonEmrOperationsApi.ELASTIC_MAP_REDUCE_GET_ON_CLUSTER_APP_UI_PRESIGNED_URL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOnClusterAppUiPresignedUrlErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_on_cluster_app_ui_presigned_url(
        XAmzTargetAmazonEmrOperationsApi.ELASTIC_MAP_REDUCE_GET_ON_CLUSTER_APP_UI_PRESIGNED_URL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetOnClusterAppUiPresignedUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEmrOperationsApiOrStr](amazon_emr/models/enums/x_amz_target_amazon_emr_operations_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[GetOnClusterAppUiPresignedUrlErrorBody](amazon_emr/errors/get_on_cluster_app_ui_presigned_url_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_persistent_app_ui_presigned_url(x_amz_target: XAmzTargetGetPersistentAppUiPresignedUrlOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The presigned URL properties for the cluster's application user interface.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_persistent_app_ui_presigned_url(
        XAmzTargetGetPersistentAppUiPresignedUrl.ELASTIC_MAP_REDUCE_GET_PERSISTENT_APP_UI_PRESIGNED_URL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPersistentAppUiPresignedUrlErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_persistent_app_ui_presigned_url(
        XAmzTargetGetPersistentAppUiPresignedUrl.ELASTIC_MAP_REDUCE_GET_PERSISTENT_APP_UI_PRESIGNED_URL
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetPersistentAppUiPresignedUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetPersistentAppUiPresignedUrlOrStr](amazon_emr/models/enums/x_amz_target_get_persistent_app_ui_presigned_url.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[GetPersistentAppUiPresignedUrlErrorBody](amazon_emr/errors/get_persistent_app_ui_presigned_url_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_resource_dashboard(application_id: str, resource_id: str, resource_type: str, *, access_system_profile_logs: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> GetResourceDashboardResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a URL that you can use to access the application UIs for a specified resource, such as a session. For resources in a running state, the application UI is a live user interface such as the Spark web UI. For terminated resources, the application UI is a persistent application user interface such as the Spark History Server. The URL is valid for one hour after you generate it. To access the application UI after that hour elapses, you must invoke the API again to generate a new URL.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_resource_dashboard(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetResourceDashboardResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResourceDashboardErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_resource_dashboard(
        "some example string", "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetResourceDashboardResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetResourceDashboardErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application that the resource belongs to. |
| <code>resource_id</code> | <code>str</code> | The ID of the resource. |
| <code>resource_type</code> | <code>str</code> | The type of resource to access the dashboard for. Currently, only Session is supported. |
| <code>access_system_profile_logs</code> | <code>bool \| None</code> | Allows access to system profile logs for Lake Formation-enabled sessions. Default is false.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetResourceDashboardResponse](amazon_emr/models/get_resource_dashboard_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[GetResourceDashboardErrorBody](amazon_emr/errors/get_resource_dashboard_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_session_endpoint2(x_amz_target: XAmzTargetGetSessionEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the Spark Connect endpoint URL and a time-limited authentication token for the specified session. Use the endpoint and token to connect a PySpark client to the session. Call this operation again when the token expires to obtain a new one.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.get_session_endpoint2(XAmzTargetGetSessionEndpoint.ELASTIC_MAP_REDUCE_GET_SESSION_ENDPOINT)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionEndpoint2ErrorBody
```

**Async**

```python
try:
    await async_client.operations.get_session_endpoint2(
        XAmzTargetGetSessionEndpoint.ELASTIC_MAP_REDUCE_GET_SESSION_ENDPOINT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionEndpoint2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetSessionEndpointOrStr](amazon_emr/models/enums/x_amz_target_get_session_endpoint.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[GetSessionEndpoint2ErrorBody](amazon_emr/errors/get_session_endpoint2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_session_endpoint_amazon_emr_operations_api(application_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetSessionEndpointResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns the session endpoint URL and a time-limited authentication token for the specified session. Use the endpoint and token to connect a client to the session. Call this operation again when the authentication token expires to obtain a new token.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.get_session_endpoint_amazon_emr_operations_api(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetSessionEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionEndpointAmazonEmrOperationsApiErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.get_session_endpoint_amazon_emr_operations_api(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetSessionEndpointResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionEndpointAmazonEmrOperationsApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application that the session belongs to. |
| <code>session_id</code> | <code>str</code> | The ID of the session. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetSessionEndpointResponse](amazon_emr/models/get_session_endpoint_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[GetSessionEndpointAmazonEmrOperationsApiErrorBody](amazon_emr/errors/get_session_endpoint_amazon_emr_operations_api_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_bootstrap_actions(x_amz_target: XAmzTargetListBootstrapActionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides information about the bootstrap actions associated with a cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_bootstrap_actions(XAmzTargetListBootstrapActions.ELASTIC_MAP_REDUCE_LIST_BOOTSTRAP_ACTIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListBootstrapActionsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_bootstrap_actions(
        XAmzTargetListBootstrapActions.ELASTIC_MAP_REDUCE_LIST_BOOTSTRAP_ACTIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListBootstrapActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListBootstrapActionsOrStr](amazon_emr/models/enums/x_amz_target_list_bootstrap_actions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListBootstrapActionsErrorBody](amazon_emr/errors/list_bootstrap_actions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_instances(x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides information for all active Amazon EC2 instances and Amazon EC2 instances terminated in the last 30 days, up to a maximum of 2,000. Amazon EC2 instances in any of the following states are considered active: AWAITING_FULFILLMENT, PROVISIONING, BOOTSTRAPPING, RUNNING.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_instances(XAmzTargetListInstances.ELASTIC_MAP_REDUCE_LIST_INSTANCES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstancesErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_instances(XAmzTargetListInstances.ELASTIC_MAP_REDUCE_LIST_INSTANCES)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListInstancesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListInstancesOrStr](amazon_emr/models/enums/x_amz_target_list_instances.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListInstancesErrorBody](amazon_emr/errors/list_instances_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_job_run_attempts(application_id: str, job_run_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ListJobRunAttemptsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all attempt of a job run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.list_job_run_attempts("some example string", "some example string")
    # TODO: Handle 'response' of type ListJobRunAttemptsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobRunAttemptsErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.list_job_run_attempts("some example string", "some example string")
    # TODO: Handle 'response' of type ListJobRunAttemptsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListJobRunAttemptsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application for which to list job runs. |
| <code>job_run_id</code> | <code>str</code> | The ID of the job run to list. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of job run attempt results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of job run attempts to list.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListJobRunAttemptsResponse](amazon_emr/models/list_job_run_attempts_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListJobRunAttemptsErrorBody](amazon_emr/errors/list_job_run_attempts_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_release_labels(x_amz_target: XAmzTargetListReleaseLabelsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Retrieves release labels of Amazon EMR services in the Region where the API is called.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_release_labels(XAmzTargetListReleaseLabels.ELASTIC_MAP_REDUCE_LIST_RELEASE_LABELS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListReleaseLabelsErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_release_labels(
        XAmzTargetListReleaseLabels.ELASTIC_MAP_REDUCE_LIST_RELEASE_LABELS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListReleaseLabelsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListReleaseLabelsOrStr](amazon_emr/models/enums/x_amz_target_list_release_labels.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListReleaseLabelsErrorBody](amazon_emr/errors/list_release_labels_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_supported_instance_types(x_amz_target: XAmzTargetListSupportedInstanceTypesOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

A list of the instance types that Amazon EMR supports. You can filter the list by Amazon Web Services Region and Amazon EMR release.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.list_supported_instance_types(
        XAmzTargetListSupportedInstanceTypes.ELASTIC_MAP_REDUCE_LIST_SUPPORTED_INSTANCE_TYPES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSupportedInstanceTypesErrorBody
```

**Async**

```python
try:
    await async_client.operations.list_supported_instance_types(
        XAmzTargetListSupportedInstanceTypes.ELASTIC_MAP_REDUCE_LIST_SUPPORTED_INSTANCE_TYPES
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSupportedInstanceTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSupportedInstanceTypesOrStr](amazon_emr/models/enums/x_amz_target_list_supported_instance_types.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListSupportedInstanceTypesErrorBody](amazon_emr/errors/list_supported_instance_types_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_auto_scaling_policy(x_amz_target: XAmzTargetPutAutoScalingPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates an automatic scaling policy for a core instance group or task instance group in an Amazon EMR cluster. The automatic scaling policy defines how an instance group dynamically adds and terminates Amazon EC2 instances in response to the value of a CloudWatch metric.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.put_auto_scaling_policy(XAmzTargetPutAutoScalingPolicy.ELASTIC_MAP_REDUCE_PUT_AUTO_SCALING_POLICY)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.operations.put_auto_scaling_policy(
        XAmzTargetPutAutoScalingPolicy.ELASTIC_MAP_REDUCE_PUT_AUTO_SCALING_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutAutoScalingPolicyOrStr](amazon_emr/models/enums/x_amz_target_put_auto_scaling_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[RawError](amazon_emr/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_block_public_access_configuration(x_amz_target: XAmzTargetPutBlockPublicAccessConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates or updates an Amazon EMR block public access configuration for your Amazon Web Services account in the current Region. For more information see Configure Block Public Access for Amazon EMR in the Amazon EMR Management Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.put_block_public_access_configuration(
        XAmzTargetPutBlockPublicAccessConfiguration.ELASTIC_MAP_REDUCE_PUT_BLOCK_PUBLIC_ACCESS_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutBlockPublicAccessConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.operations.put_block_public_access_configuration(
        XAmzTargetPutBlockPublicAccessConfiguration.ELASTIC_MAP_REDUCE_PUT_BLOCK_PUBLIC_ACCESS_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type PutBlockPublicAccessConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetPutBlockPublicAccessConfigurationOrStr](amazon_emr/models/enums/x_amz_target_put_block_public_access_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[PutBlockPublicAccessConfigurationErrorBody](amazon_emr/errors/put_block_public_access_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_auto_scaling_policy(x_amz_target: XAmzTargetRemoveAutoScalingPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes an automatic scaling policy from a specified instance group within an Amazon EMR cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.remove_auto_scaling_policy(
        XAmzTargetRemoveAutoScalingPolicy.ELASTIC_MAP_REDUCE_REMOVE_AUTO_SCALING_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

**Async**

```python
try:
    await async_client.operations.remove_auto_scaling_policy(
        XAmzTargetRemoveAutoScalingPolicy.ELASTIC_MAP_REDUCE_REMOVE_AUTO_SCALING_POLICY
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RawError
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveAutoScalingPolicyOrStr](amazon_emr/models/enums/x_amz_target_remove_auto_scaling_policy.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[RawError](amazon_emr/core/results.py)&#93;</code>

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_tags(x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from an Amazon EMR resource, such as a cluster or Amazon EMR Studio. Tags make it easier to associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation costs. For more information, see Tag Clusters. The following example removes the stack tag with value Prod from a cluster:

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.remove_tags(XAmzTargetRemoveTags.ELASTIC_MAP_REDUCE_REMOVE_TAGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveTagsErrorBody
```

**Async**

```python
try:
    await async_client.operations.remove_tags(XAmzTargetRemoveTags.ELASTIC_MAP_REDUCE_REMOVE_TAGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveTagsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveTagsOrStr](amazon_emr/models/enums/x_amz_target_remove_tags.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[RemoveTagsErrorBody](amazon_emr/errors/remove_tags_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def run_job_flow2(x_amz_target: XAmzTargetRunJobFlowOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

RunJobFlow creates and starts running a new cluster (job flow). The cluster runs the steps specified. After the steps complete, the cluster stops and the HDFS partition is lost. To prevent loss of data, configure the last step of the job flow to store results in Amazon S3. If the JobFlowInstancesConfig KeepJobFlowAliveWhenNoSteps parameter is set to TRUE, the cluster transitions to the WAITING state rather than shutting down after the steps have completed. For additional protection, you can set the JobFlowInstancesConfig TerminationProtected parameter to TRUE to lock the cluster and prevent it from being terminated by API call, user intervention, or in the event of a job flow error. A maximum of 256 steps are allowed in each job flow. If your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to process your data. You can bypass the 256-step limitation in various ways, including using the SSH shell to connect to the master node and submitting queries directly to the software running on the master node, such as Hive and Hadoop. For long-running clusters, we recommend that you periodically store your results. The instance fleets co

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.run_job_flow2(XAmzTargetRunJobFlow.ELASTIC_MAP_REDUCE_RUN_JOB_FLOW)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RunJobFlow2ErrorBody
```

**Async**

```python
try:
    await async_client.operations.run_job_flow2(XAmzTargetRunJobFlow.ELASTIC_MAP_REDUCE_RUN_JOB_FLOW)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RunJobFlow2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRunJobFlowOrStr](amazon_emr/models/enums/x_amz_target_run_job_flow.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[RunJobFlow2ErrorBody](amazon_emr/errors/run_job_flow2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_keep_job_flow_alive_when_no_steps(x_amz_target: XAmzTargetSetKeepJobFlowAliveWhenNoStepsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

You can use the SetKeepJobFlowAliveWhenNoSteps to configure a cluster (job flow) to terminate after the step execution, i.e., all your steps are executed. If you want a transient cluster that shuts down after the last of the current executing steps are completed, you can configure SetKeepJobFlowAliveWhenNoSteps to false. If you want a long running cluster, configure SetKeepJobFlowAliveWhenNoSteps to true. For more information, see Managing Cluster Termination in the Amazon EMR Management Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.set_keep_job_flow_alive_when_no_steps(
        XAmzTargetSetKeepJobFlowAliveWhenNoSteps.ELASTIC_MAP_REDUCE_SET_KEEP_JOB_FLOW_ALIVE_WHEN_NO_STEPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetKeepJobFlowAliveWhenNoStepsErrorBody
```

**Async**

```python
try:
    await async_client.operations.set_keep_job_flow_alive_when_no_steps(
        XAmzTargetSetKeepJobFlowAliveWhenNoSteps.ELASTIC_MAP_REDUCE_SET_KEEP_JOB_FLOW_ALIVE_WHEN_NO_STEPS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetKeepJobFlowAliveWhenNoStepsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetKeepJobFlowAliveWhenNoStepsOrStr](amazon_emr/models/enums/x_amz_target_set_keep_job_flow_alive_when_no_steps.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[SetKeepJobFlowAliveWhenNoStepsErrorBody](amazon_emr/errors/set_keep_job_flow_alive_when_no_steps_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_termination_protection(x_amz_target: XAmzTargetSetTerminationProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

SetTerminationProtection locks a cluster (job flow) so the Amazon EC2 instances in the cluster cannot be terminated by user intervention, an API call, or in the event of a job-flow error. The cluster still terminates upon successful completion of the job flow. Calling SetTerminationProtection on a cluster is similar to calling the Amazon EC2 DisableAPITermination API on all Amazon EC2 instances in a cluster. SetTerminationProtection is used to prevent accidental termination of a cluster and to ensure that in the event of an error, the instances persist so that you can recover any data stored in their ephemeral instance storage. To terminate a cluster that has been locked by setting SetTerminationProtection to true, you must first unlock the job flow by a subsequent call to SetTerminationProtection in which you set the value to false. For more information, see Managing Cluster Termination in the Amazon EMR Management Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.set_termination_protection(
        XAmzTargetSetTerminationProtection.ELASTIC_MAP_REDUCE_SET_TERMINATION_PROTECTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetTerminationProtectionErrorBody
```

**Async**

```python
try:
    await async_client.operations.set_termination_protection(
        XAmzTargetSetTerminationProtection.ELASTIC_MAP_REDUCE_SET_TERMINATION_PROTECTION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetTerminationProtectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetTerminationProtectionOrStr](amazon_emr/models/enums/x_amz_target_set_termination_protection.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[SetTerminationProtectionErrorBody](amazon_emr/errors/set_termination_protection_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_unhealthy_node_replacement(x_amz_target: XAmzTargetSetUnhealthyNodeReplacementOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Specify whether to enable unhealthy node replacement, which lets Amazon EMR gracefully replace core nodes on a cluster if any nodes become unhealthy. For example, a node becomes unhealthy if disk usage is above 90%. If unhealthy node replacement is on and TerminationProtected are off, Amazon EMR immediately terminates the unhealthy core nodes. To use unhealthy node replacement and retain unhealthy core nodes, use to turn on termination protection. In such cases, Amazon EMR adds the unhealthy nodes to a denylist, reducing job interruptions and failures. If unhealthy node replacement is on, Amazon EMR notifies YARN and other applications on the cluster to stop scheduling tasks with these nodes, moves the data, and then terminates the nodes. For more information, see graceful node replacement in the Amazon EMR Management Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.set_unhealthy_node_replacement(
        XAmzTargetSetUnhealthyNodeReplacement.ELASTIC_MAP_REDUCE_SET_UNHEALTHY_NODE_REPLACEMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetUnhealthyNodeReplacementErrorBody
```

**Async**

```python
try:
    await async_client.operations.set_unhealthy_node_replacement(
        XAmzTargetSetUnhealthyNodeReplacement.ELASTIC_MAP_REDUCE_SET_UNHEALTHY_NODE_REPLACEMENT
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetUnhealthyNodeReplacementErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetUnhealthyNodeReplacementOrStr](amazon_emr/models/enums/x_amz_target_set_unhealthy_node_replacement.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[SetUnhealthyNodeReplacementErrorBody](amazon_emr/errors/set_unhealthy_node_replacement_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def set_visible_to_all_users(x_amz_target: XAmzTargetSetVisibleToAllUsersOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The SetVisibleToAllUsers parameter is no longer supported. Your cluster may be visible to all users in your account. To restrict cluster access using an IAM policy, see Identity and Access Management for Amazon EMR. Sets the Cluster$VisibleToAllUsers value for an Amazon EMR cluster. When true, IAM principals in the Amazon Web Services account can perform Amazon EMR cluster actions that their IAM policies allow. When false, only the IAM principal that created the cluster and the Amazon Web Services account root user can perform Amazon EMR actions on the cluster, regardless of IAM permissions policies attached to other IAM principals. This action works on running clusters. When you create a cluster, use the RunJobFlowInput$VisibleToAllUsers parameter. For more information, see Understanding the Amazon EMR Cluster VisibleToAllUsers Setting in the Amazon EMR Management Guide.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.set_visible_to_all_users(
        XAmzTargetSetVisibleToAllUsers.ELASTIC_MAP_REDUCE_SET_VISIBLE_TO_ALL_USERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetVisibleToAllUsersErrorBody
```

**Async**

```python
try:
    await async_client.operations.set_visible_to_all_users(
        XAmzTargetSetVisibleToAllUsers.ELASTIC_MAP_REDUCE_SET_VISIBLE_TO_ALL_USERS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type SetVisibleToAllUsersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetSetVisibleToAllUsersOrStr](amazon_emr/models/enums/x_amz_target_set_visible_to_all_users.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[SetVisibleToAllUsersErrorBody](amazon_emr/errors/set_visible_to_all_users_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_application(application_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a specified application and initializes initial capacity if configured.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.start_application("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartApplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.start_application("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application to start. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[StartApplicationErrorBody](amazon_emr/errors/start_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_emr/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_application(application_id: str, *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a specified application and releases initial capacity if configured. All scheduled and running jobs must be completed or cancelled before stopping an application.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.operations.stop_application("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopApplicationErrorBody
```

**Async**

```python
try:
    response = await async_client.operations.stop_application("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StopApplicationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application to stop. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[StopApplicationErrorBody](amazon_emr/errors/stop_application_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def terminate_job_flows(x_amz_target: XAmzTargetTerminateJobFlowsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

TerminateJobFlows shuts a list of clusters (job flows) down. When a job flow is shut down, any step not yet completed is canceled and the Amazon EC2 instances on which the cluster is running are stopped. Any log files not already saved are uploaded to Amazon S3 if a LogUri was specified when the cluster was created. The maximum number of clusters allowed is 10. The call to TerminateJobFlows is asynchronous. Depending on the configuration of the cluster, it may take up to 1-5 minutes for the cluster to completely terminate and release allocated resources, such as Amazon EC2 instances.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.terminate_job_flows(XAmzTargetTerminateJobFlows.ELASTIC_MAP_REDUCE_TERMINATE_JOB_FLOWS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TerminateJobFlowsErrorBody
```

**Async**

```python
try:
    await async_client.operations.terminate_job_flows(
        XAmzTargetTerminateJobFlows.ELASTIC_MAP_REDUCE_TERMINATE_JOB_FLOWS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TerminateJobFlowsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTerminateJobFlowsOrStr](amazon_emr/models/enums/x_amz_target_terminate_job_flows.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[TerminateJobFlowsErrorBody](amazon_emr/errors/terminate_job_flows_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def terminate_session(x_amz_target: XAmzTargetTerminateSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Terminates an active session. After you call this operation, the session enters the TERMINATING state and then transitions to TERMINATED.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.operations.terminate_session(XAmzTargetTerminateSession.ELASTIC_MAP_REDUCE_TERMINATE_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TerminateSessionErrorBody
```

**Async**

```python
try:
    await async_client.operations.terminate_session(XAmzTargetTerminateSession.ELASTIC_MAP_REDUCE_TERMINATE_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TerminateSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetTerminateSessionOrStr](amazon_emr/models/enums/x_amz_target_terminate_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[TerminateSessionErrorBody](amazon_emr/errors/terminate_session_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SecurityConfigurationApi

> Source: [SecurityConfigurationApi](amazon_emr/apis/security_configuration_api.py)

<details>
<summary><code>def create_security_configuration(x_amz_target: XAmzTargetAmazonEmrSecurityConfigurationApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a security configuration, which is stored in the service and can be specified when a cluster is created.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.security_configuration_api.create_security_configuration(
        XAmzTargetAmazonEmrSecurityConfigurationApi.ELASTIC_MAP_REDUCE_CREATE_SECURITY_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSecurityConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.security_configuration_api.create_security_configuration(
        XAmzTargetAmazonEmrSecurityConfigurationApi.ELASTIC_MAP_REDUCE_CREATE_SECURITY_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSecurityConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEmrSecurityConfigurationApiOrStr](amazon_emr/models/enums/x_amz_target_amazon_emr_security_configuration_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[CreateSecurityConfigurationErrorBody](amazon_emr/errors/create_security_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_security_configuration_amazon_emr_security_configuration_api(*, body: SecurityconfigurationsRequest | SecurityconfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateSecurityConfigurationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a security configuration. Security configurations in Amazon EMR on EKS are templates for different security setups. You can use security configurations to configure the Lake Formation integration setup. You can also create a security configuration to re-use a security setup each time you create a virtual cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.security_configuration_api.create_security_configuration_amazon_emr_security_configuration_api()
    # TODO: Handle 'response' of type CreateSecurityConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody
```

**Async**

```python
try:
    response = await async_client.security_configuration_api.create_security_configuration_amazon_emr_security_configuration_api()
    # TODO: Handle 'response' of type CreateSecurityConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[SecurityconfigurationsRequest](amazon_emr/models/securityconfigurations_request.py) \| [SecurityconfigurationsRequestDict](amazon_emr/models/securityconfigurations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateSecurityConfigurationResponse](amazon_emr/models/create_security_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[CreateSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody](amazon_emr/errors/create_security_configuration_amazon_emr_security_configuration_api_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_emr/models/validation_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_security_configuration(x_amz_target: XAmzTargetDeleteSecurityConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a security configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.security_configuration_api.delete_security_configuration(
        XAmzTargetDeleteSecurityConfiguration.ELASTIC_MAP_REDUCE_DELETE_SECURITY_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSecurityConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.security_configuration_api.delete_security_configuration(
        XAmzTargetDeleteSecurityConfiguration.ELASTIC_MAP_REDUCE_DELETE_SECURITY_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSecurityConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteSecurityConfigurationOrStr](amazon_emr/models/enums/x_amz_target_delete_security_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DeleteSecurityConfigurationErrorBody](amazon_emr/errors/delete_security_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_security_configuration_amazon_emr_security_configuration_api(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteSecurityConfigurationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a security configuration.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.security_configuration_api.delete_security_configuration_amazon_emr_security_configuration_api(
        "some example string"
    )
    # TODO: Handle 'response' of type DeleteSecurityConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody
```

**Async**

```python
try:
    response = await async_client.security_configuration_api.delete_security_configuration_amazon_emr_security_configuration_api(
        "some example string"
    )
    # TODO: Handle 'response' of type DeleteSecurityConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the security configuration to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteSecurityConfigurationResponse](amazon_emr/models/delete_security_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DeleteSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody](amazon_emr/errors/delete_security_configuration_amazon_emr_security_configuration_api_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_emr/models/validation_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_security_configuration(x_amz_target: XAmzTargetDescribeSecurityConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides the details of a security configuration by returning the configuration JSON.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.security_configuration_api.describe_security_configuration(
        XAmzTargetDescribeSecurityConfiguration.ELASTIC_MAP_REDUCE_DESCRIBE_SECURITY_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeSecurityConfigurationErrorBody
```

**Async**

```python
try:
    await async_client.security_configuration_api.describe_security_configuration(
        XAmzTargetDescribeSecurityConfiguration.ELASTIC_MAP_REDUCE_DESCRIBE_SECURITY_CONFIGURATION
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeSecurityConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeSecurityConfigurationOrStr](amazon_emr/models/enums/x_amz_target_describe_security_configuration.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DescribeSecurityConfigurationErrorBody](amazon_emr/errors/describe_security_configuration_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_security_configuration_amazon_emr_security_configuration_api(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeSecurityConfigurationResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays detailed information about a specified security configuration. Security configurations in Amazon EMR on EKS are templates for different security setups. You can use security configurations to configure the Lake Formation integration setup. You can also create a security configuration to re-use a security setup each time you create a virtual cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.security_configuration_api.describe_security_configuration_amazon_emr_security_configuration_api(
        "some example string"
    )
    # TODO: Handle 'response' of type DescribeSecurityConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody
```

**Async**

```python
try:
    response = await async_client.security_configuration_api.describe_security_configuration_amazon_emr_security_configuration_api(
        "some example string"
    )
    # TODO: Handle 'response' of type DescribeSecurityConfigurationResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the security configuration. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeSecurityConfigurationResponse](amazon_emr/models/describe_security_configuration_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DescribeSecurityConfigurationAmazonEmrSecurityConfigurationApiErrorBody](amazon_emr/errors/describe_security_configuration_amazon_emr_security_configuration_api_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ResourceNotFoundException](amazon_emr/models/resource_not_found_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_security_configurations(x_amz_target: XAmzTargetListSecurityConfigurationsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all the security configurations visible to this account, providing their creation dates and times, and their names. This call returns a maximum of 50 clusters per call, but returns a marker to track the paging of the cluster list across multiple ListSecurityConfigurations calls.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.security_configuration_api.list_security_configurations(
        XAmzTargetListSecurityConfigurations.ELASTIC_MAP_REDUCE_LIST_SECURITY_CONFIGURATIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSecurityConfigurationsErrorBody
```

**Async**

```python
try:
    await async_client.security_configuration_api.list_security_configurations(
        XAmzTargetListSecurityConfigurations.ELASTIC_MAP_REDUCE_LIST_SECURITY_CONFIGURATIONS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSecurityConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSecurityConfigurationsOrStr](amazon_emr/models/enums/x_amz_target_list_security_configurations.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListSecurityConfigurationsErrorBody](amazon_emr/errors/list_security_configurations_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_security_configurations_amazon_emr_security_configuration_api(*, created_after: RFC3339DateTime | None = None, created_before: RFC3339DateTime | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ListSecurityConfigurationsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists security configurations based on a set of parameters. Security configurations in Amazon EMR on EKS are templates for different security setups. You can use security configurations to configure the Lake Formation integration setup. You can also create a security configuration to re-use a security setup each time you create a virtual cluster.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.security_configuration_api.list_security_configurations_amazon_emr_security_configuration_api()
    # TODO: Handle 'response' of type ListSecurityConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSecurityConfigurationsAmazonEmrSecurityConfigurationApiErrorBody
```

**Async**

```python
try:
    response = await async_client.security_configuration_api.list_security_configurations_amazon_emr_security_configuration_api()
    # TODO: Handle 'response' of type ListSecurityConfigurationsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSecurityConfigurationsAmazonEmrSecurityConfigurationApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>created_after</code> | <code>RFC3339DateTime \| None</code> | The date and time after which the security configuration was created.<br>**Default**: <code>None</code> |
| <code>created_before</code> | <code>RFC3339DateTime \| None</code> | The date and time before which the security configuration was created.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of security configurations the operation can list.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of security configurations to return.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListSecurityConfigurationsResponse](amazon_emr/models/list_security_configurations_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListSecurityConfigurationsAmazonEmrSecurityConfigurationApiErrorBody](amazon_emr/errors/list_security_configurations_amazon_emr_security_configuration_api_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_emr/models/validation_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SessionApi

> Source: [SessionApi](amazon_emr/apis/session_api.py)

<details>
<summary><code>def get_session(x_amz_target: XAmzTargetAmazonEmrSessionApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns detailed information about a session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.session_api.get_session(XAmzTargetAmazonEmrSessionApi.ELASTIC_MAP_REDUCE_GET_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionErrorBody
```

**Async**

```python
try:
    await async_client.session_api.get_session(XAmzTargetAmazonEmrSessionApi.ELASTIC_MAP_REDUCE_GET_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEmrSessionApiOrStr](amazon_emr/models/enums/x_amz_target_amazon_emr_session_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[GetSessionErrorBody](amazon_emr/errors/get_session_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_session_amazon_emr_session_api(application_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None) -> GetSessionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays detailed information about a session.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.session_api.get_session_amazon_emr_session_api("some example string", "some example string")
    # TODO: Handle 'response' of type GetSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionAmazonEmrSessionApiErrorBody
```

**Async**

```python
try:
    response = await async_client.session_api.get_session_amazon_emr_session_api(
        "some example string", "some example string"
    )
    # TODO: Handle 'response' of type GetSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetSessionAmazonEmrSessionApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application that the session belongs to. |
| <code>session_id</code> | <code>str</code> | The ID of the session. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[GetSessionResponse](amazon_emr/models/get_session_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[GetSessionAmazonEmrSessionApiErrorBody](amazon_emr/errors/get_session_amazon_emr_session_api_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sessions(x_amz_target: XAmzTargetListSessionsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the sessions on a cluster. You can filter the results by session state. Newer sessions are returned first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.session_api.list_sessions(XAmzTargetListSessions.ELASTIC_MAP_REDUCE_LIST_SESSIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSessionsErrorBody
```

**Async**

```python
try:
    await async_client.session_api.list_sessions(XAmzTargetListSessions.ELASTIC_MAP_REDUCE_LIST_SESSIONS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSessionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListSessionsOrStr](amazon_emr/models/enums/x_amz_target_list_sessions.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListSessionsErrorBody](amazon_emr/errors/list_sessions_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_sessions_amazon_emr_session_api(application_id: str, *, next_token: str | None = None, max_results: int | None = None, states: list[str] | None = None, created_at_after: RFC3339DateTime | None = None, created_at_before: RFC3339DateTime | None = None, request_options: RequestOptionsOrDict | None = None) -> ListSessionsResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists sessions for the specified application. You can filter sessions by state and creation time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.session_api.list_sessions_amazon_emr_session_api("some example string")
    # TODO: Handle 'response' of type ListSessionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSessionsAmazonEmrSessionApiErrorBody
```

**Async**

```python
try:
    response = await async_client.session_api.list_sessions_amazon_emr_session_api("some example string")
    # TODO: Handle 'response' of type ListSessionsResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListSessionsAmazonEmrSessionApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application to list sessions for. |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of session results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of sessions to return in each page of results.<br>**Default**: <code>None</code> |
| <code>states</code> | <code>list&#91;str&#93; \| None</code> | An optional filter for session states. Note that if this filter contains multiple states, the resulting list will be grouped by the state.<br>**Default**: <code>None</code> |
| <code>created_at_after</code> | <code>RFC3339DateTime \| None</code> | The lower bound of the option to filter by creation date and time.<br>**Default**: <code>None</code> |
| <code>created_at_before</code> | <code>RFC3339DateTime \| None</code> | The upper bound of the option to filter by creation date and time.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListSessionsResponse](amazon_emr/models/list_sessions_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListSessionsAmazonEmrSessionApiErrorBody](amazon_emr/errors/list_sessions_amazon_emr_session_api_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_session(x_amz_target: XAmzTargetStartSessionOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates and starts a new Spark Connect session on the specified cluster. The cluster must be in the RUNNING or WAITING state and have sessions enabled. This operation is supported in Amazon EMR Spark 8.0.0 and later.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.session_api.start_session(XAmzTargetStartSession.ELASTIC_MAP_REDUCE_START_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartSessionErrorBody
```

**Async**

```python
try:
    await async_client.session_api.start_session(XAmzTargetStartSession.ELASTIC_MAP_REDUCE_START_SESSION)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartSessionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetStartSessionOrStr](amazon_emr/models/enums/x_amz_target_start_session.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[StartSessionErrorBody](amazon_emr/errors/start_session_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_session_amazon_emr_session_api(application_id: str, *, body: ApplicationsSessionsRequest | ApplicationsSessionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> StartSessionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates and starts a new session on the specified application. The application must be in the STARTED state or have AutoStart enabled, and have interactive sessions enabled. This operation is supported for EMR release 7.13.0 and later.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.session_api.start_session_amazon_emr_session_api("some example string")
    # TODO: Handle 'response' of type StartSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartSessionAmazonEmrSessionApiErrorBody
```

**Async**

```python
try:
    response = await async_client.session_api.start_session_amazon_emr_session_api("some example string")
    # TODO: Handle 'response' of type StartSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type StartSessionAmazonEmrSessionApiErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application on which to start the session. |
| <code>body</code> | <code>[ApplicationsSessionsRequest](amazon_emr/models/applications_sessions_request.py) \| [ApplicationsSessionsRequestDict](amazon_emr/models/applications_sessions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[StartSessionResponse](amazon_emr/models/start_session_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[StartSessionAmazonEmrSessionApiErrorBody](amazon_emr/errors/start_session_amazon_emr_session_api_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_emr/models/service_quota_exceeded_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_emr/models/conflict_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def terminate_session2(application_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None) -> TerminateSessionResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Terminates the specified session. After you terminate a session, it enters the TERMINATING state and then the TERMINATED state. You can still access the Spark History Server for a terminated session through the GetResourceDashboard operation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.session_api.terminate_session2("some example string", "some example string")
    # TODO: Handle 'response' of type TerminateSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TerminateSession2ErrorBody
```

**Async**

```python
try:
    response = await async_client.session_api.terminate_session2("some example string", "some example string")
    # TODO: Handle 'response' of type TerminateSessionResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TerminateSession2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>application_id</code> | <code>str</code> | The ID of the application that the session belongs to. |
| <code>session_id</code> | <code>str</code> | The ID of the session to terminate. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[TerminateSessionResponse](amazon_emr/models/terminate_session_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[TerminateSession2ErrorBody](amazon_emr/errors/terminate_session2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[EmrServerlessValidationException](amazon_emr/models/emr_serverless_validation_exception.py)</code> |
| 404 | <code>[EmrServerlessResourceNotFoundException](amazon_emr/models/emr_serverless_resource_not_found_exception.py)</code> |
| 500 | <code>[EmrServerlessInternalServerException](amazon_emr/models/emr_serverless_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StepApi

> Source: [StepApi](amazon_emr/apis/step_api.py)

<details>
<summary><code>def cancel_steps(x_amz_target: XAmzTargetAmazonEmrStepApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels a pending step or steps in a running cluster. Available only in Amazon EMR versions 4.8.0 and later, excluding version 5.0.0. A maximum of 256 steps are allowed in each CancelSteps request. CancelSteps is idempotent but asynchronous; it does not guarantee that a step will be canceled, even if the request is successfully submitted. When you use Amazon EMR releases 5.28.0 and later, you can cancel steps that are in a PENDING or RUNNING state. In earlier versions of Amazon EMR, you can only cancel steps that are in a PENDING state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.step_api.cancel_steps(XAmzTargetAmazonEmrStepApi.ELASTIC_MAP_REDUCE_CANCEL_STEPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelStepsErrorBody
```

**Async**

```python
try:
    await async_client.step_api.cancel_steps(XAmzTargetAmazonEmrStepApi.ELASTIC_MAP_REDUCE_CANCEL_STEPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CancelStepsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEmrStepApiOrStr](amazon_emr/models/enums/x_amz_target_amazon_emr_step_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[CancelStepsErrorBody](amazon_emr/errors/cancel_steps_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_step(x_amz_target: XAmzTargetDescribeStepOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides more detail about the cluster step.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.step_api.describe_step(XAmzTargetDescribeStep.ELASTIC_MAP_REDUCE_DESCRIBE_STEP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeStepErrorBody
```

**Async**

```python
try:
    await async_client.step_api.describe_step(XAmzTargetDescribeStep.ELASTIC_MAP_REDUCE_DESCRIBE_STEP)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeStepErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeStepOrStr](amazon_emr/models/enums/x_amz_target_describe_step.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DescribeStepErrorBody](amazon_emr/errors/describe_step_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_steps(x_amz_target: XAmzTargetListStepsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Provides a list of steps for the cluster in reverse order unless you specify stepIds with the request or filter by StepStates. You can specify a maximum of 10 stepIDs. The CLI automatically paginates results to return a list greater than 50 steps. To return more than 50 steps using the CLI, specify a Marker, which is a pagination token that indicates the next set of steps to retrieve.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.step_api.list_steps(XAmzTargetListSteps.ELASTIC_MAP_REDUCE_LIST_STEPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStepsErrorBody
```

**Async**

```python
try:
    await async_client.step_api.list_steps(XAmzTargetListSteps.ELASTIC_MAP_REDUCE_LIST_STEPS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStepsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListStepsOrStr](amazon_emr/models/enums/x_amz_target_list_steps.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListStepsErrorBody](amazon_emr/errors/list_steps_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StudioApi

> Source: [StudioApi](amazon_emr/apis/studio_api.py)

<details>
<summary><code>def create_studio(x_amz_target: XAmzTargetAmazonEmrStudioApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new Amazon EMR Studio.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.studio_api.create_studio(XAmzTargetAmazonEmrStudioApi.ELASTIC_MAP_REDUCE_CREATE_STUDIO)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStudioErrorBody
```

**Async**

```python
try:
    await async_client.studio_api.create_studio(XAmzTargetAmazonEmrStudioApi.ELASTIC_MAP_REDUCE_CREATE_STUDIO)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStudioErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEmrStudioApiOrStr](amazon_emr/models/enums/x_amz_target_amazon_emr_studio_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[CreateStudioErrorBody](amazon_emr/errors/create_studio_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_studio(x_amz_target: XAmzTargetDeleteStudioOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes an Amazon EMR Studio from the Studio metadata store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.studio_api.delete_studio(XAmzTargetDeleteStudio.ELASTIC_MAP_REDUCE_DELETE_STUDIO)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStudioErrorBody
```

**Async**

```python
try:
    await async_client.studio_api.delete_studio(XAmzTargetDeleteStudio.ELASTIC_MAP_REDUCE_DELETE_STUDIO)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStudioErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteStudioOrStr](amazon_emr/models/enums/x_amz_target_delete_studio.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DeleteStudioErrorBody](amazon_emr/errors/delete_studio_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_studio(x_amz_target: XAmzTargetDescribeStudioOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns details for the specified Amazon EMR Studio including ID, Name, VPC, Studio access URL, and so on.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.studio_api.describe_studio(XAmzTargetDescribeStudio.ELASTIC_MAP_REDUCE_DESCRIBE_STUDIO)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeStudioErrorBody
```

**Async**

```python
try:
    await async_client.studio_api.describe_studio(XAmzTargetDescribeStudio.ELASTIC_MAP_REDUCE_DESCRIBE_STUDIO)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeStudioErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDescribeStudioOrStr](amazon_emr/models/enums/x_amz_target_describe_studio.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DescribeStudioErrorBody](amazon_emr/errors/describe_studio_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_studios(x_amz_target: XAmzTargetListStudiosOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all Amazon EMR Studios associated with the Amazon Web Services account. The list includes details such as ID, Studio Access URL, and creation time for each Studio.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.studio_api.list_studios(XAmzTargetListStudios.ELASTIC_MAP_REDUCE_LIST_STUDIOS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStudiosErrorBody
```

**Async**

```python
try:
    await async_client.studio_api.list_studios(XAmzTargetListStudios.ELASTIC_MAP_REDUCE_LIST_STUDIOS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStudiosErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListStudiosOrStr](amazon_emr/models/enums/x_amz_target_list_studios.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListStudiosErrorBody](amazon_emr/errors/list_studios_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_studio(x_amz_target: XAmzTargetUpdateStudioOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an Amazon EMR Studio configuration, including attributes such as name, description, and subnets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.studio_api.update_studio(XAmzTargetUpdateStudio.ELASTIC_MAP_REDUCE_UPDATE_STUDIO)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStudioErrorBody
```

**Async**

```python
try:
    await async_client.studio_api.update_studio(XAmzTargetUpdateStudio.ELASTIC_MAP_REDUCE_UPDATE_STUDIO)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStudioErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateStudioOrStr](amazon_emr/models/enums/x_amz_target_update_studio.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[UpdateStudioErrorBody](amazon_emr/errors/update_studio_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## StudioSessionMapping

> Source: [StudioSessionMapping](amazon_emr/apis/studio_session_mapping.py)

<details>
<summary><code>def create_studio_session_mapping(x_amz_target: XAmzTargetAmazonEmrStudioSessionMappingApiOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Maps a user or group to the Amazon EMR Studio specified by StudioId, and applies a session policy to refine Studio permissions for that user or group. Use CreateStudioSessionMapping to assign users to a Studio when you use IAM Identity Center authentication. For instructions on how to assign users to a Studio when you use IAM authentication, see Assign a user or group to your EMR Studio.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.studio_session_mapping.create_studio_session_mapping(
        XAmzTargetAmazonEmrStudioSessionMappingApi.ELASTIC_MAP_REDUCE_CREATE_STUDIO_SESSION_MAPPING
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStudioSessionMappingErrorBody
```

**Async**

```python
try:
    await async_client.studio_session_mapping.create_studio_session_mapping(
        XAmzTargetAmazonEmrStudioSessionMappingApi.ELASTIC_MAP_REDUCE_CREATE_STUDIO_SESSION_MAPPING
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateStudioSessionMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAmazonEmrStudioSessionMappingApiOrStr](amazon_emr/models/enums/x_amz_target_amazon_emr_studio_session_mapping_api.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[CreateStudioSessionMappingErrorBody](amazon_emr/errors/create_studio_session_mapping_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_studio_session_mapping(x_amz_target: XAmzTargetDeleteStudioSessionMappingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a user or group from an Amazon EMR Studio.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.studio_session_mapping.delete_studio_session_mapping(
        XAmzTargetDeleteStudioSessionMapping.ELASTIC_MAP_REDUCE_DELETE_STUDIO_SESSION_MAPPING
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStudioSessionMappingErrorBody
```

**Async**

```python
try:
    await async_client.studio_session_mapping.delete_studio_session_mapping(
        XAmzTargetDeleteStudioSessionMapping.ELASTIC_MAP_REDUCE_DELETE_STUDIO_SESSION_MAPPING
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteStudioSessionMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetDeleteStudioSessionMappingOrStr](amazon_emr/models/enums/x_amz_target_delete_studio_session_mapping.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DeleteStudioSessionMappingErrorBody](amazon_emr/errors/delete_studio_session_mapping_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_studio_session_mapping(x_amz_target: XAmzTargetGetStudioSessionMappingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Fetches mapping details for the specified Amazon EMR Studio and identity (user or group).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.studio_session_mapping.get_studio_session_mapping(
        XAmzTargetGetStudioSessionMapping.ELASTIC_MAP_REDUCE_GET_STUDIO_SESSION_MAPPING
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStudioSessionMappingErrorBody
```

**Async**

```python
try:
    await async_client.studio_session_mapping.get_studio_session_mapping(
        XAmzTargetGetStudioSessionMapping.ELASTIC_MAP_REDUCE_GET_STUDIO_SESSION_MAPPING
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type GetStudioSessionMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetGetStudioSessionMappingOrStr](amazon_emr/models/enums/x_amz_target_get_studio_session_mapping.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[GetStudioSessionMappingErrorBody](amazon_emr/errors/get_studio_session_mapping_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_studio_session_mappings(x_amz_target: XAmzTargetListStudioSessionMappingsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Returns a list of all user or group session mappings for the Amazon EMR Studio specified by StudioId.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.studio_session_mapping.list_studio_session_mappings(
        XAmzTargetListStudioSessionMappings.ELASTIC_MAP_REDUCE_LIST_STUDIO_SESSION_MAPPINGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStudioSessionMappingsErrorBody
```

**Async**

```python
try:
    await async_client.studio_session_mapping.list_studio_session_mappings(
        XAmzTargetListStudioSessionMappings.ELASTIC_MAP_REDUCE_LIST_STUDIO_SESSION_MAPPINGS
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListStudioSessionMappingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetListStudioSessionMappingsOrStr](amazon_emr/models/enums/x_amz_target_list_studio_session_mappings.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListStudioSessionMappingsErrorBody](amazon_emr/errors/list_studio_session_mappings_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_studio_session_mapping(x_amz_target: XAmzTargetUpdateStudioSessionMappingOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the session policy attached to the user or group for the specified Amazon EMR Studio.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.studio_session_mapping.update_studio_session_mapping(
        XAmzTargetUpdateStudioSessionMapping.ELASTIC_MAP_REDUCE_UPDATE_STUDIO_SESSION_MAPPING
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStudioSessionMappingErrorBody
```

**Async**

```python
try:
    await async_client.studio_session_mapping.update_studio_session_mapping(
        XAmzTargetUpdateStudioSessionMapping.ELASTIC_MAP_REDUCE_UPDATE_STUDIO_SESSION_MAPPING
    )
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateStudioSessionMappingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetUpdateStudioSessionMappingOrStr](amazon_emr/models/enums/x_amz_target_update_studio_session_mapping.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[UpdateStudioSessionMappingErrorBody](amazon_emr/errors/update_studio_session_mapping_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_emr/apis/tags.py)

<details>
<summary><code>def add_tags2(x_amz_target: XAmzTargetAddTagsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds tags to an Amazon EMR resource, such as a cluster or an Amazon EMR Studio. Tags make it easier to associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation costs. For more information, see Tag Clusters.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.tags.add_tags2(XAmzTargetAddTags.ELASTIC_MAP_REDUCE_ADD_TAGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddTags2ErrorBody
```

**Async**

```python
try:
    await async_client.tags.add_tags2(XAmzTargetAddTags.ELASTIC_MAP_REDUCE_ADD_TAGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type AddTags2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetAddTagsOrStr](amazon_emr/models/enums/x_amz_target_add_tags.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[AddTags2ErrorBody](amazon_emr/errors/add_tags2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ListTagsForResourceResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the tags assigned to the resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.list_tags_for_resource("some example string")
    # TODO: Handle 'response' of type ListTagsForResourceResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of tagged resources. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListTagsForResourceResponse](amazon_emr/models/list_tags_for_resource_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListTagsForResourceErrorBody](amazon_emr/errors/list_tags_for_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ResourceNotFoundException](amazon_emr/models/resource_not_found_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_tags2(x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: RequestOptionsOrDict | None = None) -> None</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from an Amazon EMR resource, such as a cluster or Amazon EMR Studio. Tags make it easier to associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation costs. For more information, see Tag Clusters. The following example removes the stack tag with value Prod from a cluster:

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    client.tags.remove_tags2(XAmzTargetRemoveTags.ELASTIC_MAP_REDUCE_REMOVE_TAGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveTags2ErrorBody
```

**Async**

```python
try:
    await async_client.tags.remove_tags2(XAmzTargetRemoveTags.ELASTIC_MAP_REDUCE_REMOVE_TAGS)
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type RemoveTags2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>x_amz_target</code> | <code>[XAmzTargetRemoveTagsOrStr](amazon_emr/models/enums/x_amz_target_remove_tags.py)</code> | Value sent with the request. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: No content

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[RemoveTags2ErrorBody](amazon_emr/errors/remove_tags2_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400, 500 | <code>[RawError](amazon_emr/core/results.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Assigns tags to resources. A tag is a label that you assign to an Amazon Web Services resource. Each tag consists of a key and an optional value, both of which you define. Tags enable you to categorize your Amazon Web Services resources by attributes such as purpose, owner, or environment. When you have many resources of the same type, you can quickly identify a specific resource based on the tags you've assigned to it. For example, you can define a set of tags for your Amazon EMR on EKS clusters to help you track each cluster's owner and stack level. We recommend that you devise a consistent set of tag keys for each resource type. You can then search and filter the resources based on the tags that you add.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.tag_resource("some example string")
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of resources. |
| <code>body</code> | <code>[TagsRequest](amazon_emr/models/tags_request.py) \| [TagsRequestDict](amazon_emr/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[TagResourceErrorBody](amazon_emr/errors/tag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ResourceNotFoundException](amazon_emr/models/resource_not_found_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> dict[str, Any]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes tags from resources.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

**Async**

```python
try:
    response = await async_client.tags.untag_resource("some example string", ["some example string"])
    # TODO: Handle 'response' of type dict[str, Any]
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of resources. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | The tag keys of the resources. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>dict&#91;str, Any&#93;</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[UntagResourceErrorBody](amazon_emr/errors/untag_resource_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ResourceNotFoundException](amazon_emr/models/resource_not_found_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## VirtualClusters

> Source: [VirtualClusters](amazon_emr/apis/virtual_clusters.py)

<details>
<summary><code>def create_virtual_cluster(*, body: VirtualclustersRequest | VirtualclustersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> CreateVirtualClusterResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your requirements.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.virtual_clusters.create_virtual_cluster()
    # TODO: Handle 'response' of type CreateVirtualClusterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateVirtualClusterErrorBody
```

**Async**

```python
try:
    response = await async_client.virtual_clusters.create_virtual_cluster()
    # TODO: Handle 'response' of type CreateVirtualClusterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type CreateVirtualClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[VirtualclustersRequest](amazon_emr/models/virtualclusters_request.py) \| [VirtualclustersRequestDict](amazon_emr/models/virtualclusters_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[CreateVirtualClusterResponse](amazon_emr/models/create_virtual_cluster_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[CreateVirtualClusterErrorBody](amazon_emr/errors/create_virtual_cluster_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ResourceNotFoundException](amazon_emr/models/resource_not_found_exception.py)</code> |
| 429 | <code>[EksRequestThrottledException](amazon_emr/models/eks_request_throttled_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_virtual_cluster(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> DeleteVirtualClusterResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your requirements.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.virtual_clusters.delete_virtual_cluster("some example string")
    # TODO: Handle 'response' of type DeleteVirtualClusterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteVirtualClusterErrorBody
```

**Async**

```python
try:
    response = await async_client.virtual_clusters.delete_virtual_cluster("some example string")
    # TODO: Handle 'response' of type DeleteVirtualClusterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DeleteVirtualClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the virtual cluster that will be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DeleteVirtualClusterResponse](amazon_emr/models/delete_virtual_cluster_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DeleteVirtualClusterErrorBody](amazon_emr/errors/delete_virtual_cluster_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_emr/models/validation_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def describe_virtual_cluster(id_: str, *, request_options: RequestOptionsOrDict | None = None) -> DescribeVirtualClusterResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Displays detailed information about a specified virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your requirements.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.virtual_clusters.describe_virtual_cluster("some example string")
    # TODO: Handle 'response' of type DescribeVirtualClusterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeVirtualClusterErrorBody
```

**Async**

```python
try:
    response = await async_client.virtual_clusters.describe_virtual_cluster("some example string")
    # TODO: Handle 'response' of type DescribeVirtualClusterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type DescribeVirtualClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the virtual cluster that will be described. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[DescribeVirtualClusterResponse](amazon_emr/models/describe_virtual_cluster_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[DescribeVirtualClusterErrorBody](amazon_emr/errors/describe_virtual_cluster_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ResourceNotFoundException](amazon_emr/models/resource_not_found_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_virtual_clusters(*, container_provider_id: str | None = None, container_provider_type: ContainerProviderTypeOrStr | None = None, created_after: RFC3339DateTime | None = None, created_before: RFC3339DateTime | None = None, states: list[StateListVirtualClustersOrStr] | None = None, max_results: int | None = None, next_token: str | None = None, eks_access_entry_integrated: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ListVirtualClustersResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists information about the specified virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your requirements.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.virtual_clusters.list_virtual_clusters()
    # TODO: Handle 'response' of type ListVirtualClustersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVirtualClustersErrorBody
```

**Async**

```python
try:
    response = await async_client.virtual_clusters.list_virtual_clusters()
    # TODO: Handle 'response' of type ListVirtualClustersResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type ListVirtualClustersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>container_provider_id</code> | <code>str \| None</code> | The container provider ID of the virtual cluster.<br>**Default**: <code>None</code> |
| <code>container_provider_type</code> | <code>[ContainerProviderTypeOrStr](amazon_emr/models/enums/container_provider_type.py) \| None</code> | The container provider type of the virtual cluster. Amazon EKS is the only supported type as of now.<br>**Default**: <code>None</code> |
| <code>created_after</code> | <code>RFC3339DateTime \| None</code> | The date and time after which the virtual clusters are created.<br>**Default**: <code>None</code> |
| <code>created_before</code> | <code>RFC3339DateTime \| None</code> | The date and time before which the virtual clusters are created.<br>**Default**: <code>None</code> |
| <code>states</code> | <code>list&#91;[StateListVirtualClustersOrStr](amazon_emr/models/enums/state_list_virtual_clusters.py)&#93; \| None</code> | The states of the requested virtual clusters.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of virtual clusters that can be listed.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | The token for the next set of virtual clusters to return.<br>**Default**: <code>None</code> |
| <code>eks_access_entry_integrated</code> | <code>bool \| None</code> | Optional Boolean that specifies whether the operation should return the virtual clusters that have the access entry integration enabled or disabled. If not specified, the operation returns all applicable virtual clusters.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[ListVirtualClustersResponse](amazon_emr/models/list_virtual_clusters_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[ListVirtualClustersErrorBody](amazon_emr/errors/list_virtual_clusters_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_emr/models/validation_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_virtual_cluster(id_: str, *, body: VirtualclustersRequestUpdateVirtualCluster | VirtualclustersRequestUpdateVirtualClusterDict | None = None, request_options: RequestOptionsOrDict | None = None) -> UpdateVirtualClusterResponse</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a virtual cluster. Virtual cluster is a managed entity on Amazon EMR on EKS. You can create, update, describe, list and delete virtual clusters. They do not consume any additional resource in your system. A single virtual cluster maps to a single Kubernetes namespace. Given this relationship, you can model virtual clusters the same way you model Kubernetes namespaces to meet your requirements.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
try:
    response = client.virtual_clusters.update_virtual_cluster("some example string")
    # TODO: Handle 'response' of type UpdateVirtualClusterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateVirtualClusterErrorBody
```

**Async**

```python
try:
    response = await async_client.virtual_clusters.update_virtual_cluster("some example string")
    # TODO: Handle 'response' of type UpdateVirtualClusterResponse
except ApiError as e:
    ...  # TODO: Handle 'e.error' of type UpdateVirtualClusterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>id_</code> | <code>str</code> | The ID of the virtual cluster to update. |
| <code>body</code> | <code>[VirtualclustersRequestUpdateVirtualCluster](amazon_emr/models/virtualclusters_request_update_virtual_cluster.py) \| [VirtualclustersRequestUpdateVirtualClusterDict](amazon_emr/models/virtualclusters_request_update_virtual_cluster.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_emr/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**OnSuccess**: <code>[UpdateVirtualClusterResponse](amazon_emr/models/update_virtual_cluster_response.py)</code> -- Success

**OnError**: <code>[ApiError](amazon_emr/core/exceptions.py)&#91;[UpdateVirtualClusterErrorBody](amazon_emr/errors/update_virtual_cluster_error.py)&#93;</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ResourceNotFoundException](amazon_emr/models/resource_not_found_exception.py)</code> |
| 500 | <code>[EmrContainersInternalServerException](amazon_emr/models/emr_containers_internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_emr/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

