from . import enums
from .add_instance_fleet_input import AddInstanceFleetInput, AddInstanceFleetInputDict
from .add_instance_fleet_output import AddInstanceFleetOutput, AddInstanceFleetOutputDict
from .add_instance_groups_input import AddInstanceGroupsInput, AddInstanceGroupsInputDict
from .add_instance_groups_output import AddInstanceGroupsOutput, AddInstanceGroupsOutputDict
from .add_job_flow_steps_input import AddJobFlowStepsInput, AddJobFlowStepsInputDict
from .add_job_flow_steps_output import AddJobFlowStepsOutput, AddJobFlowStepsOutputDict
from .add_tags_input import AddTagsInput, AddTagsInputDict
from .application import Application, ApplicationDict
from .application_summary import ApplicationSummary, ApplicationSummaryDict
from .applications_jobruns_request import ApplicationsJobrunsRequest, ApplicationsJobrunsRequestDict
from .applications_request import ApplicationsRequest, ApplicationsRequestDict
from .applications_request_update_application import (
    ApplicationsRequestUpdateApplication,
    ApplicationsRequestUpdateApplicationDict,
)
from .applications_sessions_request import ApplicationsSessionsRequest, ApplicationsSessionsRequestDict
from .authentication_configuration import AuthenticationConfiguration, AuthenticationConfigurationDict
from .authorization_configuration import AuthorizationConfiguration, AuthorizationConfigurationDict
from .auto_scaling_policy import AutoScalingPolicy, AutoScalingPolicyDict
from .auto_scaling_policy_description import AutoScalingPolicyDescription, AutoScalingPolicyDescriptionDict
from .auto_scaling_policy_state_change_reason import (
    AutoScalingPolicyStateChangeReason,
    AutoScalingPolicyStateChangeReasonDict,
)
from .auto_scaling_policy_status import AutoScalingPolicyStatus, AutoScalingPolicyStatusDict
from .auto_start_config import AutoStartConfig, AutoStartConfigDict
from .auto_stop_config import AutoStopConfig, AutoStopConfigDict
from .auto_termination_policy import AutoTerminationPolicy, AutoTerminationPolicyDict
from .block_public_access_configuration import BlockPublicAccessConfiguration, BlockPublicAccessConfigurationDict
from .block_public_access_configuration_metadata import (
    BlockPublicAccessConfigurationMetadata,
    BlockPublicAccessConfigurationMetadataDict,
)
from .bootstrap_action_config import BootstrapActionConfig, BootstrapActionConfigDict
from .bootstrap_action_detail import BootstrapActionDetail, BootstrapActionDetailDict
from .cancel_job_run_response import CancelJobRunResponse, CancelJobRunResponseDict
from .cancel_steps_info import CancelStepsInfo, CancelStepsInfoDict
from .cancel_steps_input import CancelStepsInput, CancelStepsInputDict
from .cancel_steps_output import CancelStepsOutput, CancelStepsOutputDict
from .certificate import Certificate, CertificateDict
from .cloud_watch_alarm_definition import CloudWatchAlarmDefinition, CloudWatchAlarmDefinitionDict
from .cloud_watch_log_configuration import CloudWatchLogConfiguration, CloudWatchLogConfigurationDict
from .cloud_watch_logging_configuration import CloudWatchLoggingConfiguration, CloudWatchLoggingConfigurationDict
from .cloud_watch_monitoring_configuration import (
    CloudWatchMonitoringConfiguration,
    CloudWatchMonitoringConfigurationDict,
)
from .cluster import Cluster, ClusterDict
from .cluster_state_change_reason import ClusterStateChangeReason, ClusterStateChangeReasonDict
from .cluster_status import ClusterStatus, ClusterStatusDict
from .cluster_summary import ClusterSummary, ClusterSummaryDict
from .cluster_timeline import ClusterTimeline, ClusterTimelineDict
from .command import Command, CommandDict
from .compute_limits import ComputeLimits, ComputeLimitsDict
from .configuration import Configuration, ConfigurationDict
from .configuration_overrides import ConfigurationOverrides, ConfigurationOverridesDict
from .conflict_exception import ConflictException, ConflictExceptionDict
from .conflict_exception_error import ConflictExceptionError, ConflictExceptionErrorDict
from .container_info import ContainerInfo, ContainerInfoDict
from .container_log_rotation_configuration import (
    ContainerLogRotationConfiguration,
    ContainerLogRotationConfigurationDict,
)
from .container_provider import ContainerProvider, ContainerProviderDict
from .create_application_response import CreateApplicationResponse, CreateApplicationResponseDict
from .create_job_template_response import CreateJobTemplateResponse, CreateJobTemplateResponseDict
from .create_managed_endpoint_response import CreateManagedEndpointResponse, CreateManagedEndpointResponseDict
from .create_persistent_app_ui_input import CreatePersistentAppUiInput, CreatePersistentAppUiInputDict
from .create_persistent_app_ui_output import CreatePersistentAppUiOutput, CreatePersistentAppUiOutputDict
from .create_security_configuration_input import CreateSecurityConfigurationInput, CreateSecurityConfigurationInputDict
from .create_security_configuration_output import (
    CreateSecurityConfigurationOutput,
    CreateSecurityConfigurationOutputDict,
)
from .create_security_configuration_response import (
    CreateSecurityConfigurationResponse,
    CreateSecurityConfigurationResponseDict,
)
from .create_studio_input import CreateStudioInput, CreateStudioInputDict
from .create_studio_output import CreateStudioOutput, CreateStudioOutputDict
from .create_studio_session_mapping_input import CreateStudioSessionMappingInput, CreateStudioSessionMappingInputDict
from .create_virtual_cluster_response import CreateVirtualClusterResponse, CreateVirtualClusterResponseDict
from .credentials import Credentials, CredentialsDict
from .delete_job_template_response import DeleteJobTemplateResponse, DeleteJobTemplateResponseDict
from .delete_managed_endpoint_response import DeleteManagedEndpointResponse, DeleteManagedEndpointResponseDict
from .delete_security_configuration_input import DeleteSecurityConfigurationInput, DeleteSecurityConfigurationInputDict
from .delete_security_configuration_response import (
    DeleteSecurityConfigurationResponse,
    DeleteSecurityConfigurationResponseDict,
)
from .delete_studio_input import DeleteStudioInput, DeleteStudioInputDict
from .delete_studio_session_mapping_input import DeleteStudioSessionMappingInput, DeleteStudioSessionMappingInputDict
from .delete_virtual_cluster_response import DeleteVirtualClusterResponse, DeleteVirtualClusterResponseDict
from .describe_cluster_input import DescribeClusterInput, DescribeClusterInputDict
from .describe_cluster_output import DescribeClusterOutput, DescribeClusterOutputDict
from .describe_job_flows_input import DescribeJobFlowsInput, DescribeJobFlowsInputDict
from .describe_job_flows_output import DescribeJobFlowsOutput, DescribeJobFlowsOutputDict
from .describe_job_run_response import DescribeJobRunResponse, DescribeJobRunResponseDict
from .describe_job_template_response import DescribeJobTemplateResponse, DescribeJobTemplateResponseDict
from .describe_managed_endpoint_response import DescribeManagedEndpointResponse, DescribeManagedEndpointResponseDict
from .describe_notebook_execution_input import DescribeNotebookExecutionInput, DescribeNotebookExecutionInputDict
from .describe_notebook_execution_output import DescribeNotebookExecutionOutput, DescribeNotebookExecutionOutputDict
from .describe_persistent_app_ui_input import DescribePersistentAppUiInput, DescribePersistentAppUiInputDict
from .describe_persistent_app_ui_output import DescribePersistentAppUiOutput, DescribePersistentAppUiOutputDict
from .describe_release_label_input import DescribeReleaseLabelInput, DescribeReleaseLabelInputDict
from .describe_release_label_output import DescribeReleaseLabelOutput, DescribeReleaseLabelOutputDict
from .describe_security_configuration_input import (
    DescribeSecurityConfigurationInput,
    DescribeSecurityConfigurationInputDict,
)
from .describe_security_configuration_output import (
    DescribeSecurityConfigurationOutput,
    DescribeSecurityConfigurationOutputDict,
)
from .describe_security_configuration_response import (
    DescribeSecurityConfigurationResponse,
    DescribeSecurityConfigurationResponseDict,
)
from .describe_step_input import DescribeStepInput, DescribeStepInputDict
from .describe_step_output import DescribeStepOutput, DescribeStepOutputDict
from .describe_studio_input import DescribeStudioInput, DescribeStudioInputDict
from .describe_studio_output import DescribeStudioOutput, DescribeStudioOutputDict
from .describe_virtual_cluster_response import DescribeVirtualClusterResponse, DescribeVirtualClusterResponseDict
from .disk_encryption_configuration import DiskEncryptionConfiguration, DiskEncryptionConfigurationDict
from .ebs_block_device import EbsBlockDevice, EbsBlockDeviceDict
from .ebs_block_device_config import EbsBlockDeviceConfig, EbsBlockDeviceConfigDict
from .ebs_configuration import EbsConfiguration, EbsConfigurationDict
from .ebs_volume import EbsVolume, EbsVolumeDict
from .ec2_instance_attributes import Ec2InstanceAttributes, Ec2InstanceAttributesDict
from .eks_info import EksInfo, EksInfoDict
from .eks_request_throttled_exception import EksRequestThrottledException, EksRequestThrottledExceptionDict
from .eks_request_throttled_exception_error import (
    EksRequestThrottledExceptionError,
    EksRequestThrottledExceptionErrorDict,
)
from .emr_containers_config import EmrContainersConfig, EmrContainersConfigDict
from .emr_containers_configuration import EmrContainersConfiguration, EmrContainersConfigurationDict
from .emr_containers_credentials import EmrContainersCredentials, EmrContainersCredentialsDict
from .emr_containers_internal_server_exception import (
    EmrContainersInternalServerException,
    EmrContainersInternalServerExceptionDict,
)
from .emr_containers_internal_server_exception_error import (
    EmrContainersInternalServerExceptionError,
    EmrContainersInternalServerExceptionErrorDict,
)
from .emr_containers_monitoring_configuration import (
    EmrContainersMonitoringConfiguration,
    EmrContainersMonitoringConfigurationDict,
)
from .emr_containers_s3_monitoring_configuration import (
    EmrContainersS3MonitoringConfiguration,
    EmrContainersS3MonitoringConfigurationDict,
)
from .emr_serverless_application import EmrServerlessApplication, EmrServerlessApplicationDict
from .emr_serverless_cancel_job_run_response import (
    EmrServerlessCancelJobRunResponse,
    EmrServerlessCancelJobRunResponseDict,
)
from .emr_serverless_configuration import EmrServerlessConfiguration, EmrServerlessConfigurationDict
from .emr_serverless_configuration_overrides import (
    EmrServerlessConfigurationOverrides,
    EmrServerlessConfigurationOverridesDict,
)
from .emr_serverless_identity_center_configuration import (
    EmrServerlessIdentityCenterConfiguration,
    EmrServerlessIdentityCenterConfigurationDict,
)
from .emr_serverless_internal_server_exception import (
    EmrServerlessInternalServerException,
    EmrServerlessInternalServerExceptionDict,
)
from .emr_serverless_internal_server_exception_error import (
    EmrServerlessInternalServerExceptionError,
    EmrServerlessInternalServerExceptionErrorDict,
)
from .emr_serverless_job_driver import EmrServerlessJobDriver, EmrServerlessJobDriverDict
from .emr_serverless_job_run import EmrServerlessJobRun, EmrServerlessJobRunDict
from .emr_serverless_list_job_runs_response import (
    EmrServerlessListJobRunsResponse,
    EmrServerlessListJobRunsResponseDict,
)
from .emr_serverless_monitoring_configuration import (
    EmrServerlessMonitoringConfiguration,
    EmrServerlessMonitoringConfigurationDict,
)
from .emr_serverless_resource_not_found_exception import (
    EmrServerlessResourceNotFoundException,
    EmrServerlessResourceNotFoundExceptionDict,
)
from .emr_serverless_resource_not_found_exception_error import (
    EmrServerlessResourceNotFoundExceptionError,
    EmrServerlessResourceNotFoundExceptionErrorDict,
)
from .emr_serverless_s3_monitoring_configuration import (
    EmrServerlessS3MonitoringConfiguration,
    EmrServerlessS3MonitoringConfigurationDict,
)
from .emr_serverless_scheduler_configuration import (
    EmrServerlessSchedulerConfiguration,
    EmrServerlessSchedulerConfigurationDict,
)
from .emr_serverless_session import EmrServerlessSession, EmrServerlessSessionDict
from .emr_serverless_start_job_run_response import (
    EmrServerlessStartJobRunResponse,
    EmrServerlessStartJobRunResponseDict,
)
from .emr_serverless_validation_exception import EmrServerlessValidationException, EmrServerlessValidationExceptionDict
from .emr_serverless_validation_exception_error import (
    EmrServerlessValidationExceptionError,
    EmrServerlessValidationExceptionErrorDict,
)
from .encryption_configuration import EncryptionConfiguration, EncryptionConfigurationDict
from .endpoint import Endpoint, EndpointDict
from .error_detail import ErrorDetail, ErrorDetailDict
from .execution_engine_config import ExecutionEngineConfig, ExecutionEngineConfigDict
from .failure_details import FailureDetails, FailureDetailsDict
from .get_application_response import GetApplicationResponse, GetApplicationResponseDict
from .get_auto_termination_policy_input import GetAutoTerminationPolicyInput, GetAutoTerminationPolicyInputDict
from .get_auto_termination_policy_output import GetAutoTerminationPolicyOutput, GetAutoTerminationPolicyOutputDict
from .get_block_public_access_configuration_output import (
    GetBlockPublicAccessConfigurationOutput,
    GetBlockPublicAccessConfigurationOutputDict,
)
from .get_cluster_session_credentials_input import (
    GetClusterSessionCredentialsInput,
    GetClusterSessionCredentialsInputDict,
)
from .get_cluster_session_credentials_output import (
    GetClusterSessionCredentialsOutput,
    GetClusterSessionCredentialsOutputDict,
)
from .get_dashboard_for_job_run_response import GetDashboardForJobRunResponse, GetDashboardForJobRunResponseDict
from .get_job_run_response import GetJobRunResponse, GetJobRunResponseDict
from .get_managed_endpoint_session_credentials_response import (
    GetManagedEndpointSessionCredentialsResponse,
    GetManagedEndpointSessionCredentialsResponseDict,
)
from .get_managed_scaling_policy_input import GetManagedScalingPolicyInput, GetManagedScalingPolicyInputDict
from .get_managed_scaling_policy_output import GetManagedScalingPolicyOutput, GetManagedScalingPolicyOutputDict
from .get_on_cluster_app_ui_presigned_url_input import (
    GetOnClusterAppUiPresignedUrlInput,
    GetOnClusterAppUiPresignedUrlInputDict,
)
from .get_on_cluster_app_ui_presigned_url_output import (
    GetOnClusterAppUiPresignedUrlOutput,
    GetOnClusterAppUiPresignedUrlOutputDict,
)
from .get_persistent_app_ui_presigned_url_input import (
    GetPersistentAppUiPresignedUrlInput,
    GetPersistentAppUiPresignedUrlInputDict,
)
from .get_persistent_app_ui_presigned_url_output import (
    GetPersistentAppUiPresignedUrlOutput,
    GetPersistentAppUiPresignedUrlOutputDict,
)
from .get_resource_dashboard_response import GetResourceDashboardResponse, GetResourceDashboardResponseDict
from .get_session_endpoint_input import GetSessionEndpointInput, GetSessionEndpointInputDict
from .get_session_endpoint_output import GetSessionEndpointOutput, GetSessionEndpointOutputDict
from .get_session_endpoint_response import GetSessionEndpointResponse, GetSessionEndpointResponseDict
from .get_session_input import GetSessionInput, GetSessionInputDict
from .get_session_output import GetSessionOutput, GetSessionOutputDict
from .get_session_response import GetSessionResponse, GetSessionResponseDict
from .get_studio_session_mapping_input import GetStudioSessionMappingInput, GetStudioSessionMappingInputDict
from .get_studio_session_mapping_output import GetStudioSessionMappingOutput, GetStudioSessionMappingOutputDict
from .hadoop_jar_step_config import HadoopJarStepConfig, HadoopJarStepConfigDict
from .hadoop_step_config import HadoopStepConfig, HadoopStepConfigDict
from .hive import Hive, HiveDict
from .iam_configuration import IamConfiguration, IamConfigurationDict
from .identity_center_configuration import IdentityCenterConfiguration, IdentityCenterConfigurationDict
from .identity_center_configuration_input import IdentityCenterConfigurationInput, IdentityCenterConfigurationInputDict
from .image_configuration import ImageConfiguration, ImageConfigurationDict
from .image_configuration_input import ImageConfigurationInput, ImageConfigurationInputDict
from .in_transit_encryption_configuration import InTransitEncryptionConfiguration, InTransitEncryptionConfigurationDict
from .initial_capacity_config import InitialCapacityConfig, InitialCapacityConfigDict
from .instance import Instance, InstanceDict
from .instance_fleet import InstanceFleet, InstanceFleetDict
from .instance_fleet_config import InstanceFleetConfig, InstanceFleetConfigDict
from .instance_fleet_modify_config import InstanceFleetModifyConfig, InstanceFleetModifyConfigDict
from .instance_fleet_provisioning_specifications import (
    InstanceFleetProvisioningSpecifications,
    InstanceFleetProvisioningSpecificationsDict,
)
from .instance_fleet_resizing_specifications import (
    InstanceFleetResizingSpecifications,
    InstanceFleetResizingSpecificationsDict,
)
from .instance_fleet_state_change_reason import InstanceFleetStateChangeReason, InstanceFleetStateChangeReasonDict
from .instance_fleet_status import InstanceFleetStatus, InstanceFleetStatusDict
from .instance_fleet_timeline import InstanceFleetTimeline, InstanceFleetTimelineDict
from .instance_group import InstanceGroup, InstanceGroupDict
from .instance_group_config import InstanceGroupConfig, InstanceGroupConfigDict
from .instance_group_config_amazon_emr_operations_api import (
    InstanceGroupConfigAmazonEmrOperationsApi,
    InstanceGroupConfigAmazonEmrOperationsApiDict,
)
from .instance_group_detail import InstanceGroupDetail, InstanceGroupDetailDict
from .instance_group_modify_config import InstanceGroupModifyConfig, InstanceGroupModifyConfigDict
from .instance_group_state_change_reason import InstanceGroupStateChangeReason, InstanceGroupStateChangeReasonDict
from .instance_group_status import InstanceGroupStatus, InstanceGroupStatusDict
from .instance_group_timeline import InstanceGroupTimeline, InstanceGroupTimelineDict
from .instance_resize_policy import InstanceResizePolicy, InstanceResizePolicyDict
from .instance_state_change_reason import InstanceStateChangeReason, InstanceStateChangeReasonDict
from .instance_status import InstanceStatus, InstanceStatusDict
from .instance_timeline import InstanceTimeline, InstanceTimelineDict
from .instance_type_config import InstanceTypeConfig, InstanceTypeConfigDict
from .instance_type_specification import InstanceTypeSpecification, InstanceTypeSpecificationDict
from .interactive_configuration import InteractiveConfiguration, InteractiveConfigurationDict
from .internal_server_exception import InternalServerException, InternalServerExceptionDict
from .internal_server_exception_error import InternalServerExceptionError, InternalServerExceptionErrorDict
from .invalid_request_exception import InvalidRequestException, InvalidRequestExceptionDict
from .invalid_request_exception_error import InvalidRequestExceptionError, InvalidRequestExceptionErrorDict
from .job_driver import JobDriver, JobDriverDict
from .job_flow_detail import JobFlowDetail, JobFlowDetailDict
from .job_flow_execution_status_detail import JobFlowExecutionStatusDetail, JobFlowExecutionStatusDetailDict
from .job_flow_instances_config import JobFlowInstancesConfig, JobFlowInstancesConfigDict
from .job_flow_instances_detail import JobFlowInstancesDetail, JobFlowInstancesDetailDict
from .job_level_cost_allocation_configuration import (
    JobLevelCostAllocationConfiguration,
    JobLevelCostAllocationConfigurationDict,
)
from .job_run import JobRun, JobRunDict
from .job_run_attempt_summary import JobRunAttemptSummary, JobRunAttemptSummaryDict
from .job_run_execution_iam_policy import JobRunExecutionIamPolicy, JobRunExecutionIamPolicyDict
from .job_run_summary import JobRunSummary, JobRunSummaryDict
from .job_template import JobTemplate, JobTemplateDict
from .job_template_data import JobTemplateData, JobTemplateDataDict
from .jobtemplates_request import JobtemplatesRequest, JobtemplatesRequestDict
from .kerberos_attributes import KerberosAttributes, KerberosAttributesDict
from .key_value import KeyValue, KeyValueDict
from .lake_formation_configuration import LakeFormationConfiguration, LakeFormationConfigurationDict
from .list_applications_response import ListApplicationsResponse, ListApplicationsResponseDict
from .list_bootstrap_actions_input import ListBootstrapActionsInput, ListBootstrapActionsInputDict
from .list_bootstrap_actions_output import ListBootstrapActionsOutput, ListBootstrapActionsOutputDict
from .list_clusters_input import ListClustersInput, ListClustersInputDict
from .list_clusters_output import ListClustersOutput, ListClustersOutputDict
from .list_instance_fleets_input import ListInstanceFleetsInput, ListInstanceFleetsInputDict
from .list_instance_fleets_output import ListInstanceFleetsOutput, ListInstanceFleetsOutputDict
from .list_instance_groups_input import ListInstanceGroupsInput, ListInstanceGroupsInputDict
from .list_instance_groups_output import ListInstanceGroupsOutput, ListInstanceGroupsOutputDict
from .list_instances_input import ListInstancesInput, ListInstancesInputDict
from .list_instances_output import ListInstancesOutput, ListInstancesOutputDict
from .list_job_run_attempts_response import ListJobRunAttemptsResponse, ListJobRunAttemptsResponseDict
from .list_job_runs_response import ListJobRunsResponse, ListJobRunsResponseDict
from .list_job_templates_response import ListJobTemplatesResponse, ListJobTemplatesResponseDict
from .list_managed_endpoints_response import ListManagedEndpointsResponse, ListManagedEndpointsResponseDict
from .list_notebook_executions_input import ListNotebookExecutionsInput, ListNotebookExecutionsInputDict
from .list_notebook_executions_output import ListNotebookExecutionsOutput, ListNotebookExecutionsOutputDict
from .list_release_labels_input import ListReleaseLabelsInput, ListReleaseLabelsInputDict
from .list_release_labels_output import ListReleaseLabelsOutput, ListReleaseLabelsOutputDict
from .list_security_configurations_input import ListSecurityConfigurationsInput, ListSecurityConfigurationsInputDict
from .list_security_configurations_output import ListSecurityConfigurationsOutput, ListSecurityConfigurationsOutputDict
from .list_security_configurations_response import (
    ListSecurityConfigurationsResponse,
    ListSecurityConfigurationsResponseDict,
)
from .list_sessions_input import ListSessionsInput, ListSessionsInputDict
from .list_sessions_output import ListSessionsOutput, ListSessionsOutputDict
from .list_sessions_response import ListSessionsResponse, ListSessionsResponseDict
from .list_steps_input import ListStepsInput, ListStepsInputDict
from .list_steps_output import ListStepsOutput, ListStepsOutputDict
from .list_studio_session_mappings_input import ListStudioSessionMappingsInput, ListStudioSessionMappingsInputDict
from .list_studio_session_mappings_output import ListStudioSessionMappingsOutput, ListStudioSessionMappingsOutputDict
from .list_studios_input import ListStudiosInput, ListStudiosInputDict
from .list_studios_output import ListStudiosOutput, ListStudiosOutputDict
from .list_supported_instance_types_input import ListSupportedInstanceTypesInput, ListSupportedInstanceTypesInputDict
from .list_supported_instance_types_output import ListSupportedInstanceTypesOutput, ListSupportedInstanceTypesOutputDict
from .list_tags_for_resource_response import ListTagsForResourceResponse, ListTagsForResourceResponseDict
from .list_virtual_clusters_response import ListVirtualClustersResponse, ListVirtualClustersResponseDict
from .managed_logs import ManagedLogs, ManagedLogsDict
from .managed_persistence_monitoring_configuration import (
    ManagedPersistenceMonitoringConfiguration,
    ManagedPersistenceMonitoringConfigurationDict,
)
from .managed_scaling_policy import ManagedScalingPolicy, ManagedScalingPolicyDict
from .maximum_allowed_resources import MaximumAllowedResources, MaximumAllowedResourcesDict
from .metric_dimension import MetricDimension, MetricDimensionDict
from .modify_cluster_input import ModifyClusterInput, ModifyClusterInputDict
from .modify_cluster_output import ModifyClusterOutput, ModifyClusterOutputDict
from .modify_instance_fleet_input import ModifyInstanceFleetInput, ModifyInstanceFleetInputDict
from .modify_instance_groups_input import ModifyInstanceGroupsInput, ModifyInstanceGroupsInputDict
from .monitoring_configuration import MonitoringConfiguration, MonitoringConfigurationDict
from .network_configuration import NetworkConfiguration, NetworkConfigurationDict
from .notebook_execution import NotebookExecution, NotebookExecutionDict
from .notebook_execution_summary import NotebookExecutionSummary, NotebookExecutionSummaryDict
from .notebook_s3_location_for_output import NotebookS3LocationForOutput, NotebookS3LocationForOutputDict
from .notebook_s3_location_from_input import NotebookS3LocationFromInput, NotebookS3LocationFromInputDict
from .on_demand_capacity_reservation_options import (
    OnDemandCapacityReservationOptions,
    OnDemandCapacityReservationOptionsDict,
)
from .on_demand_provisioning_specification import (
    OnDemandProvisioningSpecification,
    OnDemandProvisioningSpecificationDict,
)
from .on_demand_resizing_specification import OnDemandResizingSpecification, OnDemandResizingSpecificationDict
from .os_release import OsRelease, OsReleaseDict
from .output_notebook_s3_location_for_output import (
    OutputNotebookS3LocationForOutput,
    OutputNotebookS3LocationForOutputDict,
)
from .output_notebook_s3_location_from_input import (
    OutputNotebookS3LocationFromInput,
    OutputNotebookS3LocationFromInputDict,
)
from .parametric_cloud_watch_monitoring_configuration import (
    ParametricCloudWatchMonitoringConfiguration,
    ParametricCloudWatchMonitoringConfigurationDict,
)
from .parametric_configuration_overrides import ParametricConfigurationOverrides, ParametricConfigurationOverridesDict
from .parametric_monitoring_configuration import (
    ParametricMonitoringConfiguration,
    ParametricMonitoringConfigurationDict,
)
from .parametric_s3_monitoring_configuration import (
    ParametricS3MonitoringConfiguration,
    ParametricS3MonitoringConfigurationDict,
)
from .persistent_app_ui_amazon_emr_operations_api import (
    PersistentAppUiAmazonEmrOperationsApi,
    PersistentAppUiAmazonEmrOperationsApiDict,
)
from .placement_group_config import PlacementGroupConfig, PlacementGroupConfigDict
from .placement_group_config_amazon_emr_operations_api import (
    PlacementGroupConfigAmazonEmrOperationsApi,
    PlacementGroupConfigAmazonEmrOperationsApiDict,
)
from .placement_type import PlacementType, PlacementTypeDict
from .port_range import PortRange, PortRangeDict
from .prometheus_monitoring_configuration import (
    PrometheusMonitoringConfiguration,
    PrometheusMonitoringConfigurationDict,
)
from .put_auto_scaling_policy_input import PutAutoScalingPolicyInput, PutAutoScalingPolicyInputDict
from .put_auto_scaling_policy_output import PutAutoScalingPolicyOutput, PutAutoScalingPolicyOutputDict
from .put_auto_termination_policy_input import PutAutoTerminationPolicyInput, PutAutoTerminationPolicyInputDict
from .put_block_public_access_configuration_input import (
    PutBlockPublicAccessConfigurationInput,
    PutBlockPublicAccessConfigurationInputDict,
)
from .put_managed_scaling_policy_input import PutManagedScalingPolicyInput, PutManagedScalingPolicyInputDict
from .release_label_filter import ReleaseLabelFilter, ReleaseLabelFilterDict
from .remove_auto_scaling_policy_input import RemoveAutoScalingPolicyInput, RemoveAutoScalingPolicyInputDict
from .remove_auto_termination_policy_input import RemoveAutoTerminationPolicyInput, RemoveAutoTerminationPolicyInputDict
from .remove_managed_scaling_policy_input import RemoveManagedScalingPolicyInput, RemoveManagedScalingPolicyInputDict
from .remove_tags_input import RemoveTagsInput, RemoveTagsInputDict
from .request_throttled_exception import RequestThrottledException, RequestThrottledExceptionDict
from .request_throttled_exception_error import RequestThrottledExceptionError, RequestThrottledExceptionErrorDict
from .resource_not_found_exception import ResourceNotFoundException, ResourceNotFoundExceptionDict
from .resource_not_found_exception_error import ResourceNotFoundExceptionError, ResourceNotFoundExceptionErrorDict
from .resource_utilization import ResourceUtilization, ResourceUtilizationDict
from .retry_policy import RetryPolicy, RetryPolicyDict
from .retry_policy_configuration import RetryPolicyConfiguration, RetryPolicyConfigurationDict
from .retry_policy_execution import RetryPolicyExecution, RetryPolicyExecutionDict
from .run_job_flow_input import RunJobFlowInput, RunJobFlowInputDict
from .run_job_flow_input_amazon_emr_operations_api import (
    RunJobFlowInputAmazonEmrOperationsApi,
    RunJobFlowInputAmazonEmrOperationsApiDict,
)
from .run_job_flow_output import RunJobFlowOutput, RunJobFlowOutputDict
from .s3_logging_configuration import S3LoggingConfiguration, S3LoggingConfigurationDict
from .s3_monitoring_configuration import S3MonitoringConfiguration, S3MonitoringConfigurationDict
from .scaling_action import ScalingAction, ScalingActionDict
from .scaling_action_amazon_emr_instance_group_api import (
    ScalingActionAmazonEmrInstanceGroupApi,
    ScalingActionAmazonEmrInstanceGroupApiDict,
)
from .scaling_constraints import ScalingConstraints, ScalingConstraintsDict
from .scaling_rule import ScalingRule, ScalingRuleDict
from .scaling_trigger import ScalingTrigger, ScalingTriggerDict
from .scheduler_configuration import SchedulerConfiguration, SchedulerConfigurationDict
from .scheduler_status import SchedulerStatus, SchedulerStatusDict
from .script_bootstrap_action_config import ScriptBootstrapActionConfig, ScriptBootstrapActionConfigDict
from .secure_namespace_info import SecureNamespaceInfo, SecureNamespaceInfoDict
from .security_configuration import SecurityConfiguration, SecurityConfigurationDict
from .security_configuration_data import SecurityConfigurationData, SecurityConfigurationDataDict
from .security_configuration_summary import SecurityConfigurationSummary, SecurityConfigurationSummaryDict
from .securityconfigurations_request import SecurityconfigurationsRequest, SecurityconfigurationsRequestDict
from .service_quota_exceeded_exception import ServiceQuotaExceededException, ServiceQuotaExceededExceptionDict
from .service_quota_exceeded_exception_error import (
    ServiceQuotaExceededExceptionError,
    ServiceQuotaExceededExceptionErrorDict,
)
from .session import Session, SessionDict
from .session_cloud_watch_logging_configuration import (
    SessionCloudWatchLoggingConfiguration,
    SessionCloudWatchLoggingConfigurationDict,
)
from .session_configuration_overrides import SessionConfigurationOverrides, SessionConfigurationOverridesDict
from .session_managed_logging_configuration import (
    SessionManagedLoggingConfiguration,
    SessionManagedLoggingConfigurationDict,
)
from .session_mapping_detail import SessionMappingDetail, SessionMappingDetailDict
from .session_mapping_summary import SessionMappingSummary, SessionMappingSummaryDict
from .session_monitoring_configuration import SessionMonitoringConfiguration, SessionMonitoringConfigurationDict
from .session_s3_logging_configuration import SessionS3LoggingConfiguration, SessionS3LoggingConfigurationDict
from .session_summary import SessionSummary, SessionSummaryDict
from .set_keep_job_flow_alive_when_no_steps_input import (
    SetKeepJobFlowAliveWhenNoStepsInput,
    SetKeepJobFlowAliveWhenNoStepsInputDict,
)
from .set_termination_protection_input import SetTerminationProtectionInput, SetTerminationProtectionInputDict
from .set_unhealthy_node_replacement_input import SetUnhealthyNodeReplacementInput, SetUnhealthyNodeReplacementInputDict
from .set_visible_to_all_users_input import SetVisibleToAllUsersInput, SetVisibleToAllUsersInputDict
from .shrink_policy import ShrinkPolicy, ShrinkPolicyDict
from .simple_scaling_policy_configuration import SimpleScalingPolicyConfiguration, SimpleScalingPolicyConfigurationDict
from .simplified_application import SimplifiedApplication, SimplifiedApplicationDict
from .spark_sql_job_driver import SparkSqlJobDriver, SparkSqlJobDriverDict
from .spark_submit import SparkSubmit, SparkSubmitDict
from .spark_submit_job_driver import SparkSubmitJobDriver, SparkSubmitJobDriverDict
from .spot_provisioning_specification import SpotProvisioningSpecification, SpotProvisioningSpecificationDict
from .spot_resizing_specification import SpotResizingSpecification, SpotResizingSpecificationDict
from .start_job_run_response import StartJobRunResponse, StartJobRunResponseDict
from .start_notebook_execution_input import StartNotebookExecutionInput, StartNotebookExecutionInputDict
from .start_notebook_execution_output import StartNotebookExecutionOutput, StartNotebookExecutionOutputDict
from .start_session_input import StartSessionInput, StartSessionInputDict
from .start_session_output import StartSessionOutput, StartSessionOutputDict
from .start_session_response import StartSessionResponse, StartSessionResponseDict
from .step import Step, StepDict
from .step_additional_info import StepAdditionalInfo, StepAdditionalInfoDict
from .step_config import StepConfig, StepConfigDict
from .step_detail import StepDetail, StepDetailDict
from .step_execution_status_detail import StepExecutionStatusDetail, StepExecutionStatusDetailDict
from .step_monitoring_configuration import StepMonitoringConfiguration, StepMonitoringConfigurationDict
from .step_state_change_reason import StepStateChangeReason, StepStateChangeReasonDict
from .step_status import StepStatus, StepStatusDict
from .step_summary import StepSummary, StepSummaryDict
from .step_timeline import StepTimeline, StepTimelineDict
from .stop_notebook_execution_input import StopNotebookExecutionInput, StopNotebookExecutionInputDict
from .studio import Studio, StudioDict
from .studio_summary import StudioSummary, StudioSummaryDict
from .supported_instance_type import SupportedInstanceType, SupportedInstanceTypeDict
from .supported_product_config import SupportedProductConfig, SupportedProductConfigDict
from .tag_model import TagModel, TagModelDict
from .tags_request import TagsRequest, TagsRequestDict
from .template_parameter_configuration import TemplateParameterConfiguration, TemplateParameterConfigurationDict
from .terminate_job_flows_input import TerminateJobFlowsInput, TerminateJobFlowsInputDict
from .terminate_session_input import TerminateSessionInput, TerminateSessionInputDict
from .terminate_session_output import TerminateSessionOutput, TerminateSessionOutputDict
from .terminate_session_response import TerminateSessionResponse, TerminateSessionResponseDict
from .tls_certificate_configuration import TlsCertificateConfiguration, TlsCertificateConfigurationDict
from .total_resource_utilization import TotalResourceUtilization, TotalResourceUtilizationDict
from .update_application_response import UpdateApplicationResponse, UpdateApplicationResponseDict
from .update_studio_input import UpdateStudioInput, UpdateStudioInputDict
from .update_studio_session_mapping_input import UpdateStudioSessionMappingInput, UpdateStudioSessionMappingInputDict
from .update_virtual_cluster_response import UpdateVirtualClusterResponse, UpdateVirtualClusterResponseDict
from .username_password import UsernamePassword, UsernamePasswordDict
from .validation_exception import ValidationException, ValidationExceptionDict
from .validation_exception_error import ValidationExceptionError, ValidationExceptionErrorDict
from .virtual_cluster import VirtualCluster, VirtualClusterDict
from .virtualclusters_endpoints_credentials_request import (
    VirtualclustersEndpointsCredentialsRequest,
    VirtualclustersEndpointsCredentialsRequestDict,
)
from .virtualclusters_endpoints_request import VirtualclustersEndpointsRequest, VirtualclustersEndpointsRequestDict
from .virtualclusters_jobruns_request import VirtualclustersJobrunsRequest, VirtualclustersJobrunsRequestDict
from .virtualclusters_request import VirtualclustersRequest, VirtualclustersRequestDict
from .virtualclusters_request_update_virtual_cluster import (
    VirtualclustersRequestUpdateVirtualCluster,
    VirtualclustersRequestUpdateVirtualClusterDict,
)
from .volume_specification import VolumeSpecification, VolumeSpecificationDict
from .worker_resource_config import WorkerResourceConfig, WorkerResourceConfigDict
from .worker_type_specification import WorkerTypeSpecification, WorkerTypeSpecificationDict
from .worker_type_specification_input import WorkerTypeSpecificationInput, WorkerTypeSpecificationInputDict

