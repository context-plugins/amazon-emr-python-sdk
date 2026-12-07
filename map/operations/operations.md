<!-- Generated file — do not edit; regenerated with the SDK. -->

# Operations — operations

Accessor: `client.operations` · Source: `amazon_emr/apis/operations.py` · 33 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.operations.add_job_flow_steps

- **Route**: `POST /#AddJobFlowSteps`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def add_job_flow_steps(x_amz_target: XAmzTargetAddJobFlowStepsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddJobFlowStepsErrorBody]`
- **Error**: `AddJobFlowStepsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAddJobFlowStepsOrStr` | `amazon_emr/models/enums/x_amz_target_add_job_flow_steps.py` |
| `AddJobFlowStepsErrorBody` | `amazon_emr/errors/add_job_flow_steps_error.py` |

### client.operations.add_tags

- **Route**: `POST /#AddTags`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def add_tags(x_amz_target: XAmzTargetAddTagsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddTagsErrorBody]`
- **Error**: `AddTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAddTagsOrStr` | `amazon_emr/models/enums/x_amz_target_add_tags.py` |
| `AddTagsErrorBody` | `amazon_emr/errors/add_tags_error.py` |

### client.operations.create_persistent_app_ui

- **Route**: `POST /#CreatePersistentAppUI`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def create_persistent_app_ui(x_amz_target: XAmzTargetCreatePersistentAppUiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreatePersistentAppUiErrorBody]`
- **Error**: `CreatePersistentAppUiErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetCreatePersistentAppUiOrStr` | `amazon_emr/models/enums/x_amz_target_create_persistent_app_ui.py` |
| `CreatePersistentAppUiErrorBody` | `amazon_emr/errors/create_persistent_app_ui_error.py` |

### client.operations.describe_job_flows

- **Route**: `POST /#DescribeJobFlows`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def describe_job_flows(x_amz_target: XAmzTargetDescribeJobFlowsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeJobFlowsErrorBody]`
- **Error**: `DescribeJobFlowsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeJobFlowsOrStr` | `amazon_emr/models/enums/x_amz_target_describe_job_flows.py` |
| `DescribeJobFlowsErrorBody` | `amazon_emr/errors/describe_job_flows_error.py` |

### client.operations.describe_persistent_app_ui

- **Route**: `POST /#DescribePersistentAppUI`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def describe_persistent_app_ui(x_amz_target: XAmzTargetDescribePersistentAppUiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribePersistentAppUiErrorBody]`
- **Error**: `DescribePersistentAppUiErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribePersistentAppUiOrStr` | `amazon_emr/models/enums/x_amz_target_describe_persistent_app_ui.py` |
| `DescribePersistentAppUiErrorBody` | `amazon_emr/errors/describe_persistent_app_ui_error.py` |

### client.operations.describe_release_label

- **Route**: `POST /#DescribeReleaseLabel`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def describe_release_label(x_amz_target: XAmzTargetDescribeReleaseLabelOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DescribeReleaseLabelErrorBody]`
- **Error**: `DescribeReleaseLabelErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetDescribeReleaseLabelOrStr` | `amazon_emr/models/enums/x_amz_target_describe_release_label.py` |
| `DescribeReleaseLabelErrorBody` | `amazon_emr/errors/describe_release_label_error.py` |

### client.operations.get_block_public_access_configuration

- **Route**: `POST /#GetBlockPublicAccessConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def get_block_public_access_configuration(x_amz_target: XAmzTargetGetBlockPublicAccessConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetBlockPublicAccessConfigurationErrorBody]`
- **Error**: `GetBlockPublicAccessConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetBlockPublicAccessConfigurationOrStr` | `amazon_emr/models/enums/x_amz_target_get_block_public_access_configuration.py` |
| `GetBlockPublicAccessConfigurationErrorBody` | `amazon_emr/errors/get_block_public_access_configuration_error.py` |

### client.operations.get_cluster_session_credentials

