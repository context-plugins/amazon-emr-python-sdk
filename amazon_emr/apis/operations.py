from __future__ import annotations

from typing import Any
from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    async_json_decoder,
    empty_response,
    json_body,
    json_decoder,
    param,
    raw_error_response,
    unwrap,
)
from ..errors.add_job_flow_steps_error import AddJobFlowStepsErrorBody, add_job_flow_steps_error_mapper
from ..errors.add_tags_error import AddTagsErrorBody, add_tags_error_mapper
from ..errors.create_persistent_app_ui_error import (
    CreatePersistentAppUiErrorBody,
    create_persistent_app_ui_error_mapper,
)
from ..errors.describe_job_flows_error import DescribeJobFlowsErrorBody, describe_job_flows_error_mapper
from ..errors.describe_persistent_app_ui_error import (
    DescribePersistentAppUiErrorBody,
    describe_persistent_app_ui_error_mapper,
)
from ..errors.describe_release_label_error import DescribeReleaseLabelErrorBody, describe_release_label_error_mapper
from ..errors.get_block_public_access_configuration_error import (
    GetBlockPublicAccessConfigurationErrorBody,
    get_block_public_access_configuration_error_mapper,
)
from ..errors.get_cluster_session_credentials_error import (
    GetClusterSessionCredentialsErrorBody,
    get_cluster_session_credentials_error_mapper,
)
from ..errors.get_dashboard_for_job_run_error import (
    GetDashboardForJobRunErrorBody,
    get_dashboard_for_job_run_error_mapper,
)
from ..errors.get_managed_endpoint_session_credentials_error import (
    GetManagedEndpointSessionCredentialsErrorBody,
    get_managed_endpoint_session_credentials_error_mapper,
)
from ..errors.get_on_cluster_app_ui_presigned_url_error import (
    GetOnClusterAppUiPresignedUrlErrorBody,
    get_on_cluster_app_ui_presigned_url_error_mapper,
)
from ..errors.get_persistent_app_ui_presigned_url_error import (
    GetPersistentAppUiPresignedUrlErrorBody,
    get_persistent_app_ui_presigned_url_error_mapper,
)
from ..errors.get_resource_dashboard_error import GetResourceDashboardErrorBody, get_resource_dashboard_error_mapper
from ..errors.get_session_endpoint2_error import GetSessionEndpoint2ErrorBody, get_session_endpoint2_error_mapper
from ..errors.get_session_endpoint_amazon_emr_operations_api_error import (
    GetSessionEndpointAmazonEmrOperationsApiErrorBody,
    get_session_endpoint_amazon_emr_operations_api_error_mapper,
)
from ..errors.list_bootstrap_actions_error import ListBootstrapActionsErrorBody, list_bootstrap_actions_error_mapper
from ..errors.list_instances_error import ListInstancesErrorBody, list_instances_error_mapper
from ..errors.list_job_run_attempts_error import ListJobRunAttemptsErrorBody, list_job_run_attempts_error_mapper
from ..errors.list_release_labels_error import ListReleaseLabelsErrorBody, list_release_labels_error_mapper
from ..errors.list_supported_instance_types_error import (
    ListSupportedInstanceTypesErrorBody,
    list_supported_instance_types_error_mapper,
)
from ..errors.put_block_public_access_configuration_error import (
    PutBlockPublicAccessConfigurationErrorBody,
    put_block_public_access_configuration_error_mapper,
)
from ..errors.remove_tags_error import RemoveTagsErrorBody, remove_tags_error_mapper
from ..errors.run_job_flow2_error import RunJobFlow2ErrorBody, run_job_flow2_error_mapper
from ..errors.set_keep_job_flow_alive_when_no_steps_error import (
    SetKeepJobFlowAliveWhenNoStepsErrorBody,
    set_keep_job_flow_alive_when_no_steps_error_mapper,
)
from ..errors.set_termination_protection_error import (
    SetTerminationProtectionErrorBody,
    set_termination_protection_error_mapper,
)
from ..errors.set_unhealthy_node_replacement_error import (
    SetUnhealthyNodeReplacementErrorBody,
    set_unhealthy_node_replacement_error_mapper,
)
from ..errors.set_visible_to_all_users_error import SetVisibleToAllUsersErrorBody, set_visible_to_all_users_error_mapper
from ..errors.start_application_error import StartApplicationErrorBody, start_application_error_mapper
from ..errors.stop_application_error import StopApplicationErrorBody, stop_application_error_mapper
from ..errors.terminate_job_flows_error import TerminateJobFlowsErrorBody, terminate_job_flows_error_mapper
from ..errors.terminate_session_error import TerminateSessionErrorBody, terminate_session_error_mapper
from ..models.enums.x_amz_target_add_job_flow_steps import XAmzTargetAddJobFlowStepsOrStr
from ..models.enums.x_amz_target_add_tags import XAmzTargetAddTagsOrStr
from ..models.enums.x_amz_target_amazon_emr_operations_api import XAmzTargetAmazonEmrOperationsApiOrStr
from ..models.enums.x_amz_target_create_persistent_app_ui import XAmzTargetCreatePersistentAppUiOrStr
from ..models.enums.x_amz_target_describe_job_flows import XAmzTargetDescribeJobFlowsOrStr
from ..models.enums.x_amz_target_describe_persistent_app_ui import XAmzTargetDescribePersistentAppUiOrStr
from ..models.enums.x_amz_target_describe_release_label import XAmzTargetDescribeReleaseLabelOrStr
from ..models.enums.x_amz_target_get_block_public_access_configuration import (
    XAmzTargetGetBlockPublicAccessConfigurationOrStr,
)
from ..models.enums.x_amz_target_get_cluster_session_credentials import XAmzTargetGetClusterSessionCredentialsOrStr
from ..models.enums.x_amz_target_get_persistent_app_ui_presigned_url import (
    XAmzTargetGetPersistentAppUiPresignedUrlOrStr,
)
from ..models.enums.x_amz_target_get_session_endpoint import XAmzTargetGetSessionEndpointOrStr
from ..models.enums.x_amz_target_list_bootstrap_actions import XAmzTargetListBootstrapActionsOrStr
from ..models.enums.x_amz_target_list_instances import XAmzTargetListInstancesOrStr
from ..models.enums.x_amz_target_list_release_labels import XAmzTargetListReleaseLabelsOrStr
from ..models.enums.x_amz_target_list_supported_instance_types import XAmzTargetListSupportedInstanceTypesOrStr
from ..models.enums.x_amz_target_put_auto_scaling_policy import XAmzTargetPutAutoScalingPolicyOrStr
from ..models.enums.x_amz_target_put_block_public_access_configuration import (
    XAmzTargetPutBlockPublicAccessConfigurationOrStr,
)
from ..models.enums.x_amz_target_remove_auto_scaling_policy import XAmzTargetRemoveAutoScalingPolicyOrStr
from ..models.enums.x_amz_target_remove_tags import XAmzTargetRemoveTagsOrStr
from ..models.enums.x_amz_target_run_job_flow import XAmzTargetRunJobFlowOrStr
from ..models.enums.x_amz_target_set_keep_job_flow_alive_when_no_steps import (
    XAmzTargetSetKeepJobFlowAliveWhenNoStepsOrStr,
)
from ..models.enums.x_amz_target_set_termination_protection import XAmzTargetSetTerminationProtectionOrStr
from ..models.enums.x_amz_target_set_unhealthy_node_replacement import XAmzTargetSetUnhealthyNodeReplacementOrStr
from ..models.enums.x_amz_target_set_visible_to_all_users import XAmzTargetSetVisibleToAllUsersOrStr
from ..models.enums.x_amz_target_terminate_job_flows import XAmzTargetTerminateJobFlowsOrStr
from ..models.enums.x_amz_target_terminate_session import XAmzTargetTerminateSessionOrStr
from ..models.get_dashboard_for_job_run_response import GetDashboardForJobRunResponse
from ..models.get_managed_endpoint_session_credentials_response import GetManagedEndpointSessionCredentialsResponse
from ..models.get_resource_dashboard_response import GetResourceDashboardResponse
from ..models.get_session_endpoint_response import GetSessionEndpointResponse
from ..models.list_job_run_attempts_response import ListJobRunAttemptsResponse
from ..models.virtualclusters_endpoints_credentials_request import (
    VirtualclustersEndpointsCredentialsRequest,
    VirtualclustersEndpointsCredentialsRequestDict,
)
from ..server.server import Server