__all__ = [
    "enums",
    "AddInstanceFleetInput",
    "AddInstanceFleetInputDict",
    "AddInstanceFleetOutput",
    "AddInstanceFleetOutputDict",
    "AddInstanceGroupsInput",
    "AddInstanceGroupsInputDict",
    "AddInstanceGroupsOutput",
    "AddInstanceGroupsOutputDict",
    "AddJobFlowStepsInput",
    "AddJobFlowStepsInputDict",
    "AddJobFlowStepsOutput",
    "AddJobFlowStepsOutputDict",
    "AddTagsInput",
    "AddTagsInputDict",
    "Application",
    "ApplicationDict",
    "ApplicationSummary",
    "ApplicationSummaryDict",
    "ApplicationsJobrunsRequest",
    "ApplicationsJobrunsRequestDict",
    "ApplicationsRequest",
    "ApplicationsRequestDict",
    "ApplicationsRequestUpdateApplication",
    "ApplicationsRequestUpdateApplicationDict",
    "ApplicationsSessionsRequest",
    "ApplicationsSessionsRequestDict",
    "AuthenticationConfiguration",
    "AuthenticationConfigurationDict",
    "AuthorizationConfiguration",
    "AuthorizationConfigurationDict",
    "AutoScalingPolicy",
    "AutoScalingPolicyDescription",
    "AutoScalingPolicyDescriptionDict",
    "AutoScalingPolicyDict",
    "AutoScalingPolicyStateChangeReason",
    "AutoScalingPolicyStateChangeReasonDict",
    "AutoScalingPolicyStatus",
    "AutoScalingPolicyStatusDict",
    "AutoStartConfig",
    "AutoStartConfigDict",
    "AutoStopConfig",
    "AutoStopConfigDict",
    "AutoTerminationPolicy",
    "AutoTerminationPolicyDict",
    "BlockPublicAccessConfiguration",
    "BlockPublicAccessConfigurationDict",
    "BlockPublicAccessConfigurationMetadata",
    "BlockPublicAccessConfigurationMetadataDict",
    "BootstrapActionConfig",
    "BootstrapActionConfigDict",
    "BootstrapActionDetail",
    "BootstrapActionDetailDict",
    "CancelJobRunResponse",
    "CancelJobRunResponseDict",
    "CancelStepsInfo",
    "CancelStepsInfoDict",
    "CancelStepsInput",
    "CancelStepsInputDict",
    "CancelStepsOutput",
    "CancelStepsOutputDict",
    "Certificate",
    "CertificateDict",
    "CloudWatchAlarmDefinition",
    "CloudWatchAlarmDefinitionDict",
    "CloudWatchLogConfiguration",
    "CloudWatchLogConfigurationDict",
    "CloudWatchLoggingConfiguration",
    "CloudWatchLoggingConfigurationDict",
    "CloudWatchMonitoringConfiguration",
    "CloudWatchMonitoringConfigurationDict",
    "Cluster",
    "ClusterDict",
    "ClusterStateChangeReason",
    "ClusterStateChangeReasonDict",
    "ClusterStatus",
    "ClusterStatusDict",
    "ClusterSummary",
    "ClusterSummaryDict",
    "ClusterTimeline",
    "ClusterTimelineDict",
    "Command",
    "CommandDict",
    "ComputeLimits",
    "ComputeLimitsDict",
    "Configuration",
    "ConfigurationDict",
    "ConfigurationOverrides",
    "ConfigurationOverridesDict",
    "ConflictException",
    "ConflictExceptionDict",
    "ConflictExceptionError",
    "ConflictExceptionErrorDict",
    "ContainerInfo",
    "ContainerInfoDict",
    "ContainerLogRotationConfiguration",
    "ContainerLogRotationConfigurationDict",
    "ContainerProvider",
    "ContainerProviderDict",
    "CreateApplicationResponse",
    "CreateApplicationResponseDict",
    "CreateJobTemplateResponse",
    "CreateJobTemplateResponseDict",
    "CreateManagedEndpointResponse",
    "CreateManagedEndpointResponseDict",
    "CreatePersistentAppUiInput",
    "CreatePersistentAppUiInputDict",
    "CreatePersistentAppUiOutput",
    "CreatePersistentAppUiOutputDict",
    "CreateSecurityConfigurationInput",
    "CreateSecurityConfigurationInputDict",
    "CreateSecurityConfigurationOutput",
    "CreateSecurityConfigurationOutputDict",
    "CreateSecurityConfigurationResponse",
    "CreateSecurityConfigurationResponseDict",
    "CreateStudioInput",
    "CreateStudioInputDict",
    "CreateStudioOutput",
    "CreateStudioOutputDict",
    "CreateStudioSessionMappingInput",
    "CreateStudioSessionMappingInputDict",
    "CreateVirtualClusterResponse",
    "CreateVirtualClusterResponseDict",
    "Credentials",
    "CredentialsDict",
    "DeleteJobTemplateResponse",
    "DeleteJobTemplateResponseDict",
    "DeleteManagedEndpointResponse",
    "DeleteManagedEndpointResponseDict",
    "DeleteSecurityConfigurationInput",
    "DeleteSecurityConfigurationInputDict",
    "DeleteSecurityConfigurationResponse",
    "DeleteSecurityConfigurationResponseDict",
    "DeleteStudioInput",
    "DeleteStudioInputDict",
    "DeleteStudioSessionMappingInput",
    "DeleteStudioSessionMappingInputDict",
    "DeleteVirtualClusterResponse",
    "DeleteVirtualClusterResponseDict",
    "DescribeClusterInput",
    "DescribeClusterInputDict",
    "DescribeClusterOutput",
    "DescribeClusterOutputDict",
    "DescribeJobFlowsInput",
    "DescribeJobFlowsInputDict",
    "DescribeJobFlowsOutput",
    "DescribeJobFlowsOutputDict",
    "DescribeJobRunResponse",
    "DescribeJobRunResponseDict",
    "DescribeJobTemplateResponse",
    "DescribeJobTemplateResponseDict",
    "DescribeManagedEndpointResponse",
    "DescribeManagedEndpointResponseDict",
    "DescribeNotebookExecutionInput",
    "DescribeNotebookExecutionInputDict",
    "DescribeNotebookExecutionOutput",
    "DescribeNotebookExecutionOutputDict",
    "DescribePersistentAppUiInput",
    "DescribePersistentAppUiInputDict",
    "DescribePersistentAppUiOutput",
    "DescribePersistentAppUiOutputDict",
    "DescribeReleaseLabelInput",
    "DescribeReleaseLabelInputDict",
    "DescribeReleaseLabelOutput",
    "DescribeReleaseLabelOutputDict",
    "DescribeSecurityConfigurationInput",
    "DescribeSecurityConfigurationInputDict",
    "DescribeSecurityConfigurationOutput",
    "DescribeSecurityConfigurationOutputDict",
    "DescribeSecurityConfigurationResponse",
    "DescribeSecurityConfigurationResponseDict",
    "DescribeStepInput",
    "DescribeStepInputDict",
    "DescribeStepOutput",
    "DescribeStepOutputDict",
    "DescribeStudioInput",
    "DescribeStudioInputDict",
    "DescribeStudioOutput",
    "DescribeStudioOutputDict",
    "DescribeVirtualClusterResponse",
    "DescribeVirtualClusterResponseDict",
    "DiskEncryptionConfiguration",
    "DiskEncryptionConfigurationDict",
    "EbsBlockDevice",
    "EbsBlockDeviceConfig",
    "EbsBlockDeviceConfigDict",
    "EbsBlockDeviceDict",
    "EbsConfiguration",
    "EbsConfigurationDict",
    "EbsVolume",
    "EbsVolumeDict",
    "Ec2InstanceAttributes",
    "Ec2InstanceAttributesDict",
    "EksInfo",
    "EksInfoDict",
    "EksRequestThrottledException",
    "EksRequestThrottledExceptionDict",
    "EksRequestThrottledExceptionError",
    "EksRequestThrottledExceptionErrorDict",
    "EmrContainersConfig",
    "EmrContainersConfigDict",
    "EmrContainersConfiguration",
    "EmrContainersConfigurationDict",
    "EmrContainersCredentials",
    "EmrContainersCredentialsDict",
    "EmrContainersInternalServerException",
    "EmrContainersInternalServerExceptionDict",
    "EmrContainersInternalServerExceptionError",
    "EmrContainersInternalServerExceptionErrorDict",
    "EmrContainersMonitoringConfiguration",
    "EmrContainersMonitoringConfigurationDict",
    "EmrContainersS3MonitoringConfiguration",
    "EmrContainersS3MonitoringConfigurationDict",
    "EmrServerlessApplication",
    "EmrServerlessApplicationDict",
    "EmrServerlessCancelJobRunResponse",
    "EmrServerlessCancelJobRunResponseDict",
    "EmrServerlessConfiguration",
    "EmrServerlessConfigurationDict",
    "EmrServerlessConfigurationOverrides",
    "EmrServerlessConfigurationOverridesDict",
    "EmrServerlessIdentityCenterConfiguration",
    "EmrServerlessIdentityCenterConfigurationDict",
    "EmrServerlessInternalServerException",
    "EmrServerlessInternalServerExceptionDict",
    "EmrServerlessInternalServerExceptionError",
    "EmrServerlessInternalServerExceptionErrorDict",
    "EmrServerlessJobDriver",
    "EmrServerlessJobDriverDict",
    "EmrServerlessJobRun",
    "EmrServerlessJobRunDict",
    "EmrServerlessListJobRunsResponse",
    "EmrServerlessListJobRunsResponseDict",
    "EmrServerlessMonitoringConfiguration",
    "EmrServerlessMonitoringConfigurationDict",
    "EmrServerlessResourceNotFoundException",
    "EmrServerlessResourceNotFoundExceptionDict",
    "EmrServerlessResourceNotFoundExceptionError",
    "EmrServerlessResourceNotFoundExceptionErrorDict",
    "EmrServerlessS3MonitoringConfiguration",
    "EmrServerlessS3MonitoringConfigurationDict",
    "EmrServerlessSchedulerConfiguration",
    "EmrServerlessSchedulerConfigurationDict",
    "EmrServerlessSession",
    "EmrServerlessSessionDict",
    "EmrServerlessStartJobRunResponse",
    "EmrServerlessStartJobRunResponseDict",
    "EmrServerlessValidationException",
    "EmrServerlessValidationExceptionDict",
    "EmrServerlessValidationExceptionError",
    "EmrServerlessValidationExceptionErrorDict",
    "EncryptionConfiguration",
    "EncryptionConfigurationDict",
    "Endpoint",
    "EndpointDict",
    "ErrorDetail",
    "ErrorDetailDict",
    "ExecutionEngineConfig",
    "ExecutionEngineConfigDict",
    "FailureDetails",
    "FailureDetailsDict",
    "GetApplicationResponse",
    "GetApplicationResponseDict",
    "GetAutoTerminationPolicyInput",
    "GetAutoTerminationPolicyInputDict",
    "GetAutoTerminationPolicyOutput",
    "GetAutoTerminationPolicyOutputDict",
    "GetBlockPublicAccessConfigurationOutput",
    "GetBlockPublicAccessConfigurationOutputDict",
    "GetClusterSessionCredentialsInput",
    "GetClusterSessionCredentialsInputDict",
    "GetClusterSessionCredentialsOutput",
    "GetClusterSessionCredentialsOutputDict",
    "GetDashboardForJobRunResponse",
    "GetDashboardForJobRunResponseDict",
    "GetJobRunResponse",
    "GetJobRunResponseDict",
    "GetManagedEndpointSessionCredentialsResponse",
    "GetManagedEndpointSessionCredentialsResponseDict",
    "GetManagedScalingPolicyInput",
    "GetManagedScalingPolicyInputDict",
    "GetManagedScalingPolicyOutput",
    "GetManagedScalingPolicyOutputDict",
    "GetOnClusterAppUiPresignedUrlInput",
    "GetOnClusterAppUiPresignedUrlInputDict",
    "GetOnClusterAppUiPresignedUrlOutput",
    "GetOnClusterAppUiPresignedUrlOutputDict",
    "GetPersistentAppUiPresignedUrlInput",
    "GetPersistentAppUiPresignedUrlInputDict",
    "GetPersistentAppUiPresignedUrlOutput",
    "GetPersistentAppUiPresignedUrlOutputDict",
    "GetResourceDashboardResponse",
    "GetResourceDashboardResponseDict",
    "GetSessionEndpointInput",
    "GetSessionEndpointInputDict",
    "GetSessionEndpointOutput",
    "GetSessionEndpointOutputDict",
    "GetSessionEndpointResponse",
    "GetSessionEndpointResponseDict",
    "GetSessionInput",
    "GetSessionInputDict",
    "GetSessionOutput",
    "GetSessionOutputDict",
    "GetSessionResponse",
    "GetSessionResponseDict",
    "GetStudioSessionMappingInput",
    "GetStudioSessionMappingInputDict",
    "GetStudioSessionMappingOutput",
    "GetStudioSessionMappingOutputDict",
    "HadoopJarStepConfig",
    "HadoopJarStepConfigDict",
    "HadoopStepConfig",
    "HadoopStepConfigDict",
    "Hive",
    "HiveDict",
    "IamConfiguration",
    "IamConfigurationDict",
    "IdentityCenterConfiguration",
    "IdentityCenterConfigurationDict",
    "IdentityCenterConfigurationInput",
    "IdentityCenterConfigurationInputDict",
    "ImageConfiguration",
    "ImageConfigurationDict",
    "ImageConfigurationInput",
    "ImageConfigurationInputDict",
    "InTransitEncryptionConfiguration",
    "InTransitEncryptionConfigurationDict",
    "InitialCapacityConfig",
    "InitialCapacityConfigDict",
    "Instance",
    "InstanceDict",
    "InstanceFleet",
    "InstanceFleetConfig",
    "InstanceFleetConfigDict",
    "InstanceFleetDict",
    "InstanceFleetModifyConfig",
    "InstanceFleetModifyConfigDict",
    "InstanceFleetProvisioningSpecifications",
    "InstanceFleetProvisioningSpecificationsDict",
    "InstanceFleetResizingSpecifications",
    "InstanceFleetResizingSpecificationsDict",
    "InstanceFleetStateChangeReason",
    "InstanceFleetStateChangeReasonDict",
    "InstanceFleetStatus",
    "InstanceFleetStatusDict",
    "InstanceFleetTimeline",
    "InstanceFleetTimelineDict",
    "InstanceGroup",
    "InstanceGroupConfig",
    "InstanceGroupConfigAmazonEmrOperationsApi",
    "InstanceGroupConfigAmazonEmrOperationsApiDict",
    "InstanceGroupConfigDict",
    "InstanceGroupDetail",
    "InstanceGroupDetailDict",
    "InstanceGroupDict",
    "InstanceGroupModifyConfig",
    "InstanceGroupModifyConfigDict",
    "InstanceGroupStateChangeReason",
    "InstanceGroupStateChangeReasonDict",
    "InstanceGroupStatus",
    "InstanceGroupStatusDict",
    "InstanceGroupTimeline",
    "InstanceGroupTimelineDict",
    "InstanceResizePolicy",
    "InstanceResizePolicyDict",
    "InstanceStateChangeReason",
    "InstanceStateChangeReasonDict",
    "InstanceStatus",
    "InstanceStatusDict",
    "InstanceTimeline",
    "InstanceTimelineDict",
    "InstanceTypeConfig",
    "InstanceTypeConfigDict",
    "InstanceTypeSpecification",
    "InstanceTypeSpecificationDict",
    "InteractiveConfiguration",
    "InteractiveConfigurationDict",
    "InternalServerException",
    "InternalServerExceptionDict",
    "InternalServerExceptionError",
    "InternalServerExceptionErrorDict",
    "InvalidRequestException",
    "InvalidRequestExceptionDict",
    "InvalidRequestExceptionError",
    "InvalidRequestExceptionErrorDict",
    "JobDriver",
    "JobDriverDict",
    "JobFlowDetail",
    "JobFlowDetailDict",
    "JobFlowExecutionStatusDetail",
    "JobFlowExecutionStatusDetailDict",
    "JobFlowInstancesConfig",
    "JobFlowInstancesConfigDict",
    "JobFlowInstancesDetail",
    "JobFlowInstancesDetailDict",
    "JobLevelCostAllocationConfiguration",
    "JobLevelCostAllocationConfigurationDict",
    "JobRun",
    "JobRunAttemptSummary",
    "JobRunAttemptSummaryDict",
    "JobRunDict",
    "JobRunExecutionIamPolicy",
    "JobRunExecutionIamPolicyDict",
    "JobRunSummary",
    "JobRunSummaryDict",
    "JobTemplate",
    "JobTemplateData",
    "JobTemplateDataDict",
    "JobTemplateDict",
    "JobtemplatesRequest",
    "JobtemplatesRequestDict",
    "KerberosAttributes",
    "KerberosAttributesDict",
    "KeyValue",
    "KeyValueDict",
    "LakeFormationConfiguration",
    "LakeFormationConfigurationDict",
    "ListApplicationsResponse",
    "ListApplicationsResponseDict",
    "ListBootstrapActionsInput",
    "ListBootstrapActionsInputDict",
    "ListBootstrapActionsOutput",
    "ListBootstrapActionsOutputDict",
    "ListClustersInput",
    "ListClustersInputDict",
    "ListClustersOutput",
    "ListClustersOutputDict",
    "ListInstanceFleetsInput",
    "ListInstanceFleetsInputDict",
    "ListInstanceFleetsOutput",
    "ListInstanceFleetsOutputDict",
    "ListInstanceGroupsInput",
    "ListInstanceGroupsInputDict",
    "ListInstanceGroupsOutput",
    "ListInstanceGroupsOutputDict",
    "ListInstancesInput",
    "ListInstancesInputDict",
    "ListInstancesOutput",
    "ListInstancesOutputDict",
    "ListJobRunAttemptsResponse",
    "ListJobRunAttemptsResponseDict",
    "ListJobRunsResponse",
    "ListJobRunsResponseDict",
    "ListJobTemplatesResponse",
    "ListJobTemplatesResponseDict",
    "ListManagedEndpointsResponse",
    "ListManagedEndpointsResponseDict",
    "ListNotebookExecutionsInput",
    "ListNotebookExecutionsInputDict",
    "ListNotebookExecutionsOutput",
    "ListNotebookExecutionsOutputDict",
    "ListReleaseLabelsInput",
    "ListReleaseLabelsInputDict",
    "ListReleaseLabelsOutput",
    "ListReleaseLabelsOutputDict",
    "ListSecurityConfigurationsInput",
    "ListSecurityConfigurationsInputDict",
    "ListSecurityConfigurationsOutput",
    "ListSecurityConfigurationsOutputDict",
    "ListSecurityConfigurationsResponse",
    "ListSecurityConfigurationsResponseDict",
    "ListSessionsInput",
    "ListSessionsInputDict",
    "ListSessionsOutput",
    "ListSessionsOutputDict",
    "ListSessionsResponse",
    "ListSessionsResponseDict",
    "ListStepsInput",
    "ListStepsInputDict",
    "ListStepsOutput",
    "ListStepsOutputDict",
    "ListStudioSessionMappingsInput",
    "ListStudioSessionMappingsInputDict",
    "ListStudioSessionMappingsOutput",
    "ListStudioSessionMappingsOutputDict",
    "ListStudiosInput",
    "ListStudiosInputDict",
    "ListStudiosOutput",
    "ListStudiosOutputDict",
    "ListSupportedInstanceTypesInput",
    "ListSupportedInstanceTypesInputDict",
    "ListSupportedInstanceTypesOutput",
    "ListSupportedInstanceTypesOutputDict",
    "ListTagsForResourceResponse",
    "ListTagsForResourceResponseDict",
    "ListVirtualClustersResponse",
    "ListVirtualClustersResponseDict",
    "ManagedLogs",
    "ManagedLogsDict",
    "ManagedPersistenceMonitoringConfiguration",
    "ManagedPersistenceMonitoringConfigurationDict",
    "ManagedScalingPolicy",
    "ManagedScalingPolicyDict",
    "MaximumAllowedResources",
    "MaximumAllowedResourcesDict",
    "MetricDimension",
    "MetricDimensionDict",
    "ModifyClusterInput",
    "ModifyClusterInputDict",
    "ModifyClusterOutput",
    "ModifyClusterOutputDict",
    "ModifyInstanceFleetInput",
    "ModifyInstanceFleetInputDict",
    "ModifyInstanceGroupsInput",
    "ModifyInstanceGroupsInputDict",
    "MonitoringConfiguration",
    "MonitoringConfigurationDict",
    "NetworkConfiguration",
    "NetworkConfigurationDict",
    "NotebookExecution",
    "NotebookExecutionDict",
    "NotebookExecutionSummary",
    "NotebookExecutionSummaryDict",
    "NotebookS3LocationForOutput",
    "NotebookS3LocationForOutputDict",
    "NotebookS3LocationFromInput",
    "NotebookS3LocationFromInputDict",
    "OnDemandCapacityReservationOptions",
    "OnDemandCapacityReservationOptionsDict",
    "OnDemandProvisioningSpecification",
    "OnDemandProvisioningSpecificationDict",
    "OnDemandResizingSpecification",
    "OnDemandResizingSpecificationDict",
    "OsRelease",
    "OsReleaseDict",
    "OutputNotebookS3LocationForOutput",
    "OutputNotebookS3LocationForOutputDict",
    "OutputNotebookS3LocationFromInput",
    "OutputNotebookS3LocationFromInputDict",
    "ParametricCloudWatchMonitoringConfiguration",
    "ParametricCloudWatchMonitoringConfigurationDict",
    "ParametricConfigurationOverrides",
    "ParametricConfigurationOverridesDict",
    "ParametricMonitoringConfiguration",
    "ParametricMonitoringConfigurationDict",
    "ParametricS3MonitoringConfiguration",
    "ParametricS3MonitoringConfigurationDict",
    "PersistentAppUiAmazonEmrOperationsApi",
    "PersistentAppUiAmazonEmrOperationsApiDict",
    "PlacementGroupConfig",
    "PlacementGroupConfigAmazonEmrOperationsApi",
    "PlacementGroupConfigAmazonEmrOperationsApiDict",
    "PlacementGroupConfigDict",
    "PlacementType",
    "PlacementTypeDict",
    "PortRange",
    "PortRangeDict",
    "PrometheusMonitoringConfiguration",
    "PrometheusMonitoringConfigurationDict",
    "PutAutoScalingPolicyInput",
    "PutAutoScalingPolicyInputDict",
    "PutAutoScalingPolicyOutput",
    "PutAutoScalingPolicyOutputDict",
    "PutAutoTerminationPolicyInput",
    "PutAutoTerminationPolicyInputDict",
    "PutBlockPublicAccessConfigurationInput",
    "PutBlockPublicAccessConfigurationInputDict",
    "PutManagedScalingPolicyInput",
    "PutManagedScalingPolicyInputDict",
    "ReleaseLabelFilter",
    "ReleaseLabelFilterDict",
    "RemoveAutoScalingPolicyInput",
    "RemoveAutoScalingPolicyInputDict",
    "RemoveAutoTerminationPolicyInput",
    "RemoveAutoTerminationPolicyInputDict",
    "RemoveManagedScalingPolicyInput",
    "RemoveManagedScalingPolicyInputDict",
    "RemoveTagsInput",
    "RemoveTagsInputDict",
    "RequestThrottledException",
    "RequestThrottledExceptionDict",
    "RequestThrottledExceptionError",
    "RequestThrottledExceptionErrorDict",
    "ResourceNotFoundException",
    "ResourceNotFoundExceptionDict",
    "ResourceNotFoundExceptionError",
    "ResourceNotFoundExceptionErrorDict",
    "ResourceUtilization",
    "ResourceUtilizationDict",
    "RetryPolicy",
    "RetryPolicyConfiguration",
    "RetryPolicyConfigurationDict",
    "RetryPolicyDict",
    "RetryPolicyExecution",
    "RetryPolicyExecutionDict",
    "RunJobFlowInput",
    "RunJobFlowInputAmazonEmrOperationsApi",
    "RunJobFlowInputAmazonEmrOperationsApiDict",
    "RunJobFlowInputDict",
    "RunJobFlowOutput",
    "RunJobFlowOutputDict",
    "S3LoggingConfiguration",
    "S3LoggingConfigurationDict",
    "S3MonitoringConfiguration",
    "S3MonitoringConfigurationDict",
    "ScalingAction",
    "ScalingActionAmazonEmrInstanceGroupApi",
    "ScalingActionAmazonEmrInstanceGroupApiDict",
    "ScalingActionDict",
    "ScalingConstraints",
    "ScalingConstraintsDict",
    "ScalingRule",
    "ScalingRuleDict",
    "ScalingTrigger",
    "ScalingTriggerDict",
    "SchedulerConfiguration",
    "SchedulerConfigurationDict",
    "SchedulerStatus",
    "SchedulerStatusDict",
    "ScriptBootstrapActionConfig",
    "ScriptBootstrapActionConfigDict",
    "SecureNamespaceInfo",
    "SecureNamespaceInfoDict",
    "SecurityConfiguration",
    "SecurityConfigurationData",
    "SecurityConfigurationDataDict",
    "SecurityConfigurationDict",
    "SecurityConfigurationSummary",
    "SecurityConfigurationSummaryDict",
    "SecurityconfigurationsRequest",
    "SecurityconfigurationsRequestDict",
    "ServiceQuotaExceededException",
    "ServiceQuotaExceededExceptionDict",
    "ServiceQuotaExceededExceptionError",
    "ServiceQuotaExceededExceptionErrorDict",
    "Session",
    "SessionCloudWatchLoggingConfiguration",
    "SessionCloudWatchLoggingConfigurationDict",
    "SessionConfigurationOverrides",
    "SessionConfigurationOverridesDict",
    "SessionDict",
    "SessionManagedLoggingConfiguration",
    "SessionManagedLoggingConfigurationDict",
    "SessionMappingDetail",
    "SessionMappingDetailDict",
    "SessionMappingSummary",
    "SessionMappingSummaryDict",
    "SessionMonitoringConfiguration",
    "SessionMonitoringConfigurationDict",
    "SessionS3LoggingConfiguration",
    "SessionS3LoggingConfigurationDict",
    "SessionSummary",
    "SessionSummaryDict",
    "SetKeepJobFlowAliveWhenNoStepsInput",
    "SetKeepJobFlowAliveWhenNoStepsInputDict",
    "SetTerminationProtectionInput",
    "SetTerminationProtectionInputDict",
    "SetUnhealthyNodeReplacementInput",
    "SetUnhealthyNodeReplacementInputDict",
    "SetVisibleToAllUsersInput",
    "SetVisibleToAllUsersInputDict",
    "ShrinkPolicy",
    "ShrinkPolicyDict",
    "SimpleScalingPolicyConfiguration",
    "SimpleScalingPolicyConfigurationDict",
    "SimplifiedApplication",
    "SimplifiedApplicationDict",
    "SparkSqlJobDriver",
    "SparkSqlJobDriverDict",
    "SparkSubmit",
    "SparkSubmitDict",
    "SparkSubmitJobDriver",
    "SparkSubmitJobDriverDict",
    "SpotProvisioningSpecification",
    "SpotProvisioningSpecificationDict",
    "SpotResizingSpecification",
    "SpotResizingSpecificationDict",
    "StartJobRunResponse",
    "StartJobRunResponseDict",
    "StartNotebookExecutionInput",
    "StartNotebookExecutionInputDict",
    "StartNotebookExecutionOutput",
    "StartNotebookExecutionOutputDict",
    "StartSessionInput",
    "StartSessionInputDict",
    "StartSessionOutput",
    "StartSessionOutputDict",
    "StartSessionResponse",
    "StartSessionResponseDict",
    "Step",
    "StepAdditionalInfo",
    "StepAdditionalInfoDict",
    "StepConfig",
    "StepConfigDict",
    "StepDetail",
    "StepDetailDict",
    "StepDict",
    "StepExecutionStatusDetail",
    "StepExecutionStatusDetailDict",
    "StepMonitoringConfiguration",
    "StepMonitoringConfigurationDict",
    "StepStateChangeReason",
    "StepStateChangeReasonDict",
    "StepStatus",
    "StepStatusDict",
    "StepSummary",
    "StepSummaryDict",
    "StepTimeline",
    "StepTimelineDict",
    "StopNotebookExecutionInput",
    "StopNotebookExecutionInputDict",
    "Studio",
    "StudioDict",
    "StudioSummary",
    "StudioSummaryDict",
    "SupportedInstanceType",
    "SupportedInstanceTypeDict",
    "SupportedProductConfig",
    "SupportedProductConfigDict",
    "TagModel",
    "TagModelDict",
    "TagsRequest",
    "TagsRequestDict",
    "TemplateParameterConfiguration",
    "TemplateParameterConfigurationDict",
    "TerminateJobFlowsInput",
    "TerminateJobFlowsInputDict",
    "TerminateSessionInput",
    "TerminateSessionInputDict",
    "TerminateSessionOutput",
    "TerminateSessionOutputDict",
    "TerminateSessionResponse",
    "TerminateSessionResponseDict",
    "TlsCertificateConfiguration",
    "TlsCertificateConfigurationDict",
    "TotalResourceUtilization",
    "TotalResourceUtilizationDict",
    "UpdateApplicationResponse",
    "UpdateApplicationResponseDict",
    "UpdateStudioInput",
    "UpdateStudioInputDict",
    "UpdateStudioSessionMappingInput",
    "UpdateStudioSessionMappingInputDict",
    "UpdateVirtualClusterResponse",
    "UpdateVirtualClusterResponseDict",
    "UsernamePassword",
    "UsernamePasswordDict",
    "ValidationException",
    "ValidationExceptionDict",
    "ValidationExceptionError",
    "ValidationExceptionErrorDict",
    "VirtualCluster",
    "VirtualClusterDict",
    "VirtualclustersEndpointsCredentialsRequest",
    "VirtualclustersEndpointsCredentialsRequestDict",
    "VirtualclustersEndpointsRequest",
    "VirtualclustersEndpointsRequestDict",
    "VirtualclustersJobrunsRequest",
    "VirtualclustersJobrunsRequestDict",
    "VirtualclustersRequest",
    "VirtualclustersRequestDict",
    "VirtualclustersRequestUpdateVirtualCluster",
    "VirtualclustersRequestUpdateVirtualClusterDict",
    "VolumeSpecification",
    "VolumeSpecificationDict",
    "WorkerResourceConfig",
    "WorkerResourceConfigDict",
    "WorkerTypeSpecification",
    "WorkerTypeSpecificationDict",
    "WorkerTypeSpecificationInput",
    "WorkerTypeSpecificationInputDict",
]
