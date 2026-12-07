from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_policy_description import AutoScalingPolicyDescription, AutoScalingPolicyDescriptionDict
from .configuration import Configuration, ConfigurationDict
from .ebs_block_device import EbsBlockDevice, EbsBlockDeviceDict
from .enums.instance_group_type import InstanceGroupTypeOrStr
from .enums.market_instance_group import MarketInstanceGroupOrStr
from .instance_group_status import InstanceGroupStatus, InstanceGroupStatusDict
from .shrink_policy import ShrinkPolicy, ShrinkPolicyDict


class InstanceGroup(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The identifier of the instance group."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the instance group."""

    market: Optional[MarketInstanceGroupOrStr] = Field(default=UNSET, alias="Market")
    """The marketplace to provision instances for this group. Valid values are ON_DEMAND or SPOT."""

    instance_group_type: Optional[InstanceGroupTypeOrStr] = Field(default=UNSET, alias="InstanceGroupType")
    """The type of the instance group. Valid values are MASTER, CORE or TASK."""

    bid_price: Optional[str] = Field(default=UNSET, alias="BidPrice")
    """The bid price for each Amazon EC2 Spot Instance type as defined by InstanceType. Expressed in USD. If neither
    BidPrice nor BidPriceAsPercentageOfOnDemandPrice is provided, BidPriceAsPercentageOfOnDemandPrice defaults to
    100%."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The Amazon EC2 instance type for all instances in the instance group."""

    requested_instance_count: Optional[int] = Field(default=UNSET, alias="RequestedInstanceCount")
    """The target number of instances for the instance group."""

    running_instance_count: Optional[int] = Field(default=UNSET, alias="RunningInstanceCount")
    """The number of instances currently running in this instance group."""

    status: Optional[InstanceGroupStatus] = Field(default=UNSET, alias="Status")
    configurations: Optional[list[Configuration]] = Field(default=UNSET, alias="Configurations")
    """Amazon EMR releases 4.x or later. The list of configurations supplied for an Amazon EMR cluster instance group.
    You can specify a separate configuration for each instance group (master, core, and task)."""

    configurations_version: Optional[int] = Field(default=UNSET, alias="ConfigurationsVersion")
    """The version number of the requested configuration specification for this instance group."""

    last_successfully_applied_configurations: Optional[list[Configuration]] = Field(
        default=UNSET, alias="LastSuccessfullyAppliedConfigurations"
    )
    """A list of configurations that were successfully applied for an instance group last time."""

    last_successfully_applied_configurations_version: Optional[int] = Field(
        default=UNSET, alias="LastSuccessfullyAppliedConfigurationsVersion"
    )
    """The version number of a configuration specification that was successfully applied for an instance group last
    time."""

    ebs_block_devices: Optional[list[EbsBlockDevice]] = Field(default=UNSET, alias="EbsBlockDevices")
    """The EBS block devices that are mapped to this instance group."""

    ebs_optimized: Optional[bool] = Field(default=UNSET, alias="EbsOptimized")
    """If the instance group is EBS-optimized. An Amazon EBS-optimized instance uses an optimized configuration stack
    and provides additional, dedicated capacity for Amazon EBS I/O."""

    shrink_policy: Optional[ShrinkPolicy] = Field(default=UNSET, alias="ShrinkPolicy")
    auto_scaling_policy: Optional[AutoScalingPolicyDescription] = Field(default=UNSET, alias="AutoScalingPolicy")
    custom_ami_id: Optional[str] = Field(default=UNSET, alias="CustomAmiId")
    """The custom AMI ID to use for the provisioned instance group."""


class InstanceGroupDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    market: NotRequired[MarketInstanceGroupOrStr]
    instance_group_type: NotRequired[InstanceGroupTypeOrStr]
    bid_price: NotRequired[str]
    instance_type: NotRequired[str]
    requested_instance_count: NotRequired[int]
    running_instance_count: NotRequired[int]
    status: NotRequired[InstanceGroupStatusDict]
    configurations: NotRequired[list[ConfigurationDict]]
    configurations_version: NotRequired[int]
    last_successfully_applied_configurations: NotRequired[list[ConfigurationDict]]
    last_successfully_applied_configurations_version: NotRequired[int]
    ebs_block_devices: NotRequired[list[EbsBlockDeviceDict]]
    ebs_optimized: NotRequired[bool]
    shrink_policy: NotRequired[ShrinkPolicyDict]
    auto_scaling_policy: NotRequired[AutoScalingPolicyDescriptionDict]
    custom_ami_id: NotRequired[str]
