from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_fleet_config import InstanceFleetConfig, InstanceFleetConfigDict
from .instance_group_config import InstanceGroupConfig, InstanceGroupConfigDict
from .placement_type import PlacementType, PlacementTypeDict


class JobFlowInstancesConfig(SdkBaseModel):
    master_instance_type: Optional[str] = Field(default=UNSET, alias="MasterInstanceType")
    """The Amazon EC2 instance type of the master node."""

    slave_instance_type: Optional[str] = Field(default=UNSET, alias="SlaveInstanceType")
    """The Amazon EC2 instance type of the core and task nodes."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The number of Amazon EC2 instances in the cluster."""

    instance_groups: Optional[list[InstanceGroupConfig]] = Field(default=UNSET, alias="InstanceGroups")
    """Configuration for the instance groups in a cluster."""

    instance_fleets: Optional[list[InstanceFleetConfig]] = Field(default=UNSET, alias="InstanceFleets")
    """The instance fleet configuration is available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x
    versions. Describes the Amazon EC2 instances and instance configurations for clusters that use the instance fleet
    configuration."""

    ec2_key_name: Optional[str] = Field(default=UNSET, alias="Ec2KeyName")
    """The name of the Amazon EC2 key pair that can be used to connect to the master node using SSH as the user called
    "hadoop."
    """

    placement: Optional[PlacementType] = Field(default=UNSET, alias="Placement")
    keep_job_flow_alive_when_no_steps: Optional[bool] = Field(default=UNSET, alias="KeepJobFlowAliveWhenNoSteps")
    """Specifies whether the cluster should remain available after completing all steps. Defaults to false. For more
    information about configuring cluster termination, see Control Cluster Termination in the EMR Management Guide."""

    termination_protected: Optional[bool] = Field(default=UNSET, alias="TerminationProtected")
    """Specifies whether to lock the cluster to prevent the Amazon EC2 instances from being terminated by API call, user
    intervention, or in the event of a job-flow error."""

    unhealthy_node_replacement: Optional[bool] = Field(default=UNSET, alias="UnhealthyNodeReplacement")
    """Indicates whether Amazon EMR should gracefully replace core nodes that have degraded within the cluster."""

    hadoop_version: Optional[str] = Field(default=UNSET, alias="HadoopVersion")
    """Applies only to Amazon EMR release versions earlier than 4.0. The Hadoop version for the cluster. Valid inputs
    are "0.18" (no longer maintained), "0.20" (no longer maintained), "0.20.205" (no longer maintained), "1.0.3",
    "2.2.0", or "2.4.0". If you do not set this value, the default of 0.18 is used, unless the AmiVersion parameter is
    set in the RunJobFlow call, in which case the default version of Hadoop for that AMI version is used."""

    ec2_subnet_id: Optional[str] = Field(default=UNSET, alias="Ec2SubnetId")
    """Applies to clusters that use the uniform instance group configuration. To launch the cluster in Amazon Virtual
    Private Cloud (Amazon VPC), set this parameter to the identifier of the Amazon VPC subnet where you want the cluster
    to launch. If you do not specify this value and your account supports EC2-Classic, the cluster launches in
    EC2-Classic."""

    ec2_subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="Ec2SubnetIds")
    """Applies to clusters that use the instance fleet configuration. When multiple Amazon EC2 subnet IDs are specified,
    Amazon EMR evaluates them and launches instances in the optimal subnet. The instance fleet configuration is
    available only in Amazon EMR releases 4.8.0 and later, excluding 5.0.x versions."""

    emr_managed_master_security_group: Optional[str] = Field(default=UNSET, alias="EmrManagedMasterSecurityGroup")
    """The identifier of the Amazon EC2 security group for the master node. If you specify
    EmrManagedMasterSecurityGroup, you must also specify EmrManagedSlaveSecurityGroup."""

    emr_managed_slave_security_group: Optional[str] = Field(default=UNSET, alias="EmrManagedSlaveSecurityGroup")
    """The identifier of the Amazon EC2 security group for the core and task nodes. If you specify
    EmrManagedSlaveSecurityGroup, you must also specify EmrManagedMasterSecurityGroup."""

    service_access_security_group: Optional[str] = Field(default=UNSET, alias="ServiceAccessSecurityGroup")
    """The identifier of the Amazon EC2 security group for the Amazon EMR service to access clusters in VPC private
    subnets."""

    additional_master_security_groups: Optional[list[str]] = Field(
        default=UNSET, alias="AdditionalMasterSecurityGroups"
    )
    """A list of additional Amazon EC2 security group IDs for the master node."""

    additional_slave_security_groups: Optional[list[str]] = Field(default=UNSET, alias="AdditionalSlaveSecurityGroups")
    """A list of additional Amazon EC2 security group IDs for the core and task nodes."""


class JobFlowInstancesConfigDict(TypedDict):
    master_instance_type: NotRequired[str]
    slave_instance_type: NotRequired[str]
    instance_count: NotRequired[int]
    instance_groups: NotRequired[list[InstanceGroupConfigDict]]
    instance_fleets: NotRequired[list[InstanceFleetConfigDict]]
    ec2_key_name: NotRequired[str]
    placement: NotRequired[PlacementTypeDict]
    keep_job_flow_alive_when_no_steps: NotRequired[bool]
    termination_protected: NotRequired[bool]
    unhealthy_node_replacement: NotRequired[bool]
    hadoop_version: NotRequired[str]
    ec2_subnet_id: NotRequired[str]
    ec2_subnet_ids: NotRequired[list[str]]
    emr_managed_master_security_group: NotRequired[str]
    emr_managed_slave_security_group: NotRequired[str]
    service_access_security_group: NotRequired[str]
    additional_master_security_groups: NotRequired[list[str]]
    additional_slave_security_groups: NotRequired[list[str]]
