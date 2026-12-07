from .action_on_failure import ActionOnFailure, ActionOnFailureOrStr
from .action_on_failure_amazon_emr_step_api import ActionOnFailureAmazonEmrStepApi, ActionOnFailureAmazonEmrStepApiOrStr
from .action_on_failure_step_summary import ActionOnFailureStepSummary, ActionOnFailureStepSummaryOrStr
from .adjustment_type import AdjustmentType, AdjustmentTypeOrStr
from .allocation_strategy import AllocationStrategy, AllocationStrategyOrStr
from .allocation_strategy_on_demand_provisioning_specification import (
    AllocationStrategyOnDemandProvisioningSpecification,
    AllocationStrategyOnDemandProvisioningSpecificationOrStr,
)
from .allocation_strategy_on_demand_resizing_specification import (
    AllocationStrategyOnDemandResizingSpecification,
    AllocationStrategyOnDemandResizingSpecificationOrStr,
)
from .allocation_strategy_spot_resizing_specification import (
    AllocationStrategySpotResizingSpecification,
    AllocationStrategySpotResizingSpecificationOrStr,
)
from .allow_aws_to_retain_logs import AllowAwsToRetainLogs, AllowAwsToRetainLogsOrStr
from .auth_mode import AuthMode, AuthModeOrStr
from .auth_mode_studio import AuthModeStudio, AuthModeStudioOrStr
from .capacity_reservation_preference import CapacityReservationPreference, CapacityReservationPreferenceOrStr
from .certificate_provider_type import CertificateProviderType, CertificateProviderTypeOrStr
from .cluster_state import ClusterState, ClusterStateOrStr
from .code import Code, CodeOrStr
from .code_amazon_emr_instance_fleet_api import CodeAmazonEmrInstanceFleetApi, CodeAmazonEmrInstanceFleetApiOrStr
from .code_amazon_emr_instance_group_api import CodeAmazonEmrInstanceGroupApi, CodeAmazonEmrInstanceGroupApiOrStr
from .code_amazon_emr_step_api import CodeAmazonEmrStepApi, CodeAmazonEmrStepApiOrStr
from .code_instance_group_state_change_reason import (
    CodeInstanceGroupStateChangeReason,
    CodeInstanceGroupStateChangeReasonOrStr,
)
from .code_instance_state_change_reason import CodeInstanceStateChangeReason, CodeInstanceStateChangeReasonOrStr
from .comparison_operator import ComparisonOperator, ComparisonOperatorOrStr
from .container_provider_type import ContainerProviderType, ContainerProviderTypeOrStr
from .failure_reason import FailureReason, FailureReasonOrStr
from .failure_reason_amazon_emr_jobruns_api import (
    FailureReasonAmazonEmrJobrunsApi,
    FailureReasonAmazonEmrJobrunsApiOrStr,
)
from .idc_user_assignment import IdcUserAssignment, IdcUserAssignmentOrStr
from .idc_user_assignment_studio import IdcUserAssignmentStudio, IdcUserAssignmentStudioOrStr
from .identity_type import IdentityType, IdentityTypeOrStr
from .identity_type_delete_studio_session_mapping_input import (
    IdentityTypeDeleteStudioSessionMappingInput,
    IdentityTypeDeleteStudioSessionMappingInputOrStr,
)
from .identity_type_get_studio_session_mapping_input import (
    IdentityTypeGetStudioSessionMappingInput,
    IdentityTypeGetStudioSessionMappingInputOrStr,
)
from .identity_type_list_studio_session_mappings_input import (
    IdentityTypeListStudioSessionMappingsInput,
    IdentityTypeListStudioSessionMappingsInputOrStr,
)
from .identity_type_update_studio_session_mapping_input import (
    IdentityTypeUpdateStudioSessionMappingInput,
    IdentityTypeUpdateStudioSessionMappingInputOrStr,
)
from .identity_type_variant_wafdqc import IdentityTypeVariantWafdqc, IdentityTypeVariantWafdqcOrStr
from .instance_collection_type import InstanceCollectionType, InstanceCollectionTypeOrStr
from .instance_fleet_type import InstanceFleetType, InstanceFleetTypeOrStr
from .instance_fleet_type_instance_fleet import InstanceFleetTypeInstanceFleet, InstanceFleetTypeInstanceFleetOrStr
from .instance_fleet_type_list_instances_input import (
    InstanceFleetTypeListInstancesInput,
    InstanceFleetTypeListInstancesInputOrStr,
)
from .instance_group_type import InstanceGroupType, InstanceGroupTypeOrStr
from .instance_group_type_amazon_emr_operations_api import (
    InstanceGroupTypeAmazonEmrOperationsApi,
    InstanceGroupTypeAmazonEmrOperationsApiOrStr,
)
from .instance_role import InstanceRole, InstanceRoleOrStr
from .instance_role_amazon_emr_operations_api import (
    InstanceRoleAmazonEmrOperationsApi,
    InstanceRoleAmazonEmrOperationsApiOrStr,
)
from .instance_role_instance_group_config import InstanceRoleInstanceGroupConfig, InstanceRoleInstanceGroupConfigOrStr
from .instance_role_placement_group_config import (
    InstanceRolePlacementGroupConfig,
    InstanceRolePlacementGroupConfigOrStr,
)
from .instance_state import InstanceState, InstanceStateOrStr
from .job_flow_state import JobFlowState, JobFlowStateOrStr
from .log_type_upload_policy import LogTypeUploadPolicy, LogTypeUploadPolicyOrStr
from .market import Market, MarketOrStr
from .market_instance import MarketInstance, MarketInstanceOrStr
from .market_instance_group import MarketInstanceGroup, MarketInstanceGroupOrStr
from .market_instance_group_config import MarketInstanceGroupConfig, MarketInstanceGroupConfigOrStr
from .market_scaling_action import MarketScalingAction, MarketScalingActionOrStr
from .market_variant_olrmza import MarketVariantOlrmza, MarketVariantOlrmzaOrStr
from .on_cluster_app_ui_type import OnClusterAppUiType, OnClusterAppUiTypeOrStr
from .output_notebook_format import OutputNotebookFormat, OutputNotebookFormatOrStr
from .persistent_app_ui import PersistentAppUi, PersistentAppUiOrStr
from .persistent_app_ui_type import PersistentAppUiType, PersistentAppUiTypeOrStr
from .persistent_app_ui_type_list import PersistentAppUiTypeList, PersistentAppUiTypeListOrStr
from .placement_strategy import PlacementStrategy, PlacementStrategyOrStr
from .profiler_type import ProfilerType, ProfilerTypeOrStr
from .reconfiguration_type import ReconfigurationType, ReconfigurationTypeOrStr
from .repo_upgrade_on_boot import RepoUpgradeOnBoot, RepoUpgradeOnBootOrStr
from .repo_upgrade_on_boot_run_job_flow_input import (
    RepoUpgradeOnBootRunJobFlowInput,
    RepoUpgradeOnBootRunJobFlowInputOrStr,
)
from .scale_down_behavior import ScaleDownBehavior, ScaleDownBehaviorOrStr
from .scale_down_behavior_run_job_flow_input import (
    ScaleDownBehaviorRunJobFlowInput,
    ScaleDownBehaviorRunJobFlowInputOrStr,
)
from .scaling_strategy import ScalingStrategy, ScalingStrategyOrStr
from .session_state import SessionState, SessionStateOrStr
from .state import State, StateOrStr
from .state_amazon_emr_endpoints_api import StateAmazonEmrEndpointsApi, StateAmazonEmrEndpointsApiOrStr
from .state_amazon_emr_instance_fleet_api import StateAmazonEmrInstanceFleetApi, StateAmazonEmrInstanceFleetApiOrStr
from .state_amazon_emr_instance_group_api import StateAmazonEmrInstanceGroupApi, StateAmazonEmrInstanceGroupApiOrStr
from .state_amazon_emr_jobruns_api import StateAmazonEmrJobrunsApi, StateAmazonEmrJobrunsApiOrStr
from .state_amazon_emr_session_api import StateAmazonEmrSessionApi, StateAmazonEmrSessionApiOrStr
from .state_amazon_emr_step_api import StateAmazonEmrStepApi, StateAmazonEmrStepApiOrStr
from .state_amazon_emr_virtual_clusters_api import (
    StateAmazonEmrVirtualClustersApi,
    StateAmazonEmrVirtualClustersApiOrStr,
)
from .state_instance_group_detail import StateInstanceGroupDetail, StateInstanceGroupDetailOrStr
from .state_instance_group_status import StateInstanceGroupStatus, StateInstanceGroupStatusOrStr
from .state_instance_status import StateInstanceStatus, StateInstanceStatusOrStr
from .state_job_flow_execution_status_detail import (
    StateJobFlowExecutionStatusDetail,
    StateJobFlowExecutionStatusDetailOrStr,
)
from .state_list_job_runs import StateListJobRuns, StateListJobRunsOrStr
from .state_list_managed_endpoints import StateListManagedEndpoints, StateListManagedEndpointsOrStr
from .state_list_virtual_clusters import StateListVirtualClusters, StateListVirtualClustersOrStr
from .state_start_session_output import StateStartSessionOutput, StateStartSessionOutputOrStr
from .state_step_execution_status_detail import StateStepExecutionStatusDetail, StateStepExecutionStatusDetailOrStr
from .state_terminate_session_output import StateTerminateSessionOutput, StateTerminateSessionOutputOrStr
from .statistic import Statistic, StatisticOrStr
from .status import Status, StatusOrStr
from .status_amazon_emr_step_api import StatusAmazonEmrStepApi, StatusAmazonEmrStepApiOrStr
from .status_list_notebook_executions_input import (
    StatusListNotebookExecutionsInput,
    StatusListNotebookExecutionsInputOrStr,
)
from .step_cancellation_option import StepCancellationOption, StepCancellationOptionOrStr
from .step_state import StepState, StepStateOrStr
from .timeout_action import TimeoutAction, TimeoutActionOrStr
from .type import Type, TypeOrStr
from .type_amazon_emr_notebook_execution_api import (
    TypeAmazonEmrNotebookExecutionApi,
    TypeAmazonEmrNotebookExecutionApiOrStr,
)
from .unit import Unit, UnitOrStr
from .unit_type import UnitType, UnitTypeOrStr
from .usage_strategy import UsageStrategy, UsageStrategyOrStr
from .x_amz_target import XAmzTarget, XAmzTargetOrStr
from .x_amz_target_add_job_flow_steps import XAmzTargetAddJobFlowSteps, XAmzTargetAddJobFlowStepsOrStr
from .x_amz_target_add_tags import XAmzTargetAddTags, XAmzTargetAddTagsOrStr
from .x_amz_target_amazon_emr_clusters_api import XAmzTargetAmazonEmrClustersApi, XAmzTargetAmazonEmrClustersApiOrStr
from .x_amz_target_amazon_emr_instance_fleet_api import (
    XAmzTargetAmazonEmrInstanceFleetApi,
    XAmzTargetAmazonEmrInstanceFleetApiOrStr,
)
from .x_amz_target_amazon_emr_instance_group_api import (
    XAmzTargetAmazonEmrInstanceGroupApi,
    XAmzTargetAmazonEmrInstanceGroupApiOrStr,
)
from .x_amz_target_amazon_emr_managed_scaling_policy_api import (
    XAmzTargetAmazonEmrManagedScalingPolicyApi,
    XAmzTargetAmazonEmrManagedScalingPolicyApiOrStr,
)
from .x_amz_target_amazon_emr_notebook_execution_api import (
    XAmzTargetAmazonEmrNotebookExecutionApi,
    XAmzTargetAmazonEmrNotebookExecutionApiOrStr,
)
from .x_amz_target_amazon_emr_operations_api import (
    XAmzTargetAmazonEmrOperationsApi,
    XAmzTargetAmazonEmrOperationsApiOrStr,
)
from .x_amz_target_amazon_emr_security_configuration_api import (
    XAmzTargetAmazonEmrSecurityConfigurationApi,
    XAmzTargetAmazonEmrSecurityConfigurationApiOrStr,
)
from .x_amz_target_amazon_emr_session_api import XAmzTargetAmazonEmrSessionApi, XAmzTargetAmazonEmrSessionApiOrStr
from .x_amz_target_amazon_emr_step_api import XAmzTargetAmazonEmrStepApi, XAmzTargetAmazonEmrStepApiOrStr
from .x_amz_target_amazon_emr_studio_api import XAmzTargetAmazonEmrStudioApi, XAmzTargetAmazonEmrStudioApiOrStr
from .x_amz_target_amazon_emr_studio_session_mapping_api import (
    XAmzTargetAmazonEmrStudioSessionMappingApi,
    XAmzTargetAmazonEmrStudioSessionMappingApiOrStr,
)
from .x_amz_target_create_persistent_app_ui import XAmzTargetCreatePersistentAppUi, XAmzTargetCreatePersistentAppUiOrStr
from .x_amz_target_delete_security_configuration import (
    XAmzTargetDeleteSecurityConfiguration,
    XAmzTargetDeleteSecurityConfigurationOrStr,
)
from .x_amz_target_delete_studio import XAmzTargetDeleteStudio, XAmzTargetDeleteStudioOrStr
from .x_amz_target_delete_studio_session_mapping import (
    XAmzTargetDeleteStudioSessionMapping,
    XAmzTargetDeleteStudioSessionMappingOrStr,
)
from .x_amz_target_describe_job_flows import XAmzTargetDescribeJobFlows, XAmzTargetDescribeJobFlowsOrStr
from .x_amz_target_describe_persistent_app_ui import (
    XAmzTargetDescribePersistentAppUi,
    XAmzTargetDescribePersistentAppUiOrStr,
)
from .x_amz_target_describe_release_label import XAmzTargetDescribeReleaseLabel, XAmzTargetDescribeReleaseLabelOrStr
from .x_amz_target_describe_security_configuration import (
    XAmzTargetDescribeSecurityConfiguration,
    XAmzTargetDescribeSecurityConfigurationOrStr,
)
from .x_amz_target_describe_step import XAmzTargetDescribeStep, XAmzTargetDescribeStepOrStr
from .x_amz_target_describe_studio import XAmzTargetDescribeStudio, XAmzTargetDescribeStudioOrStr
from .x_amz_target_get_block_public_access_configuration import (
    XAmzTargetGetBlockPublicAccessConfiguration,
    XAmzTargetGetBlockPublicAccessConfigurationOrStr,
)
from .x_amz_target_get_cluster_session_credentials import (
    XAmzTargetGetClusterSessionCredentials,
    XAmzTargetGetClusterSessionCredentialsOrStr,
)
from .x_amz_target_get_persistent_app_ui_presigned_url import (
    XAmzTargetGetPersistentAppUiPresignedUrl,
    XAmzTargetGetPersistentAppUiPresignedUrlOrStr,
)
from .x_amz_target_get_session_endpoint import XAmzTargetGetSessionEndpoint, XAmzTargetGetSessionEndpointOrStr
from .x_amz_target_get_studio_session_mapping import (
    XAmzTargetGetStudioSessionMapping,
    XAmzTargetGetStudioSessionMappingOrStr,
)
from .x_amz_target_list_bootstrap_actions import XAmzTargetListBootstrapActions, XAmzTargetListBootstrapActionsOrStr
from .x_amz_target_list_clusters import XAmzTargetListClusters, XAmzTargetListClustersOrStr
from .x_amz_target_list_instance_fleets import XAmzTargetListInstanceFleets, XAmzTargetListInstanceFleetsOrStr
from .x_amz_target_list_instance_groups import XAmzTargetListInstanceGroups, XAmzTargetListInstanceGroupsOrStr
from .x_amz_target_list_instances import XAmzTargetListInstances, XAmzTargetListInstancesOrStr
from .x_amz_target_list_notebook_executions import (
    XAmzTargetListNotebookExecutions,
    XAmzTargetListNotebookExecutionsOrStr,
)
from .x_amz_target_list_release_labels import XAmzTargetListReleaseLabels, XAmzTargetListReleaseLabelsOrStr
from .x_amz_target_list_security_configurations import (
    XAmzTargetListSecurityConfigurations,
    XAmzTargetListSecurityConfigurationsOrStr,
)
from .x_amz_target_list_sessions import XAmzTargetListSessions, XAmzTargetListSessionsOrStr
from .x_amz_target_list_steps import XAmzTargetListSteps, XAmzTargetListStepsOrStr
from .x_amz_target_list_studio_session_mappings import (
    XAmzTargetListStudioSessionMappings,
    XAmzTargetListStudioSessionMappingsOrStr,
)
from .x_amz_target_list_studios import XAmzTargetListStudios, XAmzTargetListStudiosOrStr
from .x_amz_target_list_supported_instance_types import (
    XAmzTargetListSupportedInstanceTypes,
    XAmzTargetListSupportedInstanceTypesOrStr,
)
from .x_amz_target_modify_cluster import XAmzTargetModifyCluster, XAmzTargetModifyClusterOrStr
from .x_amz_target_modify_instance_fleet import XAmzTargetModifyInstanceFleet, XAmzTargetModifyInstanceFleetOrStr
from .x_amz_target_modify_instance_groups import XAmzTargetModifyInstanceGroups, XAmzTargetModifyInstanceGroupsOrStr
from .x_amz_target_put_auto_scaling_policy import XAmzTargetPutAutoScalingPolicy, XAmzTargetPutAutoScalingPolicyOrStr
from .x_amz_target_put_auto_termination_policy import (
    XAmzTargetPutAutoTerminationPolicy,
    XAmzTargetPutAutoTerminationPolicyOrStr,
)
from .x_amz_target_put_block_public_access_configuration import (
    XAmzTargetPutBlockPublicAccessConfiguration,
    XAmzTargetPutBlockPublicAccessConfigurationOrStr,
)
from .x_amz_target_put_managed_scaling_policy import (
    XAmzTargetPutManagedScalingPolicy,
    XAmzTargetPutManagedScalingPolicyOrStr,
)
from .x_amz_target_remove_auto_scaling_policy import (
    XAmzTargetRemoveAutoScalingPolicy,
    XAmzTargetRemoveAutoScalingPolicyOrStr,
)
from .x_amz_target_remove_auto_termination_policy import (
    XAmzTargetRemoveAutoTerminationPolicy,
    XAmzTargetRemoveAutoTerminationPolicyOrStr,
)
from .x_amz_target_remove_managed_scaling_policy import (
    XAmzTargetRemoveManagedScalingPolicy,
    XAmzTargetRemoveManagedScalingPolicyOrStr,
)
from .x_amz_target_remove_tags import XAmzTargetRemoveTags, XAmzTargetRemoveTagsOrStr
from .x_amz_target_run_job_flow import XAmzTargetRunJobFlow, XAmzTargetRunJobFlowOrStr
from .x_amz_target_set_keep_job_flow_alive_when_no_steps import (
    XAmzTargetSetKeepJobFlowAliveWhenNoSteps,
    XAmzTargetSetKeepJobFlowAliveWhenNoStepsOrStr,
)
from .x_amz_target_set_termination_protection import (
    XAmzTargetSetTerminationProtection,
    XAmzTargetSetTerminationProtectionOrStr,
)
from .x_amz_target_set_unhealthy_node_replacement import (
    XAmzTargetSetUnhealthyNodeReplacement,
    XAmzTargetSetUnhealthyNodeReplacementOrStr,
)
from .x_amz_target_set_visible_to_all_users import XAmzTargetSetVisibleToAllUsers, XAmzTargetSetVisibleToAllUsersOrStr
from .x_amz_target_start_notebook_execution import (
    XAmzTargetStartNotebookExecution,
    XAmzTargetStartNotebookExecutionOrStr,
)
from .x_amz_target_start_session import XAmzTargetStartSession, XAmzTargetStartSessionOrStr
from .x_amz_target_stop_notebook_execution import XAmzTargetStopNotebookExecution, XAmzTargetStopNotebookExecutionOrStr
from .x_amz_target_terminate_job_flows import XAmzTargetTerminateJobFlows, XAmzTargetTerminateJobFlowsOrStr
from .x_amz_target_terminate_session import XAmzTargetTerminateSession, XAmzTargetTerminateSessionOrStr
from .x_amz_target_update_studio import XAmzTargetUpdateStudio, XAmzTargetUpdateStudioOrStr
from .x_amz_target_update_studio_session_mapping import (
    XAmzTargetUpdateStudioSessionMapping,
    XAmzTargetUpdateStudioSessionMappingOrStr,
)