class Operations:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = OperationsWithRawResponse(client, server, auth)

    def add_job_flow_steps(
        self, x_amz_target: XAmzTargetAddJobFlowStepsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """AddJobFlowSteps adds new steps to a running cluster. A maximum of 256 steps are allowed in each job flow. If
        your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to
        process your data. You can bypass the 256-step limitation in various ways, including using SSH to connect to the
        master node and submitting queries directly to the software running on the master node, such as Hive and Hadoop.
        A step specifies the location of a JAR file stored either on the master node of the cluster or in Amazon S3.
        Each step is performed by the main function of the main class of the JAR file. The main class can be specified
        either in the manifest of the JAR or by using the MainFunction parameter of the step. Amazon EMR executes each
        step in the order listed. For a step to be considered complete, the main function must exit with a zero exit
        code and all Hadoop jobs started while the step was running must have completed and run successfully. You can
        only add steps to a cluster that is in one of the following states: STARTING, BOOTSTRAPPING, RUNNING, or
        WAITING. The string values passed into HadoopJarStep object cannot exceed a total of 10240 charact

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_job_flow_steps(x_amz_target, request_options=request_options))

    def add_tags(
        self, x_amz_target: XAmzTargetAddTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Adds tags to an Amazon EMR resource, such as a cluster or an Amazon EMR Studio. Tags make it easier to
        associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation
        costs. For more information, see Tag Clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.add_tags(x_amz_target, request_options=request_options))

    def create_persistent_app_ui(
        self, x_amz_target: XAmzTargetCreatePersistentAppUiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates a persistent application user interface.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_persistent_app_ui(x_amz_target, request_options=request_options))

    def describe_job_flows(
        self, x_amz_target: XAmzTargetDescribeJobFlowsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """This API is no longer supported and will eventually be removed. We recommend you use ListClusters,
        DescribeCluster, ListSteps, ListInstanceGroups and ListBootstrapActions instead. DescribeJobFlows returns a list
        of job flows that match all of the supplied parameters. The parameters can include a list of job flow IDs, job
        flow states, and restrictions on job flow creation date and time. Regardless of supplied parameters, only job
        flows created within the last two months are returned. If no parameters are supplied, then job flows matching
        either of the following criteria are returned: Job flows created and completed in the last two weeks Job flows
        created within the last two months that are in one of the following states: RUNNING, WAITING, SHUTTING_DOWN,
        STARTING Amazon EMR can return a maximum of 512 job flow descriptions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_job_flows(x_amz_target, request_options=request_options))

    def describe_persistent_app_ui(
        self,
        x_amz_target: XAmzTargetDescribePersistentAppUiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a persistent application user interface.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_persistent_app_ui(x_amz_target, request_options=request_options))

    def describe_release_label(
        self, x_amz_target: XAmzTargetDescribeReleaseLabelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides Amazon EMR release label details, such as the releases available the Region where the API request is
        run, and the available applications for a specific Amazon EMR release label. Can also list Amazon EMR releases
        that support a specified version of Spark.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_release_label(x_amz_target, request_options=request_options))

    def get_block_public_access_configuration(
        self,
        x_amz_target: XAmzTargetGetBlockPublicAccessConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the Amazon EMR block public access configuration for your Amazon Web Services account in the current
        Region. For more information see Configure Block Public Access for Amazon EMR in the Amazon EMR Management
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_block_public_access_configuration(x_amz_target, request_options=request_options)
        )

    def get_cluster_session_credentials(
        self,
        x_amz_target: XAmzTargetGetClusterSessionCredentialsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Provides temporary, HTTP basic credentials that are associated with a given runtime IAM role and used by a
        cluster with fine-grained access control activated. You can use these credentials to connect to cluster
        endpoints that support username and password authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_cluster_session_credentials(x_amz_target, request_options=request_options)
        )

    def get_dashboard_for_job_run(
        self,
        application_id: str,
        job_run_id: str,
        *,
        attempt: int | None = None,
        access_system_profile_logs: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetDashboardForJobRunResponse:
        """Creates and returns a URL that you can use to access the application UIs for a job run. For jobs in a running
        state, the application UI is a live user interface such as the Spark or Tez web UI. For completed jobs, the
        application UI is a persistent application user interface such as the Spark History Server or persistent Tez UI.
        The URL is valid for one hour after you generate it. To access the application UI after that hour elapses, you
        must invoke the API again to generate a new URL.

        Args:
            application_id: The ID of the application.
            job_run_id: The ID of the job run.
            attempt: An optimal parameter that indicates the amount of attempts for the job. If not specified, this
                value defaults to the attempt of the latest job.
            access_system_profile_logs: Allows access to system profile logs for Lake Formation-enabled jobs. Default is
                false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_dashboard_for_job_run(
                application_id,
                job_run_id,
                attempt=attempt,
                access_system_profile_logs=access_system_profile_logs,
                request_options=request_options,
            ),
        )

    def get_managed_endpoint_session_credentials(
        self,
        endpoint_identifier: str,
        virtual_cluster_identifier: str,
        *,
        body: VirtualclustersEndpointsCredentialsRequest | VirtualclustersEndpointsCredentialsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetManagedEndpointSessionCredentialsResponse:
        """Generate a session token to connect to a managed endpoint.

        Args:
            endpoint_identifier: The ARN of the managed endpoint for which the request is submitted.
            virtual_cluster_identifier: The ARN of the Virtual Cluster which the Managed Endpoint belongs to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException RequestThrottledException; ResourceNotFoundException; ValidationException
                ``error`` is ``RequestThrottledException | EmrContainersInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_managed_endpoint_session_credentials(
                endpoint_identifier, virtual_cluster_identifier, body=body, request_options=request_options
            ),
        )

    def get_on_cluster_app_ui_presigned_url(
        self,
        x_amz_target: XAmzTargetAmazonEmrOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """The presigned URL properties for the cluster's application user interface.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_on_cluster_app_ui_presigned_url(x_amz_target, request_options=request_options)
        )

    def get_persistent_app_ui_presigned_url(
        self,
        x_amz_target: XAmzTargetGetPersistentAppUiPresignedUrlOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """The presigned URL properties for the cluster's application user interface.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.get_persistent_app_ui_presigned_url(x_amz_target, request_options=request_options)
        )

    def get_resource_dashboard(
        self,
        application_id: str,
        resource_id: str,
        resource_type: str,
        *,
        access_system_profile_logs: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> GetResourceDashboardResponse:
        """Returns a URL that you can use to access the application UIs for a specified resource, such as a session. For
        resources in a running state, the application UI is a live user interface such as the Spark web UI. For
        terminated resources, the application UI is a persistent application user interface such as the Spark History
        Server. The URL is valid for one hour after you generate it. To access the application UI after that hour
        elapses, you must invoke the API again to generate a new URL.

        Args:
            application_id: The ID of the application that the resource belongs to.
            resource_id: The ID of the resource.
            resource_type: The type of resource to access the dashboard for. Currently, only Session is supported.
            access_system_profile_logs: Allows access to system profile logs for Lake Formation-enabled sessions.
                Default is false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_resource_dashboard(
                application_id,
                resource_id,
                resource_type,
                access_system_profile_logs=access_system_profile_logs,
                request_options=request_options,
            ),
        )

    def get_session_endpoint2(
        self, x_amz_target: XAmzTargetGetSessionEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Returns the Spark Connect endpoint URL and a time-limited authentication token for the specified session. Use
        the endpoint and token to connect a PySpark client to the session. Call this operation again when the token
        expires to obtain a new one.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_session_endpoint2(x_amz_target, request_options=request_options))

    def get_session_endpoint_amazon_emr_operations_api(
        self, application_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> GetSessionEndpointResponse:
        """Returns the session endpoint URL and a time-limited authentication token for the specified session. Use the
        endpoint and token to connect a client to the session. Call this operation again when the authentication token
        expires to obtain a new token.

        Args:
            application_id: The ID of the application that the session belongs to.
            session_id: The ID of the session.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.get_session_endpoint_amazon_emr_operations_api(
                application_id, session_id, request_options=request_options
            ),
        )

    def list_bootstrap_actions(
        self, x_amz_target: XAmzTargetListBootstrapActionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides information about the bootstrap actions associated with a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_bootstrap_actions(x_amz_target, request_options=request_options))

    def list_instances(
        self, x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Provides information for all active Amazon EC2 instances and Amazon EC2 instances terminated in the last 30
        days, up to a maximum of 2,000. Amazon EC2 instances in any of the following states are considered active:
        AWAITING_FULFILLMENT, PROVISIONING, BOOTSTRAPPING, RUNNING.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_instances(x_amz_target, request_options=request_options))

    def list_job_run_attempts(
        self,
        application_id: str,
        job_run_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ListJobRunAttemptsResponse:
        """Lists all attempt of a job run.

        Args:
            application_id: The ID of the application for which to list job runs.
            job_run_id: The ID of the job run to list.
            next_token: The token for the next set of job run attempt results.
            max_results: The maximum number of job run attempts to list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            self._with_raw_response.list_job_run_attempts(
                application_id,
                job_run_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    def list_release_labels(
        self, x_amz_target: XAmzTargetListReleaseLabelsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Retrieves release labels of Amazon EMR services in the Region where the API is called.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.list_release_labels(x_amz_target, request_options=request_options))

    def list_supported_instance_types(
        self,
        x_amz_target: XAmzTargetListSupportedInstanceTypesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """A list of the instance types that Amazon EMR supports. You can filter the list by Amazon Web Services Region
        and Amazon EMR release.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.list_supported_instance_types(x_amz_target, request_options=request_options)
        )

    def put_auto_scaling_policy(
        self, x_amz_target: XAmzTargetPutAutoScalingPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Creates or updates an automatic scaling policy for a core instance group or task instance group in an Amazon
        EMR cluster. The automatic scaling policy defines how an instance group dynamically adds and terminates Amazon
        EC2 instances in response to the value of a CloudWatch metric.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.put_auto_scaling_policy(x_amz_target, request_options=request_options))

    def put_block_public_access_configuration(
        self,
        x_amz_target: XAmzTargetPutBlockPublicAccessConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates an Amazon EMR block public access configuration for your Amazon Web Services account in
        the current Region. For more information see Configure Block Public Access for Amazon EMR in the Amazon EMR
        Management Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.put_block_public_access_configuration(x_amz_target, request_options=request_options)
        )

    def remove_auto_scaling_policy(
        self,
        x_amz_target: XAmzTargetRemoveAutoScalingPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Removes an automatic scaling policy from a specified instance group within an Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.remove_auto_scaling_policy(x_amz_target, request_options=request_options))

    def remove_tags(
        self, x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags from an Amazon EMR resource, such as a cluster or Amazon EMR Studio. Tags make it easier to
        associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation
        costs. For more information, see Tag Clusters. The following example removes the stack tag with value Prod from
        a cluster:

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.remove_tags(x_amz_target, request_options=request_options))

    def run_job_flow2(
        self, x_amz_target: XAmzTargetRunJobFlowOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """RunJobFlow creates and starts running a new cluster (job flow). The cluster runs the steps specified. After
        the steps complete, the cluster stops and the HDFS partition is lost. To prevent loss of data, configure the
        last step of the job flow to store results in Amazon S3. If the JobFlowInstancesConfig
        KeepJobFlowAliveWhenNoSteps parameter is set to TRUE, the cluster transitions to the WAITING state rather than
        shutting down after the steps have completed. For additional protection, you can set the JobFlowInstancesConfig
        TerminationProtected parameter to TRUE to lock the cluster and prevent it from being terminated by API call,
        user intervention, or in the event of a job flow error. A maximum of 256 steps are allowed in each job flow. If
        your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to
        process your data. You can bypass the 256-step limitation in various ways, including using the SSH shell to
        connect to the master node and submitting queries directly to the software running on the master node, such as
        Hive and Hadoop. For long-running clusters, we recommend that you periodically store your results. The instance
        fleets co

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.run_job_flow2(x_amz_target, request_options=request_options))

    def set_keep_job_flow_alive_when_no_steps(
        self,
        x_amz_target: XAmzTargetSetKeepJobFlowAliveWhenNoStepsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """You can use the SetKeepJobFlowAliveWhenNoSteps to configure a cluster (job flow) to terminate after the step
        execution, i.e., all your steps are executed. If you want a transient cluster that shuts down after the last of
        the current executing steps are completed, you can configure SetKeepJobFlowAliveWhenNoSteps to false. If you
        want a long running cluster, configure SetKeepJobFlowAliveWhenNoSteps to true. For more information, see
        Managing Cluster Termination in the Amazon EMR Management Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.set_keep_job_flow_alive_when_no_steps(x_amz_target, request_options=request_options)
        )

    def set_termination_protection(
        self,
        x_amz_target: XAmzTargetSetTerminationProtectionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """SetTerminationProtection locks a cluster (job flow) so the Amazon EC2 instances in the cluster cannot be
        terminated by user intervention, an API call, or in the event of a job-flow error. The cluster still terminates
        upon successful completion of the job flow. Calling SetTerminationProtection on a cluster is similar to calling
        the Amazon EC2 DisableAPITermination API on all Amazon EC2 instances in a cluster. SetTerminationProtection is
        used to prevent accidental termination of a cluster and to ensure that in the event of an error, the instances
        persist so that you can recover any data stored in their ephemeral instance storage. To terminate a cluster that
        has been locked by setting SetTerminationProtection to true, you must first unlock the job flow by a subsequent
        call to SetTerminationProtection in which you set the value to false. For more information, see Managing Cluster
        Termination in the Amazon EMR Management Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_termination_protection(x_amz_target, request_options=request_options))

    def set_unhealthy_node_replacement(
        self,
        x_amz_target: XAmzTargetSetUnhealthyNodeReplacementOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Specify whether to enable unhealthy node replacement, which lets Amazon EMR gracefully replace core nodes on
        a cluster if any nodes become unhealthy. For example, a node becomes unhealthy if disk usage is above 90%. If
        unhealthy node replacement is on and TerminationProtected are off, Amazon EMR immediately terminates the
        unhealthy core nodes. To use unhealthy node replacement and retain unhealthy core nodes, use to turn on
        termination protection. In such cases, Amazon EMR adds the unhealthy nodes to a denylist, reducing job
        interruptions and failures. If unhealthy node replacement is on, Amazon EMR notifies YARN and other applications
        on the cluster to stop scheduling tasks with these nodes, moves the data, and then terminates the nodes. For
        more information, see graceful node replacement in the Amazon EMR Management Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(
            self._with_raw_response.set_unhealthy_node_replacement(x_amz_target, request_options=request_options)
        )

    def set_visible_to_all_users(
        self, x_amz_target: XAmzTargetSetVisibleToAllUsersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """The SetVisibleToAllUsers parameter is no longer supported. Your cluster may be visible to all users in your
        account. To restrict cluster access using an IAM policy, see Identity and Access Management for Amazon EMR. Sets
        the Cluster$VisibleToAllUsers value for an Amazon EMR cluster. When true, IAM principals in the Amazon Web
        Services account can perform Amazon EMR cluster actions that their IAM policies allow. When false, only the IAM
        principal that created the cluster and the Amazon Web Services account root user can perform Amazon EMR actions
        on the cluster, regardless of IAM permissions policies attached to other IAM principals. This action works on
        running clusters. When you create a cluster, use the RunJobFlowInput$VisibleToAllUsers parameter. For more
        information, see Understanding the Amazon EMR Cluster VisibleToAllUsers Setting in the Amazon EMR Management
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.set_visible_to_all_users(x_amz_target, request_options=request_options))

    def start_application(
        self, application_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Starts a specified application and initializes initial capacity if configured.

        Args:
            application_id: The ID of the application to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``EmrServerlessValidationException | ServiceQuotaExceededException |
                EmrServerlessResourceNotFoundException | EmrServerlessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.start_application(application_id, request_options=request_options))

    def stop_application(
        self, application_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops a specified application and releases initial capacity if configured. All scheduled and running jobs
        must be completed or cancelled before stopping an application.

        Args:
            application_id: The ID of the application to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(self._with_raw_response.stop_application(application_id, request_options=request_options))

    def terminate_job_flows(
        self, x_amz_target: XAmzTargetTerminateJobFlowsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """TerminateJobFlows shuts a list of clusters (job flows) down. When a job flow is shut down, any step not yet
        completed is canceled and the Amazon EC2 instances on which the cluster is running are stopped. Any log files
        not already saved are uploaded to Amazon S3 if a LogUri was specified when the cluster was created. The maximum
        number of clusters allowed is 10. The call to TerminateJobFlows is asynchronous. Depending on the configuration
        of the cluster, it may take up to 1-5 minutes for the cluster to completely terminate and release allocated
        resources, such as Amazon EC2 instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.terminate_job_flows(x_amz_target, request_options=request_options))

    def terminate_session(
        self, x_amz_target: XAmzTargetTerminateSessionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> None:
        """Terminates an active session. After you call this operation, the session enters the TERMINATING state and
        then transitions to TERMINATED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.terminate_session(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> OperationsWithRawResponse:
        return self._with_raw_response


class AsyncOperations:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncOperationsWithRawResponse(client, server, auth)

    async def add_job_flow_steps(
        self, x_amz_target: XAmzTargetAddJobFlowStepsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """AddJobFlowSteps adds new steps to a running cluster. A maximum of 256 steps are allowed in each job flow. If
        your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to
        process your data. You can bypass the 256-step limitation in various ways, including using SSH to connect to the
        master node and submitting queries directly to the software running on the master node, such as Hive and Hadoop.
        A step specifies the location of a JAR file stored either on the master node of the cluster or in Amazon S3.
        Each step is performed by the main function of the main class of the JAR file. The main class can be specified
        either in the manifest of the JAR or by using the MainFunction parameter of the step. Amazon EMR executes each
        step in the order listed. For a step to be considered complete, the main function must exit with a zero exit
        code and all Hadoop jobs started while the step was running must have completed and run successfully. You can
        only add steps to a cluster that is in one of the following states: STARTING, BOOTSTRAPPING, RUNNING, or
        WAITING. The string values passed into HadoopJarStep object cannot exceed a total of 10240 charact

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_job_flow_steps(x_amz_target, request_options=request_options))

    async def add_tags(
        self, x_amz_target: XAmzTargetAddTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Adds tags to an Amazon EMR resource, such as a cluster or an Amazon EMR Studio. Tags make it easier to
        associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation
        costs. For more information, see Tag Clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.add_tags(x_amz_target, request_options=request_options))

    async def create_persistent_app_ui(
        self,
        x_amz_target: XAmzTargetCreatePersistentAppUiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates a persistent application user interface.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.create_persistent_app_ui(x_amz_target, request_options=request_options)
        )

    async def describe_job_flows(
        self, x_amz_target: XAmzTargetDescribeJobFlowsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """This API is no longer supported and will eventually be removed. We recommend you use ListClusters,
        DescribeCluster, ListSteps, ListInstanceGroups and ListBootstrapActions instead. DescribeJobFlows returns a list
        of job flows that match all of the supplied parameters. The parameters can include a list of job flow IDs, job
        flow states, and restrictions on job flow creation date and time. Regardless of supplied parameters, only job
        flows created within the last two months are returned. If no parameters are supplied, then job flows matching
        either of the following criteria are returned: Job flows created and completed in the last two weeks Job flows
        created within the last two months that are in one of the following states: RUNNING, WAITING, SHUTTING_DOWN,
        STARTING Amazon EMR can return a maximum of 512 job flow descriptions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_job_flows(x_amz_target, request_options=request_options))

    async def describe_persistent_app_ui(
        self,
        x_amz_target: XAmzTargetDescribePersistentAppUiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes a persistent application user interface.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_persistent_app_ui(x_amz_target, request_options=request_options)
        )

    async def describe_release_label(
        self,
        x_amz_target: XAmzTargetDescribeReleaseLabelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides Amazon EMR release label details, such as the releases available the Region where the API request is
        run, and the available applications for a specific Amazon EMR release label. Can also list Amazon EMR releases
        that support a specified version of Spark.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_release_label(x_amz_target, request_options=request_options)
        )

    async def get_block_public_access_configuration(
        self,
        x_amz_target: XAmzTargetGetBlockPublicAccessConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the Amazon EMR block public access configuration for your Amazon Web Services account in the current
        Region. For more information see Configure Block Public Access for Amazon EMR in the Amazon EMR Management
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_block_public_access_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_cluster_session_credentials(
        self,
        x_amz_target: XAmzTargetGetClusterSessionCredentialsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides temporary, HTTP basic credentials that are associated with a given runtime IAM role and used by a
        cluster with fine-grained access control activated. You can use these credentials to connect to cluster
        endpoints that support username and password authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_cluster_session_credentials(x_amz_target, request_options=request_options)
        )

    async def get_dashboard_for_job_run(
        self,
        application_id: str,
        job_run_id: str,
        *,
        attempt: int | None = None,
        access_system_profile_logs: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetDashboardForJobRunResponse:
        """Creates and returns a URL that you can use to access the application UIs for a job run. For jobs in a running
        state, the application UI is a live user interface such as the Spark or Tez web UI. For completed jobs, the
        application UI is a persistent application user interface such as the Spark History Server or persistent Tez UI.
        The URL is valid for one hour after you generate it. To access the application UI after that hour elapses, you
        must invoke the API again to generate a new URL.

        Args:
            application_id: The ID of the application.
            job_run_id: The ID of the job run.
            attempt: An optimal parameter that indicates the amount of attempts for the job. If not specified, this
                value defaults to the attempt of the latest job.
            access_system_profile_logs: Allows access to system profile logs for Lake Formation-enabled jobs. Default is
                false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_dashboard_for_job_run(
                application_id,
                job_run_id,
                attempt=attempt,
                access_system_profile_logs=access_system_profile_logs,
                request_options=request_options,
            ),
        )

    async def get_managed_endpoint_session_credentials(
        self,
        endpoint_identifier: str,
        virtual_cluster_identifier: str,
        *,
        body: VirtualclustersEndpointsCredentialsRequest | VirtualclustersEndpointsCredentialsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetManagedEndpointSessionCredentialsResponse:
        """Generate a session token to connect to a managed endpoint.

        Args:
            endpoint_identifier: The ARN of the managed endpoint for which the request is submitted.
            virtual_cluster_identifier: The ARN of the Virtual Cluster which the Managed Endpoint belongs to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException RequestThrottledException; ResourceNotFoundException; ValidationException
                ``error`` is ``RequestThrottledException | EmrContainersInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_managed_endpoint_session_credentials(
                endpoint_identifier, virtual_cluster_identifier, body=body, request_options=request_options
            ),
        )

    async def get_on_cluster_app_ui_presigned_url(
        self,
        x_amz_target: XAmzTargetAmazonEmrOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """The presigned URL properties for the cluster's application user interface.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_on_cluster_app_ui_presigned_url(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_persistent_app_ui_presigned_url(
        self,
        x_amz_target: XAmzTargetGetPersistentAppUiPresignedUrlOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """The presigned URL properties for the cluster's application user interface.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_persistent_app_ui_presigned_url(
                x_amz_target, request_options=request_options
            ),
        )

    async def get_resource_dashboard(
        self,
        application_id: str,
        resource_id: str,
        resource_type: str,
        *,
        access_system_profile_logs: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> GetResourceDashboardResponse:
        """Returns a URL that you can use to access the application UIs for a specified resource, such as a session. For
        resources in a running state, the application UI is a live user interface such as the Spark web UI. For
        terminated resources, the application UI is a persistent application user interface such as the Spark History
        Server. The URL is valid for one hour after you generate it. To access the application UI after that hour
        elapses, you must invoke the API again to generate a new URL.

        Args:
            application_id: The ID of the application that the resource belongs to.
            resource_id: The ID of the resource.
            resource_type: The type of resource to access the dashboard for. Currently, only Session is supported.
            access_system_profile_logs: Allows access to system profile logs for Lake Formation-enabled sessions.
                Default is false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_resource_dashboard(
                application_id,
                resource_id,
                resource_type,
                access_system_profile_logs=access_system_profile_logs,
                request_options=request_options,
            ),
        )

    async def get_session_endpoint2(
        self,
        x_amz_target: XAmzTargetGetSessionEndpointOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Returns the Spark Connect endpoint URL and a time-limited authentication token for the specified session. Use
        the endpoint and token to connect a PySpark client to the session. Call this operation again when the token
        expires to obtain a new one.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_session_endpoint2(x_amz_target, request_options=request_options)
        )

    async def get_session_endpoint_amazon_emr_operations_api(
        self, application_id: str, session_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> GetSessionEndpointResponse:
        """Returns the session endpoint URL and a time-limited authentication token for the specified session. Use the
        endpoint and token to connect a client to the session. Call this operation again when the authentication token
        expires to obtain a new token.

        Args:
            application_id: The ID of the application that the session belongs to.
            session_id: The ID of the session.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.get_session_endpoint_amazon_emr_operations_api(
                application_id, session_id, request_options=request_options
            ),
        )

    async def list_bootstrap_actions(
        self,
        x_amz_target: XAmzTargetListBootstrapActionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Provides information about the bootstrap actions associated with a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_bootstrap_actions(x_amz_target, request_options=request_options)
        )

    async def list_instances(
        self, x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Provides information for all active Amazon EC2 instances and Amazon EC2 instances terminated in the last 30
        days, up to a maximum of 2,000. Amazon EC2 instances in any of the following states are considered active:
        AWAITING_FULFILLMENT, PROVISIONING, BOOTSTRAPPING, RUNNING.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_instances(x_amz_target, request_options=request_options))

    async def list_job_run_attempts(
        self,
        application_id: str,
        job_run_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ListJobRunAttemptsResponse:
        """Lists all attempt of a job run.

        Args:
            application_id: The ID of the application for which to list job runs.
            job_run_id: The ID of the job run to list.
            next_token: The token for the next set of job run attempt results.
            max_results: The maximum number of job run attempts to list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(
            await self._with_raw_response.list_job_run_attempts(
                application_id,
                job_run_id,
                next_token=next_token,
                max_results=max_results,
                request_options=request_options,
            ),
        )

    async def list_release_labels(
        self,
        x_amz_target: XAmzTargetListReleaseLabelsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Retrieves release labels of Amazon EMR services in the Region where the API is called.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.list_release_labels(x_amz_target, request_options=request_options))

    async def list_supported_instance_types(
        self,
        x_amz_target: XAmzTargetListSupportedInstanceTypesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """A list of the instance types that Amazon EMR supports. You can filter the list by Amazon Web Services Region
        and Amazon EMR release.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.list_supported_instance_types(x_amz_target, request_options=request_options)
        )

    async def put_auto_scaling_policy(
        self,
        x_amz_target: XAmzTargetPutAutoScalingPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates an automatic scaling policy for a core instance group or task instance group in an Amazon
        EMR cluster. The automatic scaling policy defines how an instance group dynamically adds and terminates Amazon
        EC2 instances in response to the value of a CloudWatch metric.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_auto_scaling_policy(x_amz_target, request_options=request_options)
        )

    async def put_block_public_access_configuration(
        self,
        x_amz_target: XAmzTargetPutBlockPublicAccessConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates or updates an Amazon EMR block public access configuration for your Amazon Web Services account in
        the current Region. For more information see Configure Block Public Access for Amazon EMR in the Amazon EMR
        Management Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.put_block_public_access_configuration(
                x_amz_target, request_options=request_options
            ),
        )

    async def remove_auto_scaling_policy(
        self,
        x_amz_target: XAmzTargetRemoveAutoScalingPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Removes an automatic scaling policy from a specified instance group within an Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.remove_auto_scaling_policy(x_amz_target, request_options=request_options)
        )

    async def remove_tags(
        self, x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Removes tags from an Amazon EMR resource, such as a cluster or Amazon EMR Studio. Tags make it easier to
        associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation
        costs. For more information, see Tag Clusters. The following example removes the stack tag with value Prod from
        a cluster:

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.remove_tags(x_amz_target, request_options=request_options))

    async def run_job_flow2(
        self, x_amz_target: XAmzTargetRunJobFlowOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """RunJobFlow creates and starts running a new cluster (job flow). The cluster runs the steps specified. After
        the steps complete, the cluster stops and the HDFS partition is lost. To prevent loss of data, configure the
        last step of the job flow to store results in Amazon S3. If the JobFlowInstancesConfig
        KeepJobFlowAliveWhenNoSteps parameter is set to TRUE, the cluster transitions to the WAITING state rather than
        shutting down after the steps have completed. For additional protection, you can set the JobFlowInstancesConfig
        TerminationProtected parameter to TRUE to lock the cluster and prevent it from being terminated by API call,
        user intervention, or in the event of a job flow error. A maximum of 256 steps are allowed in each job flow. If
        your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to
        process your data. You can bypass the 256-step limitation in various ways, including using the SSH shell to
        connect to the master node and submitting queries directly to the software running on the master node, such as
        Hive and Hadoop. For long-running clusters, we recommend that you periodically store your results. The instance
        fleets co

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.run_job_flow2(x_amz_target, request_options=request_options))

    async def set_keep_job_flow_alive_when_no_steps(
        self,
        x_amz_target: XAmzTargetSetKeepJobFlowAliveWhenNoStepsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """You can use the SetKeepJobFlowAliveWhenNoSteps to configure a cluster (job flow) to terminate after the step
        execution, i.e., all your steps are executed. If you want a transient cluster that shuts down after the last of
        the current executing steps are completed, you can configure SetKeepJobFlowAliveWhenNoSteps to false. If you
        want a long running cluster, configure SetKeepJobFlowAliveWhenNoSteps to true. For more information, see
        Managing Cluster Termination in the Amazon EMR Management Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_keep_job_flow_alive_when_no_steps(
                x_amz_target, request_options=request_options
            ),
        )

    async def set_termination_protection(
        self,
        x_amz_target: XAmzTargetSetTerminationProtectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """SetTerminationProtection locks a cluster (job flow) so the Amazon EC2 instances in the cluster cannot be
        terminated by user intervention, an API call, or in the event of a job-flow error. The cluster still terminates
        upon successful completion of the job flow. Calling SetTerminationProtection on a cluster is similar to calling
        the Amazon EC2 DisableAPITermination API on all Amazon EC2 instances in a cluster. SetTerminationProtection is
        used to prevent accidental termination of a cluster and to ensure that in the event of an error, the instances
        persist so that you can recover any data stored in their ephemeral instance storage. To terminate a cluster that
        has been locked by setting SetTerminationProtection to true, you must first unlock the job flow by a subsequent
        call to SetTerminationProtection in which you set the value to false. For more information, see Managing Cluster
        Termination in the Amazon EMR Management Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_termination_protection(x_amz_target, request_options=request_options)
        )

    async def set_unhealthy_node_replacement(
        self,
        x_amz_target: XAmzTargetSetUnhealthyNodeReplacementOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Specify whether to enable unhealthy node replacement, which lets Amazon EMR gracefully replace core nodes on
        a cluster if any nodes become unhealthy. For example, a node becomes unhealthy if disk usage is above 90%. If
        unhealthy node replacement is on and TerminationProtected are off, Amazon EMR immediately terminates the
        unhealthy core nodes. To use unhealthy node replacement and retain unhealthy core nodes, use to turn on
        termination protection. In such cases, Amazon EMR adds the unhealthy nodes to a denylist, reducing job
        interruptions and failures. If unhealthy node replacement is on, Amazon EMR notifies YARN and other applications
        on the cluster to stop scheduling tasks with these nodes, moves the data, and then terminates the nodes. For
        more information, see graceful node replacement in the Amazon EMR Management Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_unhealthy_node_replacement(x_amz_target, request_options=request_options)
        )

    async def set_visible_to_all_users(
        self,
        x_amz_target: XAmzTargetSetVisibleToAllUsersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """The SetVisibleToAllUsers parameter is no longer supported. Your cluster may be visible to all users in your
        account. To restrict cluster access using an IAM policy, see Identity and Access Management for Amazon EMR. Sets
        the Cluster$VisibleToAllUsers value for an Amazon EMR cluster. When true, IAM principals in the Amazon Web
        Services account can perform Amazon EMR cluster actions that their IAM policies allow. When false, only the IAM
        principal that created the cluster and the Amazon Web Services account root user can perform Amazon EMR actions
        on the cluster, regardless of IAM permissions policies attached to other IAM principals. This action works on
        running clusters. When you create a cluster, use the RunJobFlowInput$VisibleToAllUsers parameter. For more
        information, see Understanding the Amazon EMR Cluster VisibleToAllUsers Setting in the Amazon EMR Management
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.set_visible_to_all_users(x_amz_target, request_options=request_options)
        )

    async def start_application(
        self, application_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Starts a specified application and initializes initial capacity if configured.

        Args:
            application_id: The ID of the application to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ServiceQuotaExceededException
                ValidationException ``error`` is ``EmrServerlessValidationException | ServiceQuotaExceededException |
                EmrServerlessResourceNotFoundException | EmrServerlessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.start_application(application_id, request_options=request_options))

    async def stop_application(
        self, application_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> dict[str, Any]:
        """Stops a specified application and releases initial capacity if configured. All scheduled and running jobs
        must be completed or cancelled before stopping an application.

        Args:
            application_id: The ID of the application to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException ResourceNotFoundException ValidationException ``error`` is
                ``EmrServerlessValidationException | EmrServerlessResourceNotFoundException |
                EmrServerlessInternalServerException | RawError``."""
        return unwrap(await self._with_raw_response.stop_application(application_id, request_options=request_options))

    async def terminate_job_flows(
        self,
        x_amz_target: XAmzTargetTerminateJobFlowsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """TerminateJobFlows shuts a list of clusters (job flows) down. When a job flow is shut down, any step not yet
        completed is canceled and the Amazon EC2 instances on which the cluster is running are stopped. Any log files
        not already saved are uploaded to Amazon S3 if a LogUri was specified when the cluster was created. The maximum
        number of clusters allowed is 10. The call to TerminateJobFlows is asynchronous. Depending on the configuration
        of the cluster, it may take up to 1-5 minutes for the cluster to completely terminate and release allocated
        resources, such as Amazon EC2 instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerError ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.terminate_job_flows(x_amz_target, request_options=request_options))

    async def terminate_session(
        self, x_amz_target: XAmzTargetTerminateSessionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> None:
        """Terminates an active session. After you call this operation, the session enters the TERMINATING state and
        then transitions to TERMINATED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: InternalServerException InvalidRequestException ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.terminate_session(x_amz_target, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncOperationsWithRawResponse:
        return self._with_raw_response


class OperationsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def add_job_flow_steps(
        self, x_amz_target: XAmzTargetAddJobFlowStepsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AddJobFlowStepsErrorBody]:
        """AddJobFlowSteps adds new steps to a running cluster. A maximum of 256 steps are allowed in each job flow. If
        your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to
        process your data. You can bypass the 256-step limitation in various ways, including using SSH to connect to the
        master node and submitting queries directly to the software running on the master node, such as Hive and Hadoop.
        A step specifies the location of a JAR file stored either on the master node of the cluster or in Amazon S3.
        Each step is performed by the main function of the main class of the JAR file. The main class can be specified
        either in the manifest of the JAR or by using the MainFunction parameter of the step. Amazon EMR executes each
        step in the order listed. For a step to be considered complete, the main function must exit with a zero exit
        code and all Hadoop jobs started while the step was running must have completed and run successfully. You can
        only add steps to a cluster that is in one of the following states: STARTING, BOOTSTRAPPING, RUNNING, or
        WAITING. The string values passed into HadoopJarStep object cannot exceed a total of 10240 charact

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#AddJobFlowSteps"),
            headers=[
                param[XAmzTargetAddJobFlowStepsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_job_flow_steps_error_mapper,
            request_options=request_options,
        )

    def add_tags(
        self, x_amz_target: XAmzTargetAddTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, AddTagsErrorBody]:
        """Adds tags to an Amazon EMR resource, such as a cluster or an Amazon EMR Studio. Tags make it easier to
        associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation
        costs. For more information, see Tag Clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#AddTags"),
            headers=[
                param[XAmzTargetAddTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=add_tags_error_mapper,
            request_options=request_options,
        )

    def create_persistent_app_ui(
        self, x_amz_target: XAmzTargetCreatePersistentAppUiOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, CreatePersistentAppUiErrorBody]:
        """Creates a persistent application user interface.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#CreatePersistentAppUI"),
            headers=[
                param[XAmzTargetCreatePersistentAppUiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=create_persistent_app_ui_error_mapper,
            request_options=request_options,
        )

    def describe_job_flows(
        self, x_amz_target: XAmzTargetDescribeJobFlowsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeJobFlowsErrorBody]:
        """This API is no longer supported and will eventually be removed. We recommend you use ListClusters,
        DescribeCluster, ListSteps, ListInstanceGroups and ListBootstrapActions instead. DescribeJobFlows returns a list
        of job flows that match all of the supplied parameters. The parameters can include a list of job flow IDs, job
        flow states, and restrictions on job flow creation date and time. Regardless of supplied parameters, only job
        flows created within the last two months are returned. If no parameters are supplied, then job flows matching
        either of the following criteria are returned: Job flows created and completed in the last two weeks Job flows
        created within the last two months that are in one of the following states: RUNNING, WAITING, SHUTTING_DOWN,
        STARTING Amazon EMR can return a maximum of 512 job flow descriptions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DescribeJobFlows"),
            headers=[
                param[XAmzTargetDescribeJobFlowsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_job_flows_error_mapper,
            request_options=request_options,
        )

    def describe_persistent_app_ui(
        self,
        x_amz_target: XAmzTargetDescribePersistentAppUiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePersistentAppUiErrorBody]:
        """Describes a persistent application user interface.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DescribePersistentAppUI"),
            headers=[
                param[XAmzTargetDescribePersistentAppUiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_persistent_app_ui_error_mapper,
            request_options=request_options,
        )

    def describe_release_label(
        self, x_amz_target: XAmzTargetDescribeReleaseLabelOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeReleaseLabelErrorBody]:
        """Provides Amazon EMR release label details, such as the releases available the Region where the API request is
        run, and the available applications for a specific Amazon EMR release label. Can also list Amazon EMR releases
        that support a specified version of Spark.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DescribeReleaseLabel"),
            headers=[
                param[XAmzTargetDescribeReleaseLabelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=describe_release_label_error_mapper,
            request_options=request_options,
        )

    def get_block_public_access_configuration(
        self,
        x_amz_target: XAmzTargetGetBlockPublicAccessConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetBlockPublicAccessConfigurationErrorBody]:
        """Returns the Amazon EMR block public access configuration for your Amazon Web Services account in the current
        Region. For more information see Configure Block Public Access for Amazon EMR in the Amazon EMR Management
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api(
                "/#GetBlockPublicAccessConfiguration"
            ),
            headers=[
                param[XAmzTargetGetBlockPublicAccessConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_block_public_access_configuration_error_mapper,
            request_options=request_options,
        )

    def get_cluster_session_credentials(
        self,
        x_amz_target: XAmzTargetGetClusterSessionCredentialsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetClusterSessionCredentialsErrorBody]:
        """Provides temporary, HTTP basic credentials that are associated with a given runtime IAM role and used by a
        cluster with fine-grained access control activated. You can use these credentials to connect to cluster
        endpoints that support username and password authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#GetClusterSessionCredentials"),
            headers=[
                param[XAmzTargetGetClusterSessionCredentialsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_cluster_session_credentials_error_mapper,
            request_options=request_options,
        )

    def get_dashboard_for_job_run(
        self,
        application_id: str,
        job_run_id: str,
        *,
        attempt: int | None = None,
        access_system_profile_logs: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDashboardForJobRunResponse, GetDashboardForJobRunErrorBody]:
        """Creates and returns a URL that you can use to access the application UIs for a job run. For jobs in a running
        state, the application UI is a live user interface such as the Spark or Tez web UI. For completed jobs, the
        application UI is a persistent application user interface such as the Spark History Server or persistent Tez UI.
        The URL is valid for one hour after you generate it. To access the application UI after that hour elapses, you
        must invoke the API again to generate a new URL.

        Args:
            application_id: The ID of the application.
            job_run_id: The ID of the job run.
            attempt: An optimal parameter that indicates the amount of attempts for the job. If not specified, this
                value defaults to the attempt of the latest job.
            access_system_profile_logs: Allows access to system profile logs for Lake Formation-enabled jobs. Default is
                false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/jobruns/{jobRunId}/dashboard"),
            path_params=[param[str]("applicationId", application_id), param[str]("jobRunId", job_run_id)],
            query_params=[
                param[int | None]("attempt", attempt),
                param[bool | None]("accessSystemProfileLogs", access_system_profile_logs),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetDashboardForJobRunResponse],
            error_mapper=get_dashboard_for_job_run_error_mapper,
            request_options=request_options,
        )

    def get_managed_endpoint_session_credentials(
        self,
        endpoint_identifier: str,
        virtual_cluster_identifier: str,
        *,
        body: VirtualclustersEndpointsCredentialsRequest | VirtualclustersEndpointsCredentialsRequestDict | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetManagedEndpointSessionCredentialsResponse, GetManagedEndpointSessionCredentialsErrorBody]:
        """Generate a session token to connect to a managed endpoint.

        Args:
            endpoint_identifier: The ARN of the managed endpoint for which the request is submitted.
            virtual_cluster_identifier: The ARN of the Virtual Cluster which the Managed Endpoint belongs to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_endpoints_api(
                "/virtualclusters/{virtualClusterIdentifier}/endpoints/{endpointIdentifier}/credentials"
            ),
            path_params=[
                param[str]("endpointIdentifier", endpoint_identifier),
                param[str]("virtualClusterIdentifier", virtual_cluster_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                VirtualclustersEndpointsCredentialsRequest | VirtualclustersEndpointsCredentialsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetManagedEndpointSessionCredentialsResponse],
            error_mapper=get_managed_endpoint_session_credentials_error_mapper,
            request_options=request_options,
        )

    def get_on_cluster_app_ui_presigned_url(
        self,
        x_amz_target: XAmzTargetAmazonEmrOperationsApiOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOnClusterAppUiPresignedUrlErrorBody]:
        """The presigned URL properties for the cluster's application user interface.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#GetOnClusterAppUIPresignedURL"),
            headers=[
                param[XAmzTargetAmazonEmrOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_on_cluster_app_ui_presigned_url_error_mapper,
            request_options=request_options,
        )

    def get_persistent_app_ui_presigned_url(
        self,
        x_amz_target: XAmzTargetGetPersistentAppUiPresignedUrlOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPersistentAppUiPresignedUrlErrorBody]:
        """The presigned URL properties for the cluster's application user interface.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api(
                "/#GetPersistentAppUIPresignedURL"
            ),
            headers=[
                param[XAmzTargetGetPersistentAppUiPresignedUrlOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_persistent_app_ui_presigned_url_error_mapper,
            request_options=request_options,
        )

    def get_resource_dashboard(
        self,
        application_id: str,
        resource_id: str,
        resource_type: str,
        *,
        access_system_profile_logs: bool | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[GetResourceDashboardResponse, GetResourceDashboardErrorBody]:
        """Returns a URL that you can use to access the application UIs for a specified resource, such as a session. For
        resources in a running state, the application UI is a live user interface such as the Spark web UI. For
        terminated resources, the application UI is a persistent application user interface such as the Spark History
        Server. The URL is valid for one hour after you generate it. To access the application UI after that hour
        elapses, you must invoke the API again to generate a new URL.

        Args:
            application_id: The ID of the application that the resource belongs to.
            resource_id: The ID of the resource.
            resource_type: The type of resource to access the dashboard for. Currently, only Session is supported.
            access_system_profile_logs: Allows access to system profile logs for Lake Formation-enabled sessions.
                Default is false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/dashboard"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[
                param[str]("resourceId", resource_id),
                param[str]("resourceType", resource_type),
                param[bool | None]("accessSystemProfileLogs", access_system_profile_logs),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetResourceDashboardResponse],
            error_mapper=get_resource_dashboard_error_mapper,
            request_options=request_options,
        )

    def get_session_endpoint2(
        self, x_amz_target: XAmzTargetGetSessionEndpointOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, GetSessionEndpoint2ErrorBody]:
        """Returns the Spark Connect endpoint URL and a time-limited authentication token for the specified session. Use
        the endpoint and token to connect a PySpark client to the session. Call this operation again when the token
        expires to obtain a new one.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#GetSessionEndpoint"),
            headers=[
                param[XAmzTargetGetSessionEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=get_session_endpoint2_error_mapper,
            request_options=request_options,
        )

    def get_session_endpoint_amazon_emr_operations_api(
        self, application_id: str, session_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[GetSessionEndpointResponse, GetSessionEndpointAmazonEmrOperationsApiErrorBody]:
        """Returns the session endpoint URL and a time-limited authentication token for the specified session. Use the
        endpoint and token to connect a client to the session. Call this operation again when the authentication token
        expires to obtain a new token.

        Args:
            application_id: The ID of the application that the session belongs to.
            session_id: The ID of the session.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/sessions/{sessionId}/endpoint"),
            path_params=[param[str]("applicationId", application_id), param[str]("sessionId", session_id)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[GetSessionEndpointResponse],
            error_mapper=get_session_endpoint_amazon_emr_operations_api_error_mapper,
            request_options=request_options,
        )

    def list_bootstrap_actions(
        self, x_amz_target: XAmzTargetListBootstrapActionsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListBootstrapActionsErrorBody]:
        """Provides information about the bootstrap actions associated with a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListBootstrapActions"),
            headers=[
                param[XAmzTargetListBootstrapActionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_bootstrap_actions_error_mapper,
            request_options=request_options,
        )

    def list_instances(
        self, x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListInstancesErrorBody]:
        """Provides information for all active Amazon EC2 instances and Amazon EC2 instances terminated in the last 30
        days, up to a maximum of 2,000. Amazon EC2 instances in any of the following states are considered active:
        AWAITING_FULFILLMENT, PROVISIONING, BOOTSTRAPPING, RUNNING.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListInstances"),
            headers=[
                param[XAmzTargetListInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_instances_error_mapper,
            request_options=request_options,
        )

    def list_job_run_attempts(
        self,
        application_id: str,
        job_run_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobRunAttemptsResponse, ListJobRunAttemptsErrorBody]:
        """Lists all attempt of a job run.

        Args:
            application_id: The ID of the application for which to list job runs.
            job_run_id: The ID of the job run to list.
            next_token: The token for the next set of job run attempt results.
            max_results: The maximum number of job run attempts to list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/jobruns/{jobRunId}/attempts"),
            path_params=[param[str]("applicationId", application_id), param[str]("jobRunId", job_run_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[ListJobRunAttemptsResponse],
            error_mapper=list_job_run_attempts_error_mapper,
            request_options=request_options,
        )

    def list_release_labels(
        self, x_amz_target: XAmzTargetListReleaseLabelsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListReleaseLabelsErrorBody]:
        """Retrieves release labels of Amazon EMR services in the Region where the API is called.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListReleaseLabels"),
            headers=[
                param[XAmzTargetListReleaseLabelsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_release_labels_error_mapper,
            request_options=request_options,
        )

    def list_supported_instance_types(
        self,
        x_amz_target: XAmzTargetListSupportedInstanceTypesOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSupportedInstanceTypesErrorBody]:
        """A list of the instance types that Amazon EMR supports. You can filter the list by Amazon Web Services Region
        and Amazon EMR release.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListSupportedInstanceTypes"),
            headers=[
                param[XAmzTargetListSupportedInstanceTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=list_supported_instance_types_error_mapper,
            request_options=request_options,
        )

    def put_auto_scaling_policy(
        self, x_amz_target: XAmzTargetPutAutoScalingPolicyOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RawError]:
        """Creates or updates an automatic scaling policy for a core instance group or task instance group in an Amazon
        EMR cluster. The automatic scaling policy defines how an instance group dynamically adds and terminates Amazon
        EC2 instances in response to the value of a CloudWatch metric.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#PutAutoScalingPolicy"),
            headers=[
                param[XAmzTargetPutAutoScalingPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def put_block_public_access_configuration(
        self,
        x_amz_target: XAmzTargetPutBlockPublicAccessConfigurationOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutBlockPublicAccessConfigurationErrorBody]:
        """Creates or updates an Amazon EMR block public access configuration for your Amazon Web Services account in
        the current Region. For more information see Configure Block Public Access for Amazon EMR in the Amazon EMR
        Management Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api(
                "/#PutBlockPublicAccessConfiguration"
            ),
            headers=[
                param[XAmzTargetPutBlockPublicAccessConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=put_block_public_access_configuration_error_mapper,
            request_options=request_options,
        )

    def remove_auto_scaling_policy(
        self,
        x_amz_target: XAmzTargetRemoveAutoScalingPolicyOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Removes an automatic scaling policy from a specified instance group within an Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#RemoveAutoScalingPolicy"),
            headers=[
                param[XAmzTargetRemoveAutoScalingPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def remove_tags(
        self, x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveTagsErrorBody]:
        """Removes tags from an Amazon EMR resource, such as a cluster or Amazon EMR Studio. Tags make it easier to
        associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation
        costs. For more information, see Tag Clusters. The following example removes the stack tag with value Prod from
        a cluster:

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#RemoveTags"),
            headers=[
                param[XAmzTargetRemoveTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=remove_tags_error_mapper,
            request_options=request_options,
        )

    def run_job_flow2(
        self, x_amz_target: XAmzTargetRunJobFlowOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, RunJobFlow2ErrorBody]:
        """RunJobFlow creates and starts running a new cluster (job flow). The cluster runs the steps specified. After
        the steps complete, the cluster stops and the HDFS partition is lost. To prevent loss of data, configure the
        last step of the job flow to store results in Amazon S3. If the JobFlowInstancesConfig
        KeepJobFlowAliveWhenNoSteps parameter is set to TRUE, the cluster transitions to the WAITING state rather than
        shutting down after the steps have completed. For additional protection, you can set the JobFlowInstancesConfig
        TerminationProtected parameter to TRUE to lock the cluster and prevent it from being terminated by API call,
        user intervention, or in the event of a job flow error. A maximum of 256 steps are allowed in each job flow. If
        your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to
        process your data. You can bypass the 256-step limitation in various ways, including using the SSH shell to
        connect to the master node and submitting queries directly to the software running on the master node, such as
        Hive and Hadoop. For long-running clusters, we recommend that you periodically store your results. The instance
        fleets co

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#RunJobFlow"),
            headers=[
                param[XAmzTargetRunJobFlowOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=run_job_flow2_error_mapper,
            request_options=request_options,
        )

    def set_keep_job_flow_alive_when_no_steps(
        self,
        x_amz_target: XAmzTargetSetKeepJobFlowAliveWhenNoStepsOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetKeepJobFlowAliveWhenNoStepsErrorBody]:
        """You can use the SetKeepJobFlowAliveWhenNoSteps to configure a cluster (job flow) to terminate after the step
        execution, i.e., all your steps are executed. If you want a transient cluster that shuts down after the last of
        the current executing steps are completed, you can configure SetKeepJobFlowAliveWhenNoSteps to false. If you
        want a long running cluster, configure SetKeepJobFlowAliveWhenNoSteps to true. For more information, see
        Managing Cluster Termination in the Amazon EMR Management Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api(
                "/#SetKeepJobFlowAliveWhenNoSteps"
            ),
            headers=[
                param[XAmzTargetSetKeepJobFlowAliveWhenNoStepsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_keep_job_flow_alive_when_no_steps_error_mapper,
            request_options=request_options,
        )

    def set_termination_protection(
        self,
        x_amz_target: XAmzTargetSetTerminationProtectionOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetTerminationProtectionErrorBody]:
        """SetTerminationProtection locks a cluster (job flow) so the Amazon EC2 instances in the cluster cannot be
        terminated by user intervention, an API call, or in the event of a job-flow error. The cluster still terminates
        upon successful completion of the job flow. Calling SetTerminationProtection on a cluster is similar to calling
        the Amazon EC2 DisableAPITermination API on all Amazon EC2 instances in a cluster. SetTerminationProtection is
        used to prevent accidental termination of a cluster and to ensure that in the event of an error, the instances
        persist so that you can recover any data stored in their ephemeral instance storage. To terminate a cluster that
        has been locked by setting SetTerminationProtection to true, you must first unlock the job flow by a subsequent
        call to SetTerminationProtection in which you set the value to false. For more information, see Managing Cluster
        Termination in the Amazon EMR Management Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#SetTerminationProtection"),
            headers=[
                param[XAmzTargetSetTerminationProtectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_termination_protection_error_mapper,
            request_options=request_options,
        )

    def set_unhealthy_node_replacement(
        self,
        x_amz_target: XAmzTargetSetUnhealthyNodeReplacementOrStr,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetUnhealthyNodeReplacementErrorBody]:
        """Specify whether to enable unhealthy node replacement, which lets Amazon EMR gracefully replace core nodes on
        a cluster if any nodes become unhealthy. For example, a node becomes unhealthy if disk usage is above 90%. If
        unhealthy node replacement is on and TerminationProtected are off, Amazon EMR immediately terminates the
        unhealthy core nodes. To use unhealthy node replacement and retain unhealthy core nodes, use to turn on
        termination protection. In such cases, Amazon EMR adds the unhealthy nodes to a denylist, reducing job
        interruptions and failures. If unhealthy node replacement is on, Amazon EMR notifies YARN and other applications
        on the cluster to stop scheduling tasks with these nodes, moves the data, and then terminates the nodes. For
        more information, see graceful node replacement in the Amazon EMR Management Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#SetUnhealthyNodeReplacement"),
            headers=[
                param[XAmzTargetSetUnhealthyNodeReplacementOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_unhealthy_node_replacement_error_mapper,
            request_options=request_options,
        )

    def set_visible_to_all_users(
        self, x_amz_target: XAmzTargetSetVisibleToAllUsersOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, SetVisibleToAllUsersErrorBody]:
        """The SetVisibleToAllUsers parameter is no longer supported. Your cluster may be visible to all users in your
        account. To restrict cluster access using an IAM policy, see Identity and Access Management for Amazon EMR. Sets
        the Cluster$VisibleToAllUsers value for an Amazon EMR cluster. When true, IAM principals in the Amazon Web
        Services account can perform Amazon EMR cluster actions that their IAM policies allow. When false, only the IAM
        principal that created the cluster and the Amazon Web Services account root user can perform Amazon EMR actions
        on the cluster, regardless of IAM permissions policies attached to other IAM principals. This action works on
        running clusters. When you create a cluster, use the RunJobFlowInput$VisibleToAllUsers parameter. For more
        information, see Understanding the Amazon EMR Cluster VisibleToAllUsers Setting in the Amazon EMR Management
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#SetVisibleToAllUsers"),
            headers=[
                param[XAmzTargetSetVisibleToAllUsersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=set_visible_to_all_users_error_mapper,
            request_options=request_options,
        )

    def start_application(
        self, application_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StartApplicationErrorBody]:
        """Starts a specified application and initializes initial capacity if configured.

        Args:
            application_id: The ID of the application to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/start"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=start_application_error_mapper,
            request_options=request_options,
        )

    def stop_application(
        self, application_id: str, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopApplicationErrorBody]:
        """Stops a specified application and releases initial capacity if configured. All scheduled and running jobs
        must be completed or cancelled before stopping an application.

        Args:
            application_id: The ID of the application to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/stop"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=json_decoder[dict[str, Any]],
            error_mapper=stop_application_error_mapper,
            request_options=request_options,
        )

    def terminate_job_flows(
        self, x_amz_target: XAmzTargetTerminateJobFlowsOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TerminateJobFlowsErrorBody]:
        """TerminateJobFlows shuts a list of clusters (job flows) down. When a job flow is shut down, any step not yet
        completed is canceled and the Amazon EC2 instances on which the cluster is running are stopped. Any log files
        not already saved are uploaded to Amazon S3 if a LogUri was specified when the cluster was created. The maximum
        number of clusters allowed is 10. The call to TerminateJobFlows is asynchronous. Depending on the configuration
        of the cluster, it may take up to 1-5 minutes for the cluster to completely terminate and release allocated
        resources, such as Amazon EC2 instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#TerminateJobFlows"),
            headers=[
                param[XAmzTargetTerminateJobFlowsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=terminate_job_flows_error_mapper,
            request_options=request_options,
        )

    def terminate_session(
        self, x_amz_target: XAmzTargetTerminateSessionOrStr, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[None, TerminateSessionErrorBody]:
        """Terminates an active session. After you call this operation, the session enters the TERMINATING state and
        then transitions to TERMINATED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#TerminateSession"),
            headers=[
                param[XAmzTargetTerminateSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=terminate_session_error_mapper,
            request_options=request_options,
        )


class AsyncOperationsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def add_job_flow_steps(
        self, x_amz_target: XAmzTargetAddJobFlowStepsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AddJobFlowStepsErrorBody]:
        """AddJobFlowSteps adds new steps to a running cluster. A maximum of 256 steps are allowed in each job flow. If
        your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to
        process your data. You can bypass the 256-step limitation in various ways, including using SSH to connect to the
        master node and submitting queries directly to the software running on the master node, such as Hive and Hadoop.
        A step specifies the location of a JAR file stored either on the master node of the cluster or in Amazon S3.
        Each step is performed by the main function of the main class of the JAR file. The main class can be specified
        either in the manifest of the JAR or by using the MainFunction parameter of the step. Amazon EMR executes each
        step in the order listed. For a step to be considered complete, the main function must exit with a zero exit
        code and all Hadoop jobs started while the step was running must have completed and run successfully. You can
        only add steps to a cluster that is in one of the following states: STARTING, BOOTSTRAPPING, RUNNING, or
        WAITING. The string values passed into HadoopJarStep object cannot exceed a total of 10240 charact

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#AddJobFlowSteps"),
            headers=[
                param[XAmzTargetAddJobFlowStepsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_job_flow_steps_error_mapper,
            request_options=request_options,
        )

    async def add_tags(
        self, x_amz_target: XAmzTargetAddTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, AddTagsErrorBody]:
        """Adds tags to an Amazon EMR resource, such as a cluster or an Amazon EMR Studio. Tags make it easier to
        associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation
        costs. For more information, see Tag Clusters.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#AddTags"),
            headers=[
                param[XAmzTargetAddTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=add_tags_error_mapper,
            request_options=request_options,
        )

    async def create_persistent_app_ui(
        self,
        x_amz_target: XAmzTargetCreatePersistentAppUiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, CreatePersistentAppUiErrorBody]:
        """Creates a persistent application user interface.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#CreatePersistentAppUI"),
            headers=[
                param[XAmzTargetCreatePersistentAppUiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=create_persistent_app_ui_error_mapper,
            request_options=request_options,
        )

    async def describe_job_flows(
        self, x_amz_target: XAmzTargetDescribeJobFlowsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, DescribeJobFlowsErrorBody]:
        """This API is no longer supported and will eventually be removed. We recommend you use ListClusters,
        DescribeCluster, ListSteps, ListInstanceGroups and ListBootstrapActions instead. DescribeJobFlows returns a list
        of job flows that match all of the supplied parameters. The parameters can include a list of job flow IDs, job
        flow states, and restrictions on job flow creation date and time. Regardless of supplied parameters, only job
        flows created within the last two months are returned. If no parameters are supplied, then job flows matching
        either of the following criteria are returned: Job flows created and completed in the last two weeks Job flows
        created within the last two months that are in one of the following states: RUNNING, WAITING, SHUTTING_DOWN,
        STARTING Amazon EMR can return a maximum of 512 job flow descriptions.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DescribeJobFlows"),
            headers=[
                param[XAmzTargetDescribeJobFlowsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_job_flows_error_mapper,
            request_options=request_options,
        )

    async def describe_persistent_app_ui(
        self,
        x_amz_target: XAmzTargetDescribePersistentAppUiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribePersistentAppUiErrorBody]:
        """Describes a persistent application user interface.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DescribePersistentAppUI"),
            headers=[
                param[XAmzTargetDescribePersistentAppUiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_persistent_app_ui_error_mapper,
            request_options=request_options,
        )

    async def describe_release_label(
        self,
        x_amz_target: XAmzTargetDescribeReleaseLabelOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, DescribeReleaseLabelErrorBody]:
        """Provides Amazon EMR release label details, such as the releases available the Region where the API request is
        run, and the available applications for a specific Amazon EMR release label. Can also list Amazon EMR releases
        that support a specified version of Spark.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#DescribeReleaseLabel"),
            headers=[
                param[XAmzTargetDescribeReleaseLabelOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=describe_release_label_error_mapper,
            request_options=request_options,
        )

    async def get_block_public_access_configuration(
        self,
        x_amz_target: XAmzTargetGetBlockPublicAccessConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetBlockPublicAccessConfigurationErrorBody]:
        """Returns the Amazon EMR block public access configuration for your Amazon Web Services account in the current
        Region. For more information see Configure Block Public Access for Amazon EMR in the Amazon EMR Management
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api(
                "/#GetBlockPublicAccessConfiguration"
            ),
            headers=[
                param[XAmzTargetGetBlockPublicAccessConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_block_public_access_configuration_error_mapper,
            request_options=request_options,
        )

    async def get_cluster_session_credentials(
        self,
        x_amz_target: XAmzTargetGetClusterSessionCredentialsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetClusterSessionCredentialsErrorBody]:
        """Provides temporary, HTTP basic credentials that are associated with a given runtime IAM role and used by a
        cluster with fine-grained access control activated. You can use these credentials to connect to cluster
        endpoints that support username and password authentication.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#GetClusterSessionCredentials"),
            headers=[
                param[XAmzTargetGetClusterSessionCredentialsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_cluster_session_credentials_error_mapper,
            request_options=request_options,
        )

    async def get_dashboard_for_job_run(
        self,
        application_id: str,
        job_run_id: str,
        *,
        attempt: int | None = None,
        access_system_profile_logs: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetDashboardForJobRunResponse, GetDashboardForJobRunErrorBody]:
        """Creates and returns a URL that you can use to access the application UIs for a job run. For jobs in a running
        state, the application UI is a live user interface such as the Spark or Tez web UI. For completed jobs, the
        application UI is a persistent application user interface such as the Spark History Server or persistent Tez UI.
        The URL is valid for one hour after you generate it. To access the application UI after that hour elapses, you
        must invoke the API again to generate a new URL.

        Args:
            application_id: The ID of the application.
            job_run_id: The ID of the job run.
            attempt: An optimal parameter that indicates the amount of attempts for the job. If not specified, this
                value defaults to the attempt of the latest job.
            access_system_profile_logs: Allows access to system profile logs for Lake Formation-enabled jobs. Default is
                false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/jobruns/{jobRunId}/dashboard"),
            path_params=[param[str]("applicationId", application_id), param[str]("jobRunId", job_run_id)],
            query_params=[
                param[int | None]("attempt", attempt),
                param[bool | None]("accessSystemProfileLogs", access_system_profile_logs),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetDashboardForJobRunResponse],
            error_mapper=get_dashboard_for_job_run_error_mapper,
            request_options=request_options,
        )

    async def get_managed_endpoint_session_credentials(
        self,
        endpoint_identifier: str,
        virtual_cluster_identifier: str,
        *,
        body: VirtualclustersEndpointsCredentialsRequest | VirtualclustersEndpointsCredentialsRequestDict | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetManagedEndpointSessionCredentialsResponse, GetManagedEndpointSessionCredentialsErrorBody]:
        """Generate a session token to connect to a managed endpoint.

        Args:
            endpoint_identifier: The ARN of the managed endpoint for which the request is submitted.
            virtual_cluster_identifier: The ARN of the Virtual Cluster which the Managed Endpoint belongs to.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_endpoints_api(
                "/virtualclusters/{virtualClusterIdentifier}/endpoints/{endpointIdentifier}/credentials"
            ),
            path_params=[
                param[str]("endpointIdentifier", endpoint_identifier),
                param[str]("virtualClusterIdentifier", virtual_cluster_identifier),
            ],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[
                VirtualclustersEndpointsCredentialsRequest | VirtualclustersEndpointsCredentialsRequestDict | None
            ](body),
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetManagedEndpointSessionCredentialsResponse],
            error_mapper=get_managed_endpoint_session_credentials_error_mapper,
            request_options=request_options,
        )

    async def get_on_cluster_app_ui_presigned_url(
        self,
        x_amz_target: XAmzTargetAmazonEmrOperationsApiOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetOnClusterAppUiPresignedUrlErrorBody]:
        """The presigned URL properties for the cluster's application user interface.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#GetOnClusterAppUIPresignedURL"),
            headers=[
                param[XAmzTargetAmazonEmrOperationsApiOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_on_cluster_app_ui_presigned_url_error_mapper,
            request_options=request_options,
        )

    async def get_persistent_app_ui_presigned_url(
        self,
        x_amz_target: XAmzTargetGetPersistentAppUiPresignedUrlOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetPersistentAppUiPresignedUrlErrorBody]:
        """The presigned URL properties for the cluster's application user interface.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api(
                "/#GetPersistentAppUIPresignedURL"
            ),
            headers=[
                param[XAmzTargetGetPersistentAppUiPresignedUrlOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_persistent_app_ui_presigned_url_error_mapper,
            request_options=request_options,
        )

    async def get_resource_dashboard(
        self,
        application_id: str,
        resource_id: str,
        resource_type: str,
        *,
        access_system_profile_logs: bool | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[GetResourceDashboardResponse, GetResourceDashboardErrorBody]:
        """Returns a URL that you can use to access the application UIs for a specified resource, such as a session. For
        resources in a running state, the application UI is a live user interface such as the Spark web UI. For
        terminated resources, the application UI is a persistent application user interface such as the Spark History
        Server. The URL is valid for one hour after you generate it. To access the application UI after that hour
        elapses, you must invoke the API again to generate a new URL.

        Args:
            application_id: The ID of the application that the resource belongs to.
            resource_id: The ID of the resource.
            resource_type: The type of resource to access the dashboard for. Currently, only Session is supported.
            access_system_profile_logs: Allows access to system profile logs for Lake Formation-enabled sessions.
                Default is false.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/dashboard"),
            path_params=[param[str]("applicationId", application_id)],
            query_params=[
                param[str]("resourceId", resource_id),
                param[str]("resourceType", resource_type),
                param[bool | None]("accessSystemProfileLogs", access_system_profile_logs),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetResourceDashboardResponse],
            error_mapper=get_resource_dashboard_error_mapper,
            request_options=request_options,
        )

    async def get_session_endpoint2(
        self,
        x_amz_target: XAmzTargetGetSessionEndpointOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, GetSessionEndpoint2ErrorBody]:
        """Returns the Spark Connect endpoint URL and a time-limited authentication token for the specified session. Use
        the endpoint and token to connect a PySpark client to the session. Call this operation again when the token
        expires to obtain a new one.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#GetSessionEndpoint"),
            headers=[
                param[XAmzTargetGetSessionEndpointOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=get_session_endpoint2_error_mapper,
            request_options=request_options,
        )

    async def get_session_endpoint_amazon_emr_operations_api(
        self, application_id: str, session_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[GetSessionEndpointResponse, GetSessionEndpointAmazonEmrOperationsApiErrorBody]:
        """Returns the session endpoint URL and a time-limited authentication token for the specified session. Use the
        endpoint and token to connect a client to the session. Call this operation again when the authentication token
        expires to obtain a new token.

        Args:
            application_id: The ID of the application that the session belongs to.
            session_id: The ID of the session.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/sessions/{sessionId}/endpoint"),
            path_params=[param[str]("applicationId", application_id), param[str]("sessionId", session_id)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[GetSessionEndpointResponse],
            error_mapper=get_session_endpoint_amazon_emr_operations_api_error_mapper,
            request_options=request_options,
        )

    async def list_bootstrap_actions(
        self,
        x_amz_target: XAmzTargetListBootstrapActionsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListBootstrapActionsErrorBody]:
        """Provides information about the bootstrap actions associated with a cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListBootstrapActions"),
            headers=[
                param[XAmzTargetListBootstrapActionsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_bootstrap_actions_error_mapper,
            request_options=request_options,
        )

    async def list_instances(
        self, x_amz_target: XAmzTargetListInstancesOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, ListInstancesErrorBody]:
        """Provides information for all active Amazon EC2 instances and Amazon EC2 instances terminated in the last 30
        days, up to a maximum of 2,000. Amazon EC2 instances in any of the following states are considered active:
        AWAITING_FULFILLMENT, PROVISIONING, BOOTSTRAPPING, RUNNING.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListInstances"),
            headers=[
                param[XAmzTargetListInstancesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_instances_error_mapper,
            request_options=request_options,
        )

    async def list_job_run_attempts(
        self,
        application_id: str,
        job_run_id: str,
        *,
        next_token: str | None = None,
        max_results: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ListJobRunAttemptsResponse, ListJobRunAttemptsErrorBody]:
        """Lists all attempt of a job run.

        Args:
            application_id: The ID of the application for which to list job runs.
            job_run_id: The ID of the job run to list.
            next_token: The token for the next set of job run attempt results.
            max_results: The maximum number of job run attempts to list.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/applications/{applicationId}/jobruns/{jobRunId}/attempts"),
            path_params=[param[str]("applicationId", application_id), param[str]("jobRunId", job_run_id)],
            query_params=[param[str | None]("nextToken", next_token), param[int | None]("maxResults", max_results)],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[ListJobRunAttemptsResponse],
            error_mapper=list_job_run_attempts_error_mapper,
            request_options=request_options,
        )

    async def list_release_labels(
        self,
        x_amz_target: XAmzTargetListReleaseLabelsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListReleaseLabelsErrorBody]:
        """Retrieves release labels of Amazon EMR services in the Region where the API is called.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListReleaseLabels"),
            headers=[
                param[XAmzTargetListReleaseLabelsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_release_labels_error_mapper,
            request_options=request_options,
        )

    async def list_supported_instance_types(
        self,
        x_amz_target: XAmzTargetListSupportedInstanceTypesOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, ListSupportedInstanceTypesErrorBody]:
        """A list of the instance types that Amazon EMR supports. You can filter the list by Amazon Web Services Region
        and Amazon EMR release.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#ListSupportedInstanceTypes"),
            headers=[
                param[XAmzTargetListSupportedInstanceTypesOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=list_supported_instance_types_error_mapper,
            request_options=request_options,
        )

    async def put_auto_scaling_policy(
        self,
        x_amz_target: XAmzTargetPutAutoScalingPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates or updates an automatic scaling policy for a core instance group or task instance group in an Amazon
        EMR cluster. The automatic scaling policy defines how an instance group dynamically adds and terminates Amazon
        EC2 instances in response to the value of a CloudWatch metric.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#PutAutoScalingPolicy"),
            headers=[
                param[XAmzTargetPutAutoScalingPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def put_block_public_access_configuration(
        self,
        x_amz_target: XAmzTargetPutBlockPublicAccessConfigurationOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, PutBlockPublicAccessConfigurationErrorBody]:
        """Creates or updates an Amazon EMR block public access configuration for your Amazon Web Services account in
        the current Region. For more information see Configure Block Public Access for Amazon EMR in the Amazon EMR
        Management Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api(
                "/#PutBlockPublicAccessConfiguration"
            ),
            headers=[
                param[XAmzTargetPutBlockPublicAccessConfigurationOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=put_block_public_access_configuration_error_mapper,
            request_options=request_options,
        )

    async def remove_auto_scaling_policy(
        self,
        x_amz_target: XAmzTargetRemoveAutoScalingPolicyOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Removes an automatic scaling policy from a specified instance group within an Amazon EMR cluster.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#RemoveAutoScalingPolicy"),
            headers=[
                param[XAmzTargetRemoveAutoScalingPolicyOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def remove_tags(
        self, x_amz_target: XAmzTargetRemoveTagsOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RemoveTagsErrorBody]:
        """Removes tags from an Amazon EMR resource, such as a cluster or Amazon EMR Studio. Tags make it easier to
        associate resources in various ways, such as grouping clusters to track your Amazon EMR resource allocation
        costs. For more information, see Tag Clusters. The following example removes the stack tag with value Prod from
        a cluster:

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#RemoveTags"),
            headers=[
                param[XAmzTargetRemoveTagsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=remove_tags_error_mapper,
            request_options=request_options,
        )

    async def run_job_flow2(
        self, x_amz_target: XAmzTargetRunJobFlowOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, RunJobFlow2ErrorBody]:
        """RunJobFlow creates and starts running a new cluster (job flow). The cluster runs the steps specified. After
        the steps complete, the cluster stops and the HDFS partition is lost. To prevent loss of data, configure the
        last step of the job flow to store results in Amazon S3. If the JobFlowInstancesConfig
        KeepJobFlowAliveWhenNoSteps parameter is set to TRUE, the cluster transitions to the WAITING state rather than
        shutting down after the steps have completed. For additional protection, you can set the JobFlowInstancesConfig
        TerminationProtected parameter to TRUE to lock the cluster and prevent it from being terminated by API call,
        user intervention, or in the event of a job flow error. A maximum of 256 steps are allowed in each job flow. If
        your cluster is long-running (such as a Hive data warehouse) or complex, you may require more than 256 steps to
        process your data. You can bypass the 256-step limitation in various ways, including using the SSH shell to
        connect to the master node and submitting queries directly to the software running on the master node, such as
        Hive and Hadoop. For long-running clusters, we recommend that you periodically store your results. The instance
        fleets co

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#RunJobFlow"),
            headers=[
                param[XAmzTargetRunJobFlowOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=run_job_flow2_error_mapper,
            request_options=request_options,
        )

    async def set_keep_job_flow_alive_when_no_steps(
        self,
        x_amz_target: XAmzTargetSetKeepJobFlowAliveWhenNoStepsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetKeepJobFlowAliveWhenNoStepsErrorBody]:
        """You can use the SetKeepJobFlowAliveWhenNoSteps to configure a cluster (job flow) to terminate after the step
        execution, i.e., all your steps are executed. If you want a transient cluster that shuts down after the last of
        the current executing steps are completed, you can configure SetKeepJobFlowAliveWhenNoSteps to false. If you
        want a long running cluster, configure SetKeepJobFlowAliveWhenNoSteps to true. For more information, see
        Managing Cluster Termination in the Amazon EMR Management Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api(
                "/#SetKeepJobFlowAliveWhenNoSteps"
            ),
            headers=[
                param[XAmzTargetSetKeepJobFlowAliveWhenNoStepsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_keep_job_flow_alive_when_no_steps_error_mapper,
            request_options=request_options,
        )

    async def set_termination_protection(
        self,
        x_amz_target: XAmzTargetSetTerminationProtectionOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetTerminationProtectionErrorBody]:
        """SetTerminationProtection locks a cluster (job flow) so the Amazon EC2 instances in the cluster cannot be
        terminated by user intervention, an API call, or in the event of a job-flow error. The cluster still terminates
        upon successful completion of the job flow. Calling SetTerminationProtection on a cluster is similar to calling
        the Amazon EC2 DisableAPITermination API on all Amazon EC2 instances in a cluster. SetTerminationProtection is
        used to prevent accidental termination of a cluster and to ensure that in the event of an error, the instances
        persist so that you can recover any data stored in their ephemeral instance storage. To terminate a cluster that
        has been locked by setting SetTerminationProtection to true, you must first unlock the job flow by a subsequent
        call to SetTerminationProtection in which you set the value to false. For more information, see Managing Cluster
        Termination in the Amazon EMR Management Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#SetTerminationProtection"),
            headers=[
                param[XAmzTargetSetTerminationProtectionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_termination_protection_error_mapper,
            request_options=request_options,
        )

    async def set_unhealthy_node_replacement(
        self,
        x_amz_target: XAmzTargetSetUnhealthyNodeReplacementOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetUnhealthyNodeReplacementErrorBody]:
        """Specify whether to enable unhealthy node replacement, which lets Amazon EMR gracefully replace core nodes on
        a cluster if any nodes become unhealthy. For example, a node becomes unhealthy if disk usage is above 90%. If
        unhealthy node replacement is on and TerminationProtected are off, Amazon EMR immediately terminates the
        unhealthy core nodes. To use unhealthy node replacement and retain unhealthy core nodes, use to turn on
        termination protection. In such cases, Amazon EMR adds the unhealthy nodes to a denylist, reducing job
        interruptions and failures. If unhealthy node replacement is on, Amazon EMR notifies YARN and other applications
        on the cluster to stop scheduling tasks with these nodes, moves the data, and then terminates the nodes. For
        more information, see graceful node replacement in the Amazon EMR Management Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#SetUnhealthyNodeReplacement"),
            headers=[
                param[XAmzTargetSetUnhealthyNodeReplacementOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_unhealthy_node_replacement_error_mapper,
            request_options=request_options,
        )

    async def set_visible_to_all_users(
        self,
        x_amz_target: XAmzTargetSetVisibleToAllUsersOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, SetVisibleToAllUsersErrorBody]:
        """The SetVisibleToAllUsers parameter is no longer supported. Your cluster may be visible to all users in your
        account. To restrict cluster access using an IAM policy, see Identity and Access Management for Amazon EMR. Sets
        the Cluster$VisibleToAllUsers value for an Amazon EMR cluster. When true, IAM principals in the Amazon Web
        Services account can perform Amazon EMR cluster actions that their IAM policies allow. When false, only the IAM
        principal that created the cluster and the Amazon Web Services account root user can perform Amazon EMR actions
        on the cluster, regardless of IAM permissions policies attached to other IAM principals. This action works on
        running clusters. When you create a cluster, use the RunJobFlowInput$VisibleToAllUsers parameter. For more
        information, see Understanding the Amazon EMR Cluster VisibleToAllUsers Setting in the Amazon EMR Management
        Guide.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#SetVisibleToAllUsers"),
            headers=[
                param[XAmzTargetSetVisibleToAllUsersOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=set_visible_to_all_users_error_mapper,
            request_options=request_options,
        )

    async def start_application(
        self, application_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StartApplicationErrorBody]:
        """Starts a specified application and initializes initial capacity if configured.

        Args:
            application_id: The ID of the application to start.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/start"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=start_application_error_mapper,
            request_options=request_options,
        )

    async def stop_application(
        self, application_id: str, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[dict[str, Any], StopApplicationErrorBody]:
        """Stops a specified application and releases initial capacity if configured. All scheduled and running jobs
        must be completed or cancelled before stopping an application.

        Args:
            application_id: The ID of the application to stop.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/applications/{applicationId}/stop"),
            path_params=[param[str]("applicationId", application_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.sigv4,
            decoder=async_json_decoder[dict[str, Any]],
            error_mapper=stop_application_error_mapper,
            request_options=request_options,
        )

    async def terminate_job_flows(
        self,
        x_amz_target: XAmzTargetTerminateJobFlowsOrStr,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, TerminateJobFlowsErrorBody]:
        """TerminateJobFlows shuts a list of clusters (job flows) down. When a job flow is shut down, any step not yet
        completed is canceled and the Amazon EC2 instances on which the cluster is running are stopped. Any log files
        not already saved are uploaded to Amazon S3 if a LogUri was specified when the cluster was created. The maximum
        number of clusters allowed is 10. The call to TerminateJobFlows is asynchronous. Depending on the configuration
        of the cluster, it may take up to 1-5 minutes for the cluster to completely terminate and release allocated
        resources, such as Amazon EC2 instances.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#TerminateJobFlows"),
            headers=[
                param[XAmzTargetTerminateJobFlowsOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=terminate_job_flows_error_mapper,
            request_options=request_options,
        )

    async def terminate_session(
        self, x_amz_target: XAmzTargetTerminateSessionOrStr, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[None, TerminateSessionErrorBody]:
        """Terminates an active session. After you call this operation, the session enters the TERMINATING state and
        then transitions to TERMINATED.

        Args:
            x_amz_target: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default_amazon_emr_auto_termination_policy_api("/#TerminateSession"),
            headers=[
                param[XAmzTargetTerminateSessionOrStr]("X-Amz-Target", x_amz_target),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=terminate_session_error_mapper,
            request_options=request_options,
        )
