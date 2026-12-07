from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ebs_volume import EbsVolume, EbsVolumeDict
from .enums.market_instance import MarketInstanceOrStr
from .instance_status import InstanceStatus, InstanceStatusDict


class Instance(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier for the instance in Amazon EMR."""

    ec2_instance_id: Optional[str] = Field(default=UNSET, alias="Ec2InstanceId")
    """The unique identifier of the instance in Amazon EC2."""

    public_dns_name: Optional[str] = Field(default=UNSET, alias="PublicDnsName")
    """The public DNS name of the instance."""

    public_ip_address: Optional[str] = Field(default=UNSET, alias="PublicIpAddress")
    """The public IP address of the instance."""

    private_dns_name: Optional[str] = Field(default=UNSET, alias="PrivateDnsName")
    """The private DNS name of the instance."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The private IP address of the instance."""

    status: Optional[InstanceStatus] = Field(default=UNSET, alias="Status")
    instance_group_id: Optional[str] = Field(default=UNSET, alias="InstanceGroupId")
    """The identifier of the instance group to which this instance belongs."""

    instance_fleet_id: Optional[str] = Field(default=UNSET, alias="InstanceFleetId")
    """The unique identifier of the instance fleet to which an Amazon EC2 instance belongs."""

    market: Optional[MarketInstanceOrStr] = Field(default=UNSET, alias="Market")
    """The instance purchasing option. Valid values are ON_DEMAND or SPOT."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The Amazon EC2 instance type, for example m3.xlarge."""

    ebs_volumes: Optional[list[EbsVolume]] = Field(default=UNSET, alias="EbsVolumes")
    """The list of Amazon EBS volumes that are attached to this instance."""


class InstanceDict(TypedDict):
    id: NotRequired[str]
    ec2_instance_id: NotRequired[str]
    public_dns_name: NotRequired[str]
    public_ip_address: NotRequired[str]
    private_dns_name: NotRequired[str]
    private_ip_address: NotRequired[str]
    status: NotRequired[InstanceStatusDict]
    instance_group_id: NotRequired[str]
    instance_fleet_id: NotRequired[str]
    market: NotRequired[MarketInstanceOrStr]
    instance_type: NotRequired[str]
    ebs_volumes: NotRequired[list[EbsVolumeDict]]
