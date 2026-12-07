from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .configuration import Configuration, ConfigurationDict
from .ebs_configuration import EbsConfiguration, EbsConfigurationDict


class InstanceTypeConfig(SdkBaseModel):
    instance_type: str = Field(alias="InstanceType")
    """An Amazon EC2 instance type, such as m3.xlarge."""

    weighted_capacity: Optional[int] = Field(default=UNSET, alias="WeightedCapacity")
    """The number of units that a provisioned instance of this type provides toward fulfilling the target capacities
    defined in InstanceFleetConfig. This value is 1 for a master instance fleet, and must be 1 or greater for core and
    task instance fleets. Defaults to 1 if not specified."""

    bid_price: Optional[str] = Field(default=UNSET, alias="BidPrice")
    """The bid price for each Amazon EC2 Spot Instance type as defined by InstanceType. Expressed in USD. If neither
    BidPrice nor BidPriceAsPercentageOfOnDemandPrice is provided, BidPriceAsPercentageOfOnDemandPrice defaults to
    100%."""

    bid_price_as_percentage_of_on_demand_price: Optional[float] = Field(
        default=UNSET, alias="BidPriceAsPercentageOfOnDemandPrice"
    )
    """The bid price, as a percentage of On-Demand price, for each Amazon EC2 Spot Instance as defined by InstanceType.
    Expressed as a number (for example, 20 specifies 20%). If neither BidPrice nor BidPriceAsPercentageOfOnDemandPrice
    is provided, BidPriceAsPercentageOfOnDemandPrice defaults to 100%."""

    ebs_configuration: Optional[EbsConfiguration] = Field(default=UNSET, alias="EbsConfiguration")
    configurations: Optional[list[Configuration]] = Field(default=UNSET, alias="Configurations")
    """A configuration classification that applies when provisioning cluster instances, which can include configurations
    for applications and software that run on the cluster."""

    custom_ami_id: Optional[str] = Field(default=UNSET, alias="CustomAmiId")
    """The custom AMI ID to use for the instance type."""

    priority: Optional[float] = Field(default=UNSET, alias="Priority")
    """The priority at which Amazon EMR launches the Amazon EC2 instances with this instance type. Priority starts at 0,
    which is the highest priority. Amazon EMR considers the highest priority first."""


class InstanceTypeConfigDict(TypedDict):
    instance_type: str
    weighted_capacity: NotRequired[int]
    bid_price: NotRequired[str]
    bid_price_as_percentage_of_on_demand_price: NotRequired[float]
    ebs_configuration: NotRequired[EbsConfigurationDict]
    configurations: NotRequired[list[ConfigurationDict]]
    custom_ami_id: NotRequired[str]
    priority: NotRequired[float]