- **Route**: `POST /#GetClusterSessionCredentials`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def get_cluster_session_credentials(x_amz_target: XAmzTargetGetClusterSessionCredentialsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetClusterSessionCredentialsErrorBody]`
- **Error**: `GetClusterSessionCredentialsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetClusterSessionCredentialsOrStr` | `amazon_emr/models/enums/x_amz_target_get_cluster_session_credentials.py` |
| `GetClusterSessionCredentialsErrorBody` | `amazon_emr/errors/get_cluster_session_credentials_error.py` |

### client.operations.get_dashboard_for_job_run

- **Route**: `GET /applications/{applicationId}/jobruns/{jobRunId}/dashboard`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_dashboard_for_job_run(application_id: str, job_run_id: str, *, attempt: int | None = None, access_system_profile_logs: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `job_run_id`
- **Params**: `application_id` — path `applicationId` · `job_run_id` — path `jobRunId` · `attempt` — query · `access_system_profile_logs` — query `accessSystemProfileLogs`
- **Returns (parsed)**: `GetDashboardForJobRunResponse`
- **Returns (raw)**: `ApiResult[GetDashboardForJobRunResponse, GetDashboardForJobRunErrorBody]`
- **Error**: `GetDashboardForJobRunErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessResourceNotFoundException` [404] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetDashboardForJobRunResponse` | `amazon_emr/models/get_dashboard_for_job_run_response.py` |
| `GetDashboardForJobRunErrorBody` | `amazon_emr/errors/get_dashboard_for_job_run_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.operations.get_managed_endpoint_session_credentials

- **Route**: `POST /virtualclusters/{virtualClusterIdentifier}/endpoints/{endpointIdentifier}/credentials`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_endpoints_api`
- **Signature**: `def get_managed_endpoint_session_credentials(endpoint_identifier: str, virtual_cluster_identifier: str, *, body: VirtualclustersEndpointsCredentialsRequest | VirtualclustersEndpointsCredentialsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `endpoint_identifier`, `virtual_cluster_identifier`
- **Params**: `endpoint_identifier` — path `endpointIdentifier` · `virtual_cluster_identifier` — path `virtualClusterIdentifier` · `body` — JSON body
- **Returns (parsed)**: `GetManagedEndpointSessionCredentialsResponse`
- **Returns (raw)**: `ApiResult[GetManagedEndpointSessionCredentialsResponse, GetManagedEndpointSessionCredentialsErrorBody]`
- **Error**: `GetManagedEndpointSessionCredentialsErrorBody` — **Case A (typed)**
- **Error arms**: `RequestThrottledException` [400] · `EmrContainersInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `VirtualclustersEndpointsCredentialsRequest` | `amazon_emr/models/virtualclusters_endpoints_credentials_request.py` |
| `VirtualclustersEndpointsCredentialsRequestDict` | `amazon_emr/models/virtualclusters_endpoints_credentials_request.py` |
| `GetManagedEndpointSessionCredentialsResponse` | `amazon_emr/models/get_managed_endpoint_session_credentials_response.py` |
| `GetManagedEndpointSessionCredentialsErrorBody` | `amazon_emr/errors/get_managed_endpoint_session_credentials_error.py` |
| `RequestThrottledException` | `amazon_emr/models/request_throttled_exception.py` |
| `EmrContainersInternalServerException` | `amazon_emr/models/emr_containers_internal_server_exception.py` |

### client.operations.get_on_cluster_app_ui_presigned_url

- **Route**: `POST /#GetOnClusterAppUIPresignedURL`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def get_on_cluster_app_ui_presigned_url(x_amz_target: XAmzTargetAmazonEmrOperationsApiOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetOnClusterAppUiPresignedUrlErrorBody]`
- **Error**: `GetOnClusterAppUiPresignedUrlErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetAmazonEmrOperationsApiOrStr` | `amazon_emr/models/enums/x_amz_target_amazon_emr_operations_api.py` |
| `GetOnClusterAppUiPresignedUrlErrorBody` | `amazon_emr/errors/get_on_cluster_app_ui_presigned_url_error.py` |

### client.operations.get_persistent_app_ui_presigned_url

- **Route**: `POST /#GetPersistentAppUIPresignedURL`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def get_persistent_app_ui_presigned_url(x_amz_target: XAmzTargetGetPersistentAppUiPresignedUrlOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetPersistentAppUiPresignedUrlErrorBody]`
- **Error**: `GetPersistentAppUiPresignedUrlErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetPersistentAppUiPresignedUrlOrStr` | `amazon_emr/models/enums/x_amz_target_get_persistent_app_ui_presigned_url.py` |
| `GetPersistentAppUiPresignedUrlErrorBody` | `amazon_emr/errors/get_persistent_app_ui_presigned_url_error.py` |

