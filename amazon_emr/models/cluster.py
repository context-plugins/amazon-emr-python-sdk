from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .application import Application, ApplicationDict
from .cluster_status import ClusterStatus, ClusterStatusDict
from .configuration import Configuration, ConfigurationDict
from .ec2_instance_attributes import Ec2InstanceAttributes, Ec2InstanceAttributesDict
from .enums.instance_collection_type import InstanceCollectionTypeOrStr
from .enums.repo_upgrade_on_boot import RepoUpgradeOnBootOrStr
from .enums.scale_down_behavior import ScaleDownBehaviorOrStr
from .kerberos_attributes import KerberosAttributes, KerberosAttributesDict
from .monitoring_configuration import MonitoringConfiguration, MonitoringConfigurationDict
from .placement_group_config import PlacementGroupConfig, PlacementGroupConfigDict
from .tag_model import TagModel, TagModelDict


class Cluster(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier for the cluster."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the cluster. This parameter can't contain the characters , $, |, or ` (backtick)."""

    status: Optional[ClusterStatus] = Field(default=UNSET, alias="Status")
    ec2_instance_attributes: Optional[Ec2InstanceAttributes] = Field(default=UNSET, alias="Ec2InstanceAttributes")
    instance_collection_type: Optional[InstanceCollectionTypeOrStr] = Field(
        default=UNSET, alias="InstanceCollectionType"
    )
    """The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x
    versions. The instance group configuration of the cluster. A value of INSTANCE_GROUP indicates a uniform instance
    group configuration. A value of INSTANCE_FLEET indicates an instance fleets configuration."""

    log_uri: Optional[str] = Field(default=UNSET, alias="LogUri")
    """The path to the Amazon S3 location where logs for this cluster are stored."""

    log_encryption_kms_key_id: Optional[str] = Field(default=UNSET, alias="LogEncryptionKmsKeyId")
    """The KMS key used for encrypting log files. This attribute is only available with Amazon EMR 5.30.0 and later,
    excluding Amazon EMR 6.0.0."""

    requested_ami_version: Optional[str] = Field(default=UNSET, alias="RequestedAmiVersion")
    """The AMI version requested for this cluster."""

    running_ami_version: Optional[str] = Field(default=UNSET, alias="RunningAmiVersion")
    """The AMI version running on this cluster."""

    release_label: Optional[str] = Field(default=UNSET, alias="ReleaseLabel")
    """The Amazon EMR release label, which determines the version of open-source application packages installed on the
    cluster. Release labels are in the form emr-x.x.x, where x.x.x is an Amazon EMR release version such as emr-5.14.0.
    For more information about Amazon EMR release versions and included application versions and features, see
    https://docs.aws.amazon.com/emr/latest/ReleaseGuide/. The release label applies only to Amazon EMR releases version
    4.0 and later. Earlier versions use AmiVersion."""

    auto_terminate: Optional[bool] = Field(default=UNSET, alias="AutoTerminate")
    """Specifies whether the cluster should terminate after completing all steps."""

    termination_protected: Optional[bool] = Field(default=UNSET, alias="TerminationProtected")
    """Indicates whether Amazon EMR will lock the cluster to prevent the Amazon EC2 instances from being terminated by
    an API call or user intervention, or in the event of a cluster error."""

    unhealthy_node_replacement: Optional[bool] = Field(default=UNSET, alias="UnhealthyNodeReplacement")
    """Indicates whether Amazon EMR should gracefully replace Amazon EC2 core instances that have degraded within the
    cluster."""

    visible_to_all_users: Optional[bool] = Field(default=UNSET, alias="VisibleToAllUsers")
    """Indicates whether the cluster is visible to IAM principals in the Amazon Web Services account associated with the
    cluster. When true, IAM principals in the Amazon Web Services account can perform Amazon EMR cluster actions on the
    cluster that their IAM policies allow. When false, only the IAM principal that created the cluster and the Amazon
    Web Services account root user can perform Amazon EMR actions, regardless of IAM permissions policies attached to
    other IAM principals. The default value is true if a value is not provided when creating a cluster using the Amazon
    EMR API RunJobFlow command"""

    applications: Optional[list[Application]] = Field(default=UNSET, alias="Applications")
    """The applications installed on this cluster."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags associated with a cluster."""

    service_role: Optional[str] = Field(default=UNSET, alias="ServiceRole")
    """The IAM role that Amazon EMR assumes in order to access Amazon Web Services resources on your behalf."""

    normalized_instance_hours: Optional[int] = Field(default=UNSET, alias="NormalizedInstanceHours")
    """An approximation of the cost of the cluster, represented in m1.small/hours. This value is incremented one time
    for every hour an m1.small instance runs. Larger instances are weighted more, so an Amazon EC2 instance that is
    roughly four times more expensive would result in the normalized instance hours being incremented by four. This
    result is only an approximation and does not reflect the actual billing rate."""

    master_public_dns_name: Optional[str] = Field(default=UNSET, alias="MasterPublicDnsName")
    """The DNS name of the master node. If the cluster is on a private subnet, this is the private DNS name. On a public
    subnet, this is the public DNS name."""

    configurations: Optional[list[Configuration]] = Field(default=UNSET, alias="Configurations")
    """Applies only to Amazon EMR releases 4.x and later. The list of configurations that are supplied to the Amazon EMR
    cluster."""

    security_configuration: Optional[str] = Field(default=UNSET, alias="SecurityConfiguration")
    """The name of the security configuration applied to the cluster."""

    auto_scaling_role: Optional[str] = Field(default=UNSET, alias="AutoScalingRole")
    """An IAM role for automatic scaling policies. The default role is EMR_AutoScaling_DefaultRole. The IAM role
    provides permissions that the automatic scaling feature requires to launch and terminate Amazon EC2 instances in an
    instance group."""

    scale_down_behavior: Optional[ScaleDownBehaviorOrStr] = Field(default=UNSET, alias="ScaleDownBehavior")
    """The way that individual Amazon EC2 instances terminate when an automatic scale-in activity occurs or an instance
    group is resized. TERMINATE_AT_INSTANCE_HOUR indicates that Amazon EMR terminates nodes at the instance-hour
    boundary, regardless of when the request to terminate the instance was submitted. This option is only available with
    Amazon EMR 5.1.0 and later and is the default for clusters created using that version. TERMINATE_AT_TASK_COMPLETION
    indicates that Amazon EMR adds nodes to a deny list and drains tasks from nodes before terminating the Amazon EC2
    instances, regardless of the in"""

    custom_ami_id: Optional[str] = Field(default=UNSET, alias="CustomAmiId")
    """Available only in Amazon EMR releases 5.7.0 and later. The ID of a custom Amazon EBS-backed Linux AMI if the
    cluster uses a custom AMI."""

    ebs_root_volume_size: Optional[int] = Field(default=UNSET, alias="EbsRootVolumeSize")
    """The size, in GiB, of the Amazon EBS root device volume of the Linux AMI that is used for each Amazon EC2
    instance. Available in Amazon EMR releases 4.x and later."""

    repo_upgrade_on_boot: Optional[RepoUpgradeOnBootOrStr] = Field(default=UNSET, alias="RepoUpgradeOnBoot")
    """Applies only when CustomAmiID is used. Specifies the type of updates that the Amazon Linux AMI package
    repositories apply when an instance boots using the AMI."""

    kerberos_attributes: Optional[KerberosAttributes] = Field(default=UNSET, alias="KerberosAttributes")
    cluster_arn: Optional[str] = Field(default=UNSET, alias="ClusterArn")
    """The Amazon Resource Name of the cluster."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Outpost where the cluster is launched."""

    step_concurrency_level: Optional[int] = Field(default=UNSET, alias="StepConcurrencyLevel")
    """Specifies the number of steps that can be executed concurrently."""

    placement_groups: Optional[list[PlacementGroupConfig]] = Field(default=UNSET, alias="PlacementGroups")
    """Placement group configured for an Amazon EMR cluster."""

    os_release_label: Optional[str] = Field(default=UNSET, alias="OSReleaseLabel")
    """The Amazon Linux release specified in a cluster launch RunJobFlow request. If no Amazon Linux release was
    specified, the default Amazon Linux release is shown in the response."""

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
    """Indicates whether Spark Connect sessions are enabled on the cluster."""


class ClusterDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[ClusterStatusDict]
    ec2_instance_attributes: NotRequired[Ec2InstanceAttributesDict]
    instance_collection_type: NotRequired[InstanceCollectionTypeOrStr]
    log_uri: NotRequired[str]
    log_encryption_kms_key_id: NotRequired[str]
    requested_ami_version: NotRequired[str]
    running_ami_version: NotRequired[str]
    release_label: NotRequired[str]
    auto_terminate: NotRequired[bool]
    termination_protected: NotRequired[bool]
    unhealthy_node_replacement: NotRequired[bool]
    visible_to_all_users: NotRequired[bool]
    applications: NotRequired[list[ApplicationDict]]
    tags: NotRequired[list[TagModelDict]]
    service_role: NotRequired[str]
    normalized_instance_hours: NotRequired[int]
    master_public_dns_name: NotRequired[str]
    configurations: NotRequired[list[ConfigurationDict]]
    security_configuration: NotRequired[str]
    auto_scaling_role: NotRequired[str]
    scale_down_behavior: NotRequired[ScaleDownBehaviorOrStr]
    custom_ami_id: NotRequired[str]
    ebs_root_volume_size: NotRequired[int]
    repo_upgrade_on_boot: NotRequired[RepoUpgradeOnBootOrStr]
    kerberos_attributes: NotRequired[KerberosAttributesDict]
    cluster_arn: NotRequired[str]
    outpost_arn: NotRequired[str]
    step_concurrency_level: NotRequired[int]
    placement_groups: NotRequired[list[PlacementGroupConfigDict]]
    os_release_label: NotRequired[str]
    ebs_root_volume_iops: NotRequired[int]
    ebs_root_volume_throughput: NotRequired[int]
    extended_support: NotRequired[bool]
    monitoring_configuration: NotRequired[MonitoringConfigurationDict]
    session_enabled: NotRequired[bool]