__all__ = [
    "ActionOnFailure",
    "ActionOnFailureAmazonEmrStepApi",
    "ActionOnFailureAmazonEmrStepApiOrStr",
    "ActionOnFailureOrStr",
    "ActionOnFailureStepSummary",
    "ActionOnFailureStepSummaryOrStr",
    "AdjustmentType",
    "AdjustmentTypeOrStr",
    "AllocationStrategy",
    "AllocationStrategyOnDemandProvisioningSpecification",
    "AllocationStrategyOnDemandProvisioningSpecificationOrStr",
    "AllocationStrategyOnDemandResizingSpecification",
    "AllocationStrategyOnDemandResizingSpecificationOrStr",
    "AllocationStrategyOrStr",
    "AllocationStrategySpotResizingSpecification",
    "AllocationStrategySpotResizingSpecificationOrStr",
    "AllowAwsToRetainLogs",
    "AllowAwsToRetainLogsOrStr",
    "AuthMode",
    "AuthModeOrStr",
    "AuthModeStudio",
    "AuthModeStudioOrStr",
    "CapacityReservationPreference",
    "CapacityReservationPreferenceOrStr",
    "CertificateProviderType",
    "CertificateProviderTypeOrStr",
    "ClusterState",
    "ClusterStateOrStr",
    "Code",
    "CodeAmazonEmrInstanceFleetApi",
    "CodeAmazonEmrInstanceFleetApiOrStr",
    "CodeAmazonEmrInstanceGroupApi",
    "CodeAmazonEmrInstanceGroupApiOrStr",
    "CodeAmazonEmrStepApi",
    "CodeAmazonEmrStepApiOrStr",
    "CodeInstanceGroupStateChangeReason",
    "CodeInstanceGroupStateChangeReasonOrStr",
    "CodeInstanceStateChangeReason",
    "CodeInstanceStateChangeReasonOrStr",
    "CodeOrStr",
    "ComparisonOperator",
    "ComparisonOperatorOrStr",
    "ContainerProviderType",
    "ContainerProviderTypeOrStr",
    "FailureReason",
    "FailureReasonAmazonEmrJobrunsApi",
    "FailureReasonAmazonEmrJobrunsApiOrStr",
    "FailureReasonOrStr",
    "IdcUserAssignment",
    "IdcUserAssignmentOrStr",
    "IdcUserAssignmentStudio",
    "IdcUserAssignmentStudioOrStr",
    "IdentityType",
    "IdentityTypeDeleteStudioSessionMappingInput",
    "IdentityTypeDeleteStudioSessionMappingInputOrStr",
    "IdentityTypeGetStudioSessionMappingInput",
    "IdentityTypeGetStudioSessionMappingInputOrStr",
    "IdentityTypeListStudioSessionMappingsInput",
    "IdentityTypeListStudioSessionMappingsInputOrStr",
    "IdentityTypeOrStr",
    "IdentityTypeUpdateStudioSessionMappingInput",
    "IdentityTypeUpdateStudioSessionMappingInputOrStr",
    "IdentityTypeVariantWafdqc",
    "IdentityTypeVariantWafdqcOrStr",
    "InstanceCollectionType",
    "InstanceCollectionTypeOrStr",
    "InstanceFleetType",
    "InstanceFleetTypeInstanceFleet",
    "InstanceFleetTypeInstanceFleetOrStr",
    "InstanceFleetTypeListInstancesInput",
    "InstanceFleetTypeListInstancesInputOrStr",
    "InstanceFleetTypeOrStr",
    "InstanceGroupType",
    "InstanceGroupTypeAmazonEmrOperationsApi",
    "InstanceGroupTypeAmazonEmrOperationsApiOrStr",
    "InstanceGroupTypeOrStr",
    "InstanceRole",
    "InstanceRoleAmazonEmrOperationsApi",
    "InstanceRoleAmazonEmrOperationsApiOrStr",
    "InstanceRoleInstanceGroupConfig",
    "InstanceRoleInstanceGroupConfigOrStr",
    "InstanceRoleOrStr",
    "InstanceRolePlacementGroupConfig",
    "InstanceRolePlacementGroupConfigOrStr",
    "InstanceState",
    "InstanceStateOrStr",
    "JobFlowState",
    "JobFlowStateOrStr",
    "LogTypeUploadPolicy",
    "LogTypeUploadPolicyOrStr",
    "Market",
    "MarketInstance",
    "MarketInstanceGroup",
    "MarketInstanceGroupConfig",
    "MarketInstanceGroupConfigOrStr",
    "MarketInstanceGroupOrStr",
    "MarketInstanceOrStr",
    "MarketOrStr",
    "MarketScalingAction",
    "MarketScalingActionOrStr",
    "MarketVariantOlrmza",
    "MarketVariantOlrmzaOrStr",
    "OnClusterAppUiType",
    "OnClusterAppUiTypeOrStr",
    "OutputNotebookFormat",
    "OutputNotebookFormatOrStr",
    "PersistentAppUi",
    "PersistentAppUiOrStr",
    "PersistentAppUiType",
    "PersistentAppUiTypeList",
    "PersistentAppUiTypeListOrStr",
    "PersistentAppUiTypeOrStr",
    "PlacementStrategy",
    "PlacementStrategyOrStr",
    "ProfilerType",
    "ProfilerTypeOrStr",
    "ReconfigurationType",
    "ReconfigurationTypeOrStr",
    "RepoUpgradeOnBoot",
    "RepoUpgradeOnBootOrStr",
    "RepoUpgradeOnBootRunJobFlowInput",
    "RepoUpgradeOnBootRunJobFlowInputOrStr",
    "ScaleDownBehavior",
    "ScaleDownBehaviorOrStr",
    "ScaleDownBehaviorRunJobFlowInput",
    "ScaleDownBehaviorRunJobFlowInputOrStr",
    "ScalingStrategy",
    "ScalingStrategyOrStr",
    "SessionState",
    "SessionStateOrStr",
    "State",
    "StateAmazonEmrEndpointsApi",
    "StateAmazonEmrEndpointsApiOrStr",
    "StateAmazonEmrInstanceFleetApi",
    "StateAmazonEmrInstanceFleetApiOrStr",
    "StateAmazonEmrInstanceGroupApi",
    "StateAmazonEmrInstanceGroupApiOrStr",
    "StateAmazonEmrJobrunsApi",
    "StateAmazonEmrJobrunsApiOrStr",
    "StateAmazonEmrSessionApi",
    "StateAmazonEmrSessionApiOrStr",
    "StateAmazonEmrStepApi",
    "StateAmazonEmrStepApiOrStr",
    "StateAmazonEmrVirtualClustersApi",
    "StateAmazonEmrVirtualClustersApiOrStr",
    "StateInstanceGroupDetail",
    "StateInstanceGroupDetailOrStr",
    "StateInstanceGroupStatus",
    "StateInstanceGroupStatusOrStr",
    "StateInstanceStatus",
    "StateInstanceStatusOrStr",
    "StateJobFlowExecutionStatusDetail",
    "StateJobFlowExecutionStatusDetailOrStr",
    "StateListJobRuns",
    "StateListJobRunsOrStr",
    "StateListManagedEndpoints",
    "StateListManagedEndpointsOrStr",
    "StateListVirtualClusters",
    "StateListVirtualClustersOrStr",
    "StateOrStr",
    "StateStartSessionOutput",
    "StateStartSessionOutputOrStr",
    "StateStepExecutionStatusDetail",
    "StateStepExecutionStatusDetailOrStr",
    "StateTerminateSessionOutput",
    "StateTerminateSessionOutputOrStr",
    "Statistic",
    "StatisticOrStr",
    "Status",
    "StatusAmazonEmrStepApi",
    "StatusAmazonEmrStepApiOrStr",
    "StatusListNotebookExecutionsInput",
    "StatusListNotebookExecutionsInputOrStr",
    "StatusOrStr",
    "StepCancellationOption",
    "StepCancellationOptionOrStr",
    "StepState",
    "StepStateOrStr",
    "TimeoutAction",
    "TimeoutActionOrStr",
    "Type",
    "TypeAmazonEmrNotebookExecutionApi",
    "TypeAmazonEmrNotebookExecutionApiOrStr",
    "TypeOrStr",
    "Unit",
    "UnitOrStr",
    "UnitType",
    "UnitTypeOrStr",
    "UsageStrategy",
    "UsageStrategyOrStr",
    "XAmzTarget",
    "XAmzTargetAddJobFlowSteps",
    "XAmzTargetAddJobFlowStepsOrStr",
    "XAmzTargetAddTags",
    "XAmzTargetAddTagsOrStr",
    "XAmzTargetAmazonEmrClustersApi",
    "XAmzTargetAmazonEmrClustersApiOrStr",
    "XAmzTargetAmazonEmrInstanceFleetApi",
    "XAmzTargetAmazonEmrInstanceFleetApiOrStr",
    "XAmzTargetAmazonEmrInstanceGroupApi",
    "XAmzTargetAmazonEmrInstanceGroupApiOrStr",
    "XAmzTargetAmazonEmrManagedScalingPolicyApi",
    "XAmzTargetAmazonEmrManagedScalingPolicyApiOrStr",
    "XAmzTargetAmazonEmrNotebookExecutionApi",
    "XAmzTargetAmazonEmrNotebookExecutionApiOrStr",
    "XAmzTargetAmazonEmrOperationsApi",
    "XAmzTargetAmazonEmrOperationsApiOrStr",
    "XAmzTargetAmazonEmrSecurityConfigurationApi",
    "XAmzTargetAmazonEmrSecurityConfigurationApiOrStr",
    "XAmzTargetAmazonEmrSessionApi",
    "XAmzTargetAmazonEmrSessionApiOrStr",
    "XAmzTargetAmazonEmrStepApi",
    "XAmzTargetAmazonEmrStepApiOrStr",
    "XAmzTargetAmazonEmrStudioApi",
    "XAmzTargetAmazonEmrStudioApiOrStr",
    "XAmzTargetAmazonEmrStudioSessionMappingApi",
    "XAmzTargetAmazonEmrStudioSessionMappingApiOrStr",
    "XAmzTargetCreatePersistentAppUi",
    "XAmzTargetCreatePersistentAppUiOrStr",
    "XAmzTargetDeleteSecurityConfiguration",
    "XAmzTargetDeleteSecurityConfigurationOrStr",
    "XAmzTargetDeleteStudio",
    "XAmzTargetDeleteStudioOrStr",
    "XAmzTargetDeleteStudioSessionMapping",
    "XAmzTargetDeleteStudioSessionMappingOrStr",
    "XAmzTargetDescribeJobFlows",
    "XAmzTargetDescribeJobFlowsOrStr",
    "XAmzTargetDescribePersistentAppUi",
    "XAmzTargetDescribePersistentAppUiOrStr",
    "XAmzTargetDescribeReleaseLabel",
    "XAmzTargetDescribeReleaseLabelOrStr",
    "XAmzTargetDescribeSecurityConfiguration",
    "XAmzTargetDescribeSecurityConfigurationOrStr",
    "XAmzTargetDescribeStep",
    "XAmzTargetDescribeStepOrStr",
    "XAmzTargetDescribeStudio",
    "XAmzTargetDescribeStudioOrStr",
    "XAmzTargetGetBlockPublicAccessConfiguration",
    "XAmzTargetGetBlockPublicAccessConfigurationOrStr",
    "XAmzTargetGetClusterSessionCredentials",
    "XAmzTargetGetClusterSessionCredentialsOrStr",
    "XAmzTargetGetPersistentAppUiPresignedUrl",
    "XAmzTargetGetPersistentAppUiPresignedUrlOrStr",
    "XAmzTargetGetSessionEndpoint",
    "XAmzTargetGetSessionEndpointOrStr",
    "XAmzTargetGetStudioSessionMapping",
    "XAmzTargetGetStudioSessionMappingOrStr",
    "XAmzTargetListBootstrapActions",
    "XAmzTargetListBootstrapActionsOrStr",
    "XAmzTargetListClusters",
    "XAmzTargetListClustersOrStr",
    "XAmzTargetListInstanceFleets",
    "XAmzTargetListInstanceFleetsOrStr",
    "XAmzTargetListInstanceGroups",
    "XAmzTargetListInstanceGroupsOrStr",
    "XAmzTargetListInstances",
    "XAmzTargetListInstancesOrStr",
    "XAmzTargetListNotebookExecutions",
    "XAmzTargetListNotebookExecutionsOrStr",
    "XAmzTargetListReleaseLabels",
    "XAmzTargetListReleaseLabelsOrStr",
    "XAmzTargetListSecurityConfigurations",
    "XAmzTargetListSecurityConfigurationsOrStr",
    "XAmzTargetListSessions",
    "XAmzTargetListSessionsOrStr",
    "XAmzTargetListSteps",
    "XAmzTargetListStepsOrStr",
    "XAmzTargetListStudioSessionMappings",
    "XAmzTargetListStudioSessionMappingsOrStr",
    "XAmzTargetListStudios",
    "XAmzTargetListStudiosOrStr",
    "XAmzTargetListSupportedInstanceTypes",
    "XAmzTargetListSupportedInstanceTypesOrStr",
    "XAmzTargetModifyCluster",
    "XAmzTargetModifyClusterOrStr",
    "XAmzTargetModifyInstanceFleet",
    "XAmzTargetModifyInstanceFleetOrStr",
    "XAmzTargetModifyInstanceGroups",
    "XAmzTargetModifyInstanceGroupsOrStr",
    "XAmzTargetOrStr",
    "XAmzTargetPutAutoScalingPolicy",
    "XAmzTargetPutAutoScalingPolicyOrStr",
    "XAmzTargetPutAutoTerminationPolicy",
    "XAmzTargetPutAutoTerminationPolicyOrStr",
    "XAmzTargetPutBlockPublicAccessConfiguration",
    "XAmzTargetPutBlockPublicAccessConfigurationOrStr",
    "XAmzTargetPutManagedScalingPolicy",
    "XAmzTargetPutManagedScalingPolicyOrStr",
    "XAmzTargetRemoveAutoScalingPolicy",
    "XAmzTargetRemoveAutoScalingPolicyOrStr",
    "XAmzTargetRemoveAutoTerminationPolicy",
    "XAmzTargetRemoveAutoTerminationPolicyOrStr",
    "XAmzTargetRemoveManagedScalingPolicy",
    "XAmzTargetRemoveManagedScalingPolicyOrStr",
    "XAmzTargetRemoveTags",
    "XAmzTargetRemoveTagsOrStr",
    "XAmzTargetRunJobFlow",
    "XAmzTargetRunJobFlowOrStr",
    "XAmzTargetSetKeepJobFlowAliveWhenNoSteps",
    "XAmzTargetSetKeepJobFlowAliveWhenNoStepsOrStr",
    "XAmzTargetSetTerminationProtection",
    "XAmzTargetSetTerminationProtectionOrStr",
    "XAmzTargetSetUnhealthyNodeReplacement",
    "XAmzTargetSetUnhealthyNodeReplacementOrStr",
    "XAmzTargetSetVisibleToAllUsers",
    "XAmzTargetSetVisibleToAllUsersOrStr",
    "XAmzTargetStartNotebookExecution",
    "XAmzTargetStartNotebookExecutionOrStr",
    "XAmzTargetStartSession",
    "XAmzTargetStartSessionOrStr",
    "XAmzTargetStopNotebookExecution",
    "XAmzTargetStopNotebookExecutionOrStr",
    "XAmzTargetTerminateJobFlows",
    "XAmzTargetTerminateJobFlowsOrStr",
    "XAmzTargetTerminateSession",
    "XAmzTargetTerminateSessionOrStr",
    "XAmzTargetUpdateStudio",
    "XAmzTargetUpdateStudioOrStr",
    "XAmzTargetUpdateStudioSessionMapping",
    "XAmzTargetUpdateStudioSessionMappingOrStr",
]
