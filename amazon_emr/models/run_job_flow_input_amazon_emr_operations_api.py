from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application import Application, ApplicationDict
from .auto_termination_policy import AutoTerminationPolicy, AutoTerminationPolicyDict
from .bootstrap_action_config import BootstrapActionConfig, BootstrapActionConfigDict
from .configuration import Configuration, ConfigurationDict
from .enums.repo_upgrade_on_boot_run_job_flow_input import RepoUpgradeOnBootRunJobFlowInputOrStr
from .enums.scale_down_behavior_run_job_flow_input import ScaleDownBehaviorRunJobFlowInputOrStr
from .job_flow_instances_config import JobFlowInstancesConfig, JobFlowInstancesConfigDict
from .kerberos_attributes import KerberosAttributes, KerberosAttributesDict
from .managed_scaling_policy import ManagedScalingPolicy, ManagedScalingPolicyDict
from .monitoring_configuration import MonitoringConfiguration, MonitoringConfigurationDict
from .placement_group_config_amazon_emr_operations_api import (
    PlacementGroupConfigAmazonEmrOperationsApi,
    PlacementGroupConfigAmazonEmrOperationsApiDict,
)
from .step_config import StepConfig, StepConfigDict
from .supported_product_config import SupportedProductConfig, SupportedProductConfigDict
from .tag_model import TagModel, TagModelDict