### client.operations.get_resource_dashboard

- **Route**: `GET /applications/{applicationId}/dashboard`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_resource_dashboard(application_id: str, resource_id: str, resource_type: str, *, access_system_profile_logs: bool | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `resource_id`, `resource_type`
- **Params**: `application_id` — path `applicationId` · `resource_id` — query `resourceId` · `resource_type` — query `resourceType` · `access_system_profile_logs` — query `accessSystemProfileLogs`
- **Returns (parsed)**: `GetResourceDashboardResponse`
- **Returns (raw)**: `ApiResult[GetResourceDashboardResponse, GetResourceDashboardErrorBody]`
- **Error**: `GetResourceDashboardErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessResourceNotFoundException` [404] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetResourceDashboardResponse` | `amazon_emr/models/get_resource_dashboard_response.py` |
| `GetResourceDashboardErrorBody` | `amazon_emr/errors/get_resource_dashboard_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.operations.get_session_endpoint2

- **Route**: `POST /#GetSessionEndpoint`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def get_session_endpoint2(x_amz_target: XAmzTargetGetSessionEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSessionEndpoint2ErrorBody]`
- **Error**: `GetSessionEndpoint2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetGetSessionEndpointOrStr` | `amazon_emr/models/enums/x_amz_target_get_session_endpoint.py` |
| `GetSessionEndpoint2ErrorBody` | `amazon_emr/errors/get_session_endpoint2_error.py` |

### client.operations.get_session_endpoint_amazon_emr_operations_api

- **Route**: `GET /applications/{applicationId}/sessions/{sessionId}/endpoint`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_session_endpoint_amazon_emr_operations_api(application_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `session_id`
- **Params**: `application_id` — path `applicationId` · `session_id` — path `sessionId`
- **Returns (parsed)**: `GetSessionEndpointResponse`
- **Returns (raw)**: `ApiResult[GetSessionEndpointResponse, GetSessionEndpointAmazonEmrOperationsApiErrorBody]`
- **Error**: `GetSessionEndpointAmazonEmrOperationsApiErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessResourceNotFoundException` [404] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `GetSessionEndpointResponse` | `amazon_emr/models/get_session_endpoint_response.py` |
| `GetSessionEndpointAmazonEmrOperationsApiErrorBody` | `amazon_emr/errors/get_session_endpoint_amazon_emr_operations_api_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.operations.list_bootstrap_actions

- **Route**: `POST /#ListBootstrapActions`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def list_bootstrap_actions(x_amz_target: XAmzTargetListBootstrapActionsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListBootstrapActionsErrorBody]`
- **Error**: `ListBootstrapActionsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListBootstrapActionsOrStr` | `amazon_emr/models/enums/x_amz_target_list_bootstrap_actions.py` |
| `ListBootstrapActionsErrorBody` | `amazon_emr/errors/list_bootstrap_actions_error.py` |

### client.operations.list_instances

- **Route**: `POST /#ListInstances`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def list_instances(x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListInstancesErrorBody]`
- **Error**: `ListInstancesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListInstancesOrStr` | `amazon_emr/models/enums/x_amz_target_list_instances.py` |
| `ListInstancesErrorBody` | `amazon_emr/errors/list_instances_error.py` |

### client.operations.list_job_run_attempts

- **Route**: `GET /applications/{applicationId}/jobruns/{jobRunId}/attempts`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_job_run_attempts(application_id: str, job_run_id: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`, `job_run_id`
- **Params**: `application_id` — path `applicationId` · `job_run_id` — path `jobRunId` · `next_token` — query `nextToken` · `max_results` — query `maxResults`
- **Returns (parsed)**: `ListJobRunAttemptsResponse`
- **Returns (raw)**: `ApiResult[ListJobRunAttemptsResponse, ListJobRunAttemptsErrorBody]`
- **Error**: `ListJobRunAttemptsErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessResourceNotFoundException` [404] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `ListJobRunAttemptsResponse` | `amazon_emr/models/list_job_run_attempts_response.py` |
| `ListJobRunAttemptsErrorBody` | `amazon_emr/errors/list_job_run_attempts_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.operations.list_release_labels

- **Route**: `POST /#ListReleaseLabels`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def list_release_labels(x_amz_target: XAmzTargetListReleaseLabelsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListReleaseLabelsErrorBody]`
- **Error**: `ListReleaseLabelsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListReleaseLabelsOrStr` | `amazon_emr/models/enums/x_amz_target_list_release_labels.py` |
| `ListReleaseLabelsErrorBody` | `amazon_emr/errors/list_release_labels_error.py` |

### client.operations.list_supported_instance_types

- **Route**: `POST /#ListSupportedInstanceTypes`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def list_supported_instance_types(x_amz_target: XAmzTargetListSupportedInstanceTypesOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSupportedInstanceTypesErrorBody]`
- **Error**: `ListSupportedInstanceTypesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetListSupportedInstanceTypesOrStr` | `amazon_emr/models/enums/x_amz_target_list_supported_instance_types.py` |
| `ListSupportedInstanceTypesErrorBody` | `amazon_emr/errors/list_supported_instance_types_error.py` |

### client.operations.put_auto_scaling_policy

- **Route**: `POST /#PutAutoScalingPolicy`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def put_auto_scaling_policy(x_amz_target: XAmzTargetPutAutoScalingPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetPutAutoScalingPolicyOrStr` | `amazon_emr/models/enums/x_amz_target_put_auto_scaling_policy.py` |

### client.operations.put_block_public_access_configuration

- **Route**: `POST /#PutBlockPublicAccessConfiguration`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def put_block_public_access_configuration(x_amz_target: XAmzTargetPutBlockPublicAccessConfigurationOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutBlockPublicAccessConfigurationErrorBody]`
- **Error**: `PutBlockPublicAccessConfigurationErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetPutBlockPublicAccessConfigurationOrStr` | `amazon_emr/models/enums/x_amz_target_put_block_public_access_configuration.py` |
| `PutBlockPublicAccessConfigurationErrorBody` | `amazon_emr/errors/put_block_public_access_configuration_error.py` |

### client.operations.remove_auto_scaling_policy

- **Route**: `POST /#RemoveAutoScalingPolicy`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def remove_auto_scaling_policy(x_amz_target: XAmzTargetRemoveAutoScalingPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RawError]`
- **Error**: `RawError` — **Case B**

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveAutoScalingPolicyOrStr` | `amazon_emr/models/enums/x_amz_target_remove_auto_scaling_policy.py` |

### client.operations.remove_tags

- **Route**: `POST /#RemoveTags`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def remove_tags(x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveTagsErrorBody]`
- **Error**: `RemoveTagsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRemoveTagsOrStr` | `amazon_emr/models/enums/x_amz_target_remove_tags.py` |
| `RemoveTagsErrorBody` | `amazon_emr/errors/remove_tags_error.py` |

### client.operations.run_job_flow2

- **Route**: `POST /#RunJobFlow`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def run_job_flow2(x_amz_target: XAmzTargetRunJobFlowOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RunJobFlow2ErrorBody]`
- **Error**: `RunJobFlow2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetRunJobFlowOrStr` | `amazon_emr/models/enums/x_amz_target_run_job_flow.py` |
| `RunJobFlow2ErrorBody` | `amazon_emr/errors/run_job_flow2_error.py` |

### client.operations.set_keep_job_flow_alive_when_no_steps

- **Route**: `POST /#SetKeepJobFlowAliveWhenNoSteps`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def set_keep_job_flow_alive_when_no_steps(x_amz_target: XAmzTargetSetKeepJobFlowAliveWhenNoStepsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetKeepJobFlowAliveWhenNoStepsErrorBody]`
- **Error**: `SetKeepJobFlowAliveWhenNoStepsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetKeepJobFlowAliveWhenNoStepsOrStr` | `amazon_emr/models/enums/x_amz_target_set_keep_job_flow_alive_when_no_steps.py` |
| `SetKeepJobFlowAliveWhenNoStepsErrorBody` | `amazon_emr/errors/set_keep_job_flow_alive_when_no_steps_error.py` |

### client.operations.set_termination_protection

- **Route**: `POST /#SetTerminationProtection`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def set_termination_protection(x_amz_target: XAmzTargetSetTerminationProtectionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetTerminationProtectionErrorBody]`
- **Error**: `SetTerminationProtectionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetTerminationProtectionOrStr` | `amazon_emr/models/enums/x_amz_target_set_termination_protection.py` |
| `SetTerminationProtectionErrorBody` | `amazon_emr/errors/set_termination_protection_error.py` |

### client.operations.set_unhealthy_node_replacement

- **Route**: `POST /#SetUnhealthyNodeReplacement`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def set_unhealthy_node_replacement(x_amz_target: XAmzTargetSetUnhealthyNodeReplacementOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetUnhealthyNodeReplacementErrorBody]`
- **Error**: `SetUnhealthyNodeReplacementErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetUnhealthyNodeReplacementOrStr` | `amazon_emr/models/enums/x_amz_target_set_unhealthy_node_replacement.py` |
| `SetUnhealthyNodeReplacementErrorBody` | `amazon_emr/errors/set_unhealthy_node_replacement_error.py` |

### client.operations.set_visible_to_all_users

- **Route**: `POST /#SetVisibleToAllUsers`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def set_visible_to_all_users(x_amz_target: XAmzTargetSetVisibleToAllUsersOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, SetVisibleToAllUsersErrorBody]`
- **Error**: `SetVisibleToAllUsersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetSetVisibleToAllUsersOrStr` | `amazon_emr/models/enums/x_amz_target_set_visible_to_all_users.py` |
| `SetVisibleToAllUsersErrorBody` | `amazon_emr/errors/set_visible_to_all_users_error.py` |

### client.operations.start_application

- **Route**: `POST /applications/{applicationId}/start`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def start_application(application_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StartApplicationErrorBody]`
- **Error**: `StartApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `ServiceQuotaExceededException` [402] · `EmrServerlessResourceNotFoundException` [404] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StartApplicationErrorBody` | `amazon_emr/errors/start_application_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `ServiceQuotaExceededException` | `amazon_emr/models/service_quota_exceeded_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.operations.stop_application

- **Route**: `POST /applications/{applicationId}/stop`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def stop_application(application_id: str, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `application_id`
- **Params**: `application_id` — path `applicationId`
- **Returns (parsed)**: `dict[str, Any]`
- **Returns (raw)**: `ApiResult[dict[str, Any], StopApplicationErrorBody]`
- **Error**: `StopApplicationErrorBody` — **Case A (typed)**
- **Error arms**: `EmrServerlessValidationException` [400] · `EmrServerlessResourceNotFoundException` [404] · `EmrServerlessInternalServerException` [500] · `RawError` [anything unmapped]

| Type | Source |
| --- | --- |
| `StopApplicationErrorBody` | `amazon_emr/errors/stop_application_error.py` |
| `EmrServerlessValidationException` | `amazon_emr/models/emr_serverless_validation_exception.py` |
| `EmrServerlessResourceNotFoundException` | `amazon_emr/models/emr_serverless_resource_not_found_exception.py` |
| `EmrServerlessInternalServerException` | `amazon_emr/models/emr_serverless_internal_server_exception.py` |

### client.operations.terminate_job_flows

- **Route**: `POST /#TerminateJobFlows`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def terminate_job_flows(x_amz_target: XAmzTargetTerminateJobFlowsOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TerminateJobFlowsErrorBody]`
- **Error**: `TerminateJobFlowsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTerminateJobFlowsOrStr` | `amazon_emr/models/enums/x_amz_target_terminate_job_flows.py` |
| `TerminateJobFlowsErrorBody` | `amazon_emr/errors/terminate_job_flows_error.py` |

### client.operations.terminate_session

- **Route**: `POST /#TerminateSession`
- **Auth**: `sigv4`
- **Server**: `default_amazon_emr_auto_termination_policy_api`
- **Signature**: `def terminate_session(x_amz_target: XAmzTargetTerminateSessionOrStr, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `x_amz_target`
- **Params**: `x_amz_target` — header `X-Amz-Target`
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TerminateSessionErrorBody]`
- **Error**: `TerminateSessionErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `XAmzTargetTerminateSessionOrStr` | `amazon_emr/models/enums/x_amz_target_terminate_session.py` |
| `TerminateSessionErrorBody` | `amazon_emr/errors/terminate_session_error.py` |

