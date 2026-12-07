from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ec2InstanceAttributes(SdkBaseModel):
    ec2_key_name: Optional[str] = Field(default=UNSET, alias="Ec2KeyName")
    """The name of the Amazon EC2 key pair to use when connecting with SSH into the master node as a user named
    "hadoop"."""

    ec2_subnet_id: Optional[str] = Field(default=UNSET, alias="Ec2SubnetId")
    """Set this parameter to the identifier of the Amazon VPC subnet where you want the cluster to launch. If you do not
    specify this value, and your account supports EC2-Classic, the cluster launches in EC2-Classic."""

    requested_ec2_subnet_ids: Optional[list[str]] = Field(default=UNSET, alias="RequestedEc2SubnetIds")
    """Applies to clusters configured with the instance fleets option. Specifies the unique identifier of one or more
    Amazon EC2 subnets in which to launch Amazon EC2 cluster instances. Subnets must exist within the same VPC. Amazon
    EMR chooses the Amazon EC2 subnet with the best fit from among the list of RequestedEc2SubnetIds, and then launches
    all cluster instances within that Subnet. If this value is not specified, and the account and Region support
    EC2-Classic networks, the cluster launches instances in the EC2-Classic network and uses
    RequestedEc2AvailabilityZones instead of this setting. If EC"""

    ec2_availability_zone: Optional[str] = Field(default=UNSET, alias="Ec2AvailabilityZone")
    """The Availability Zone in which the cluster will run."""

    requested_ec2_availability_zones: Optional[list[str]] = Field(default=UNSET, alias="RequestedEc2AvailabilityZones")
    """Applies to clusters configured with the instance fleets option. Specifies one or more Availability Zones in which
    to launch Amazon EC2 cluster instances when the EC2-Classic network configuration is supported. Amazon EMR chooses
    the Availability Zone with the best fit from among the list of RequestedEc2AvailabilityZones, and then launches all
    cluster instances within that Availability Zone. If you do not specify this value, Amazon EMR chooses the
    Availability Zone for you. RequestedEc2SubnetIDs and RequestedEc2AvailabilityZones cannot be specified together."""

    iam_instance_profile: Optional[str] = Field(default=UNSET, alias="IamInstanceProfile")
    """The IAM role that was specified when the cluster was launched. The Amazon EC2 instances of the cluster assume
    this role."""

    emr_managed_master_security_group: Optional[str] = Field(default=UNSET, alias="EmrManagedMasterSecurityGroup")
    """The identifier of the Amazon EC2 security group for the master node."""

    emr_managed_slave_security_group: Optional[str] = Field(default=UNSET, alias="EmrManagedSlaveSecurityGroup")
    """The identifier of the Amazon EC2 security group for the core and task nodes."""

    service_access_security_group: Optional[str] = Field(default=UNSET, alias="ServiceAccessSecurityGroup")
    """The identifier of the Amazon EC2 security group for the Amazon EMR service to access clusters in VPC private
    subnets."""

    additional_master_security_groups: Optional[list[str]] = Field(
        default=UNSET, alias="AdditionalMasterSecurityGroups"
    )
    """A list of additional Amazon EC2 security group IDs for the master node."""

    additional_slave_security_groups: Optional[list[str]] = Field(default=UNSET, alias="AdditionalSlaveSecurityGroups")
    """A list of additional Amazon EC2 security group IDs for the core and task nodes."""


class Ec2InstanceAttributesDict(TypedDict):
    ec2_key_name: NotRequired[str]
    ec2_subnet_id: NotRequired[str]
    requested_ec2_subnet_ids: NotRequired[list[str]]
    ec2_availability_zone: NotRequired[str]
    requested_ec2_availability_zones: NotRequired[list[str]]
    iam_instance_profile: NotRequired[str]
    emr_managed_master_security_group: NotRequired[str]
    emr_managed_slave_security_group: NotRequired[str]
    service_access_security_group: NotRequired[str]
    additional_master_security_groups: NotRequired[list[str]]
    additional_slave_security_groups: NotRequired[list[str]]