class RunJobFlowInputAmazonEmrOperationsApi(SdkBaseModel):
    name: str = Field(alias="Name")
    """The name of the job flow."""

    log_uri: Optional[str] = Field(default=UNSET, alias="LogUri")
    """The location in Amazon S3 to write the log files of the job flow. If a value is not provided, logs are not
    created."""

    log_encryption_kms_key_id: Optional[str] = Field(default=UNSET, alias="LogEncryptionKmsKeyId")
    """The KMS key used for encrypting log files. If a value is not provided, the logs remain encrypted by AES-256. This
    attribute is only available with Amazon EMR releases 5.30.0 and later, excluding Amazon EMR 6.0.0."""

    additional_info: Optional[str] = Field(default=UNSET, alias="AdditionalInfo")
    """A JSON string for selecting additional features."""

    ami_version: Optional[str] = Field(default=UNSET, alias="AmiVersion")
    """Applies only to Amazon EMR AMI versions 3.x and 2.x. For Amazon EMR releases 4.0 and later, ReleaseLabel is used.
    To specify a custom AMI, use CustomAmiID."""

    release_label: Optional[str] = Field(default=UNSET, alias="ReleaseLabel")
    """The Amazon EMR release label, which determines the version of open-source application packages installed on the
    cluster. Release labels are in the form emr-x.x.x, where x.x.x is an Amazon EMR release version such as emr-5.14.0.
    For more information about Amazon EMR release versions and included application versions and features, see
    https://docs.aws.amazon.com/emr/latest/ReleaseGuide/. The release label applies only to Amazon EMR releases version
    4.0 and later. Earlier versions use AmiVersion."""

    instances: JobFlowInstancesConfig = Field(alias="Instances")
    steps: Optional[list[StepConfig]] = Field(default=UNSET, alias="Steps")
    """A list of steps to run."""

    step_execution_role_arn: Optional[str] = Field(default=UNSET, alias="StepExecutionRoleArn")
    """The Amazon Resource Name (ARN) of the runtime role for steps specified in the RunJobFlow request. The runtime
    role can be a cross-account IAM role. The runtime role ARN is a combination of account ID, role name, and role type
    using the following format: arn:partition:iam::account-id:role/role-name. For example,
    arn:aws:iam::1234567890:role/ReadOnly is a correctly formatted runtime role ARN. This parameter applies only to
    steps included in the Steps parameter of this RunJobFlow request. It does not apply to steps added later to the
    cluster."""

    bootstrap_actions: Optional[list[BootstrapActionConfig]] = Field(default=UNSET, alias="BootstrapActions")
    """A list of bootstrap actions to run before Hadoop starts on the cluster nodes."""

    supported_products: Optional[list[str]] = Field(default=UNSET, alias="SupportedProducts")
    """For Amazon EMR releases 3.x and 2.x. For Amazon EMR releases 4.x and later, use Applications. A list of strings
    that indicates third-party software to use. For more information, see the Amazon EMR Developer Guide. Currently
    supported values are: "mapr-m3" - launch the job flow using MapR M3 Edition. "mapr-m5" - launch the job flow using
    MapR M5 Edition."""

    new_supported_products: Optional[list[SupportedProductConfig]] = Field(default=UNSET, alias="NewSupportedProducts")
    """For Amazon EMR releases 3.x and 2.x. For Amazon EMR releases 4.x and later, use Applications. A list of strings
    that indicates third-party software to use with the job flow that accepts a user argument list. Amazon EMR accepts
    and forwards the argument list to the corresponding installation script as bootstrap action arguments. For more
    information, see "Launch a Job Flow on the MapR Distribution for Hadoop" in the Amazon EMR Developer Guide.
    Supported values are: "mapr-m3" - launch the cluster using MapR M3 Edition. "mapr-m5" - launch the cluster using
    MapR M5 Edition. "mapr" with the user ar"""

    applications: Optional[list[Application]] = Field(default=UNSET, alias="Applications")
    """Applies to Amazon EMR releases 4.0 and later. A case-insensitive list of applications for Amazon EMR to install
    and configure when launching the cluster. For a list of applications available for each Amazon EMR release version,
    see the Amazon EMRRelease Guide."""

    configurations: Optional[list[Configuration]] = Field(default=UNSET, alias="Configurations")
    """For Amazon EMR releases 4.0 and later. The list of configurations supplied for the Amazon EMR cluster that you
    are creating."""

    visible_to_all_users: Optional[bool] = Field(default=UNSET, alias="VisibleToAllUsers")
    """The VisibleToAllUsers parameter is no longer supported. By default, the value is set to true. Setting it to false
    now has no effect. Set this value to true so that IAM principals in the Amazon Web Services account associated with
    the cluster can perform Amazon EMR actions on the cluster that their IAM policies allow. This value defaults to true
    for clusters created using the Amazon EMR API or the CLI create-cluster command. When set to false, only the IAM
    principal that created the cluster and the Amazon Web Services account root user can perform Amazon EMR actions for
    the cluster, regardless"""

    job_flow_role: Optional[str] = Field(default=UNSET, alias="JobFlowRole")
    """Also called instance profile and Amazon EC2 role. An IAM role for an Amazon EMR cluster. The Amazon EC2 instances
    of the cluster assume this role. The default role is EMR_EC2_DefaultRole. In order to use the default role, you must
    have already created it using the CLI or console."""

    service_role: Optional[str] = Field(default=UNSET, alias="ServiceRole")
    """The IAM role that Amazon EMR assumes in order to access Amazon Web Services resources on your behalf. If you've
    created a custom service role path, you must specify it for the service role when you launch your cluster."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags to associate with a cluster and propagate to Amazon EC2 instances."""

    security_configuration: Optional[str] = Field(default=UNSET, alias="SecurityConfiguration")
    """The name of a security configuration to apply to the cluster."""

    auto_scaling_role: Optional[str] = Field(default=UNSET, alias="AutoScalingRole")
    """An IAM role for automatic scaling policies. The default role is EMR_AutoScaling_DefaultRole. The IAM role
    provides permissions that the automatic scaling feature requires to launch and terminate Amazon EC2 instances in an
    instance group."""

    scale_down_behavior: Optional[ScaleDownBehaviorRunJobFlowInputOrStr] = Field(
        default=UNSET, alias="ScaleDownBehavior"
    )
    """Specifies the way that individual Amazon EC2 instances terminate when an automatic scale-in activity occurs or an
    instance group is resized. TERMINATE_AT_INSTANCE_HOUR indicates that Amazon EMR terminates nodes at the
    instance-hour boundary, regardless of when the request to terminate the instance was submitted. This option is only
    available with Amazon EMR 5.1.0 and later and is the default for clusters created using that version.
    TERMINATE_AT_TASK_COMPLETION indicates that Amazon EMR adds nodes to a deny list and drains tasks from nodes before
    terminating the Amazon EC2 instances, regardless"""

    custom_ami_id: Optional[str] = Field(default=UNSET, alias="CustomAmiId")
    """Available only in Amazon EMR releases 5.7.0 and later. The ID of a custom Amazon EBS-backed Linux AMI. If
    specified, Amazon EMR uses this AMI when it launches cluster Amazon EC2 instances. For more information about custom
    AMIs in Amazon EMR, see Using a Custom AMI in the Amazon EMR Management Guide. If omitted, the cluster uses the base
    Linux AMI for the ReleaseLabel specified. For Amazon EMR releases 2.x and 3.x, use AmiVersion instead. For
    information about creating a custom AMI, see Creating an Amazon EBS-Backed Linux AMI in the Amazon Elastic Compute
    Cloud User Guide for Linux Instances."""

    ebs_root_volume_size: Optional[int] = Field(default=UNSET, alias="EbsRootVolumeSize")
    """The size, in GiB, of the Amazon EBS root device volume of the Linux AMI that is used for each Amazon EC2
    instance. Available in Amazon EMR releases 4.x and later."""

    repo_upgrade_on_boot: Optional[RepoUpgradeOnBootRunJobFlowInputOrStr] = Field(
        default=UNSET, alias="RepoUpgradeOnBoot"
    )
    """Applies only when CustomAmiID is used. Specifies which updates from the Amazon Linux AMI package repositories to
    apply automatically when the instance boots using the AMI. If omitted, the default is SECURITY, which indicates that
    only security updates are applied. If NONE is specified, no updates are applied, and all updates must be applied
    manually."""

    kerberos_attributes: Optional[KerberosAttributes] = Field(default=UNSET, alias="KerberosAttributes")
    step_concurrency_level: Optional[int] = Field(default=UNSET, alias="StepConcurrencyLevel")
    """Specifies the number of steps that can be executed concurrently. The default value is 1. The maximum value is
    256."""

    managed_scaling_policy: Optional[ManagedScalingPolicy] = Field(default=UNSET, alias="ManagedScalingPolicy")
    placement_group_configs: Optional[list[PlacementGroupConfigAmazonEmrOperationsApi]] = Field(
        default=UNSET, alias="PlacementGroupConfigs"
    )
    """The specified placement group configuration for an Amazon EMR cluster."""

    auto_termination_policy: Optional[AutoTerminationPolicy] = Field(default=UNSET, alias="AutoTerminationPolicy")
    os_release_label: Optional[str] = Field(default=UNSET, alias="OSReleaseLabel")
    """Specifies a particular Amazon Linux release for all nodes in a cluster launch RunJobFlow request. If a release is
    not specified, Amazon EMR uses the latest validated Amazon Linux release for cluster launch."""

    ebs_root_volume_iops: Optional[int] = Field(default=UNSET, alias="EbsRootVolumeIops")
    """The IOPS, of the Amazon EBS root device volume of the Linux AMI that is used for each Amazon EC2 instance.
    Available in Amazon EMR releases 6.15.0 and later."""

    ebs_root_volume_throughput: Optional[int] = Field(default=UNSET, alias="EbsRootVolumeThroughput")
    """The throughput, in MiB/s, of the Amazon EBS root device volume of the Linux AMI that is used for each Amazon EC2
    instance. Available in Amazon EMR releases 6.15.0 and later."""

    extended_support: Optional[bool] = Field(default=UNSET, alias="ExtendedSupport")
    """Reserved."""

    monitoring_configuration: Optional[MonitoringConfiguration] = Field(default=UNSET, alias="MonitoringConfiguration")
    session_enabled: Optional[bool] = Field(default=UNSET, alias="SessionEnabled")
    """Indicates whether Spark Connect sessions are enabled on the cluster. When set to true, you can start Spark
    Connect sessions using the StartSession operation."""


