from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration import Configuration, ConfigurationDict
from .ebs_block_device import EbsBlockDevice, EbsBlockDeviceDict


class InstanceTypeSpecification(SdkBaseModel):
    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The Amazon EC2 instance type, for example m3.xlarge."""

    weighted_capacity: Optional[int] = Field(default=UNSET, alias="WeightedCapacity")
    """The number of units that a provisioned instance of this type provides toward fulfilling the target capacities
    defined in InstanceFleetConfig. Capacity values represent performance characteristics such as vCPUs, memory, or I/O.
    If not specified, the default value is 1."""

    bid_price: Optional[str] = Field(default=UNSET, alias="BidPrice")
    """The bid price for each Amazon EC2 Spot Instance type as defined by InstanceType. Expressed in USD. If neither
    BidPrice nor BidPriceAsPercentageOfOnDemandPrice is provided, BidPriceAsPercentageOfOnDemandPrice defaults to
    100%."""

    bid_price_as_percentage_of_on_demand_price: Optional[float] = Field(
        default=UNSET, alias="BidPriceAsPercentageOfOnDemandPrice"
    )
    """The bid price, as a percentage of On-Demand price, for each Amazon EC2 Spot Instance as defined by InstanceType.
    Expressed as a number (for example, 20 specifies 20%)."""

    configurations: Optional[list[Configuration]] = Field(default=UNSET, alias="Configurations")
    """A configuration classification that applies when provisioning cluster instances, which can include configurations
    for applications and software bundled with Amazon EMR."""

    ebs_block_devices: Optional[list[EbsBlockDevice]] = Field(default=UNSET, alias="EbsBlockDevices")
    """The configuration of Amazon Elastic Block Store (Amazon EBS) attached to each instance as defined by
    InstanceType."""

    ebs_optimized: Optional[bool] = Field(default=UNSET, alias="EbsOptimized")
    """Evaluates to TRUE when the specified InstanceType is EBS-optimized."""

    custom_ami_id: Optional[str] = Field(default=UNSET, alias="CustomAmiId")
    """The custom AMI ID to use for the instance type."""

    priority: Optional[float] = Field(default=UNSET, alias="Priority")
    """The priority at which Amazon EMR launches the Amazon EC2 instances with this instance type. Priority starts at 0,
    which is the highest priority. Amazon EMR considers the highest priority first."""


class InstanceTypeSpecificationDict(TypedDict):
    instance_type: NotRequired[str]
    weighted_capacity: NotRequired[int]
    bid_price: NotRequired[str]
    bid_price_as_percentage_of_on_demand_price: NotRequired[float]
    configurations: NotRequired[list[ConfigurationDict]]
    ebs_block_devices: NotRequired[list[EbsBlockDeviceDict]]
    ebs_optimized: NotRequired[bool]
    custom_ami_id: NotRequired[str]
    priority: NotRequired[float]
