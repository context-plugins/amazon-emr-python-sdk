from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_group_detail import InstanceGroupDetail, InstanceGroupDetailDict
from .placement_type import PlacementType, PlacementTypeDict


class JobFlowInstancesDetail(SdkBaseModel):
    master_instance_type: str = Field(alias="MasterInstanceType")
    """The Amazon EC2 master node instance type."""

    master_public_dns_name: Optional[str] = Field(default=UNSET, alias="MasterPublicDnsName")
    """The DNS name of the master node. If the cluster is on a private subnet, this is the private DNS name. On a public
    subnet, this is the public DNS name."""

    master_instance_id: Optional[str] = Field(default=UNSET, alias="MasterInstanceId")
    """The Amazon EC2 instance identifier of the master node."""

    slave_instance_type: str = Field(alias="SlaveInstanceType")
    """The Amazon EC2 core and task node instance type."""

    instance_count: int = Field(alias="InstanceCount")
    """The number of Amazon EC2 instances in the cluster. If the value is 1, the same instance serves as both the master
    and core and task node. If the value is greater than 1, one instance is the master node and all others are core and
    task nodes."""

    instance_groups: Optional[list[InstanceGroupDetail]] = Field(default=UNSET, alias="InstanceGroups")
    """Details about the instance groups in a cluster."""

    normalized_instance_hours: Optional[int] = Field(default=UNSET, alias="NormalizedInstanceHours")
    """An approximation of the cost of the cluster, represented in m1.small/hours. This value is increased one time for
    every hour that an m1.small instance runs. Larger instances are weighted more heavily, so an Amazon EC2 instance
    that is roughly four times more expensive would result in the normalized instance hours being increased
    incrementally four times. This result is only an approximation and does not reflect the actual billing rate."""

    ec2_key_name: Optional[str] = Field(default=UNSET, alias="Ec2KeyName")
    """The name of an Amazon EC2 key pair that can be used to connect to the master node using SSH."""

    ec2_subnet_id: Optional[str] = Field(default=UNSET, alias="Ec2SubnetId")
    """For clusters launched within Amazon Virtual Private Cloud, this is the identifier of the subnet where the cluster
    was launched."""

    placement: Optional[PlacementType] = Field(default=UNSET, alias="Placement")
    keep_job_flow_alive_when_no_steps: Optional[bool] = Field(default=UNSET, alias="KeepJobFlowAliveWhenNoSteps")
    """Specifies whether the cluster should remain available after completing all steps."""

    termination_protected: Optional[bool] = Field(default=UNSET, alias="TerminationProtected")
    """Specifies whether the Amazon EC2 instances in the cluster are protected from termination by API calls, user
    intervention, or in the event of a job-flow error."""

    unhealthy_node_replacement: Optional[bool] = Field(default=UNSET, alias="UnhealthyNodeReplacement")
    """Indicates whether Amazon EMR should gracefully replace core nodes that have degraded within the cluster."""

    hadoop_version: Optional[str] = Field(default=UNSET, alias="HadoopVersion")
    """The Hadoop version for the cluster."""


class JobFlowInstancesDetailDict(TypedDict):
    master_instance_type: str
    master_public_dns_name: NotRequired[str]
    master_instance_id: NotRequired[str]
    slave_instance_type: str
    instance_count: int
    instance_groups: NotRequired[list[InstanceGroupDetailDict]]
    normalized_instance_hours: NotRequired[int]
    ec2_key_name: NotRequired[str]
    ec2_subnet_id: NotRequired[str]
    placement: NotRequired[PlacementTypeDict]
    keep_job_flow_alive_when_no_steps: NotRequired[bool]
    termination_protected: NotRequired[bool]
    unhealthy_node_replacement: NotRequired[bool]
    hadoop_version: NotRequired[str]