class RunJobFlowInputAmazonEmrOperationsApiDict(TypedDict):
    name: str
    log_uri: NotRequired[str]
    log_encryption_kms_key_id: NotRequired[str]
    additional_info: NotRequired[str]
    ami_version: NotRequired[str]
    release_label: NotRequired[str]
    instances: JobFlowInstancesConfigDict
    steps: NotRequired[list[StepConfigDict]]
    step_execution_role_arn: NotRequired[str]
    bootstrap_actions: NotRequired[list[BootstrapActionConfigDict]]
    supported_products: NotRequired[list[str]]
    new_supported_products: NotRequired[list[SupportedProductConfigDict]]
    applications: NotRequired[list[ApplicationDict]]
    configurations: NotRequired[list[ConfigurationDict]]
    visible_to_all_users: NotRequired[bool]
    job_flow_role: NotRequired[str]
    service_role: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    security_configuration: NotRequired[str]
    auto_scaling_role: NotRequired[str]
    scale_down_behavior: NotRequired[ScaleDownBehaviorRunJobFlowInputOrStr]
    custom_ami_id: NotRequired[str]
    ebs_root_volume_size: NotRequired[int]
    repo_upgrade_on_boot: NotRequired[RepoUpgradeOnBootRunJobFlowInputOrStr]
    kerberos_attributes: NotRequired[KerberosAttributesDict]
    step_concurrency_level: NotRequired[int]
    managed_scaling_policy: NotRequired[ManagedScalingPolicyDict]
    placement_group_configs: NotRequired[list[PlacementGroupConfigAmazonEmrOperationsApiDict]]
    auto_termination_policy: NotRequired[AutoTerminationPolicyDict]
    os_release_label: NotRequired[str]
    ebs_root_volume_iops: NotRequired[int]
    ebs_root_volume_throughput: NotRequired[int]
    extended_support: NotRequired[bool]
    monitoring_configuration: NotRequired[MonitoringConfigurationDict]
    session_enabled: NotRequired[bool]
