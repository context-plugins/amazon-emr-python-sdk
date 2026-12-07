from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_policy import AutoScalingPolicy, AutoScalingPolicyDict
from .configuration import Configuration, ConfigurationDict
from .ebs_configuration import EbsConfiguration, EbsConfigurationDict
from .enums.instance_role_instance_group_config import InstanceRoleInstanceGroupConfigOrStr
from .enums.market_variant_olrmza import MarketVariantOlrmzaOrStr


class InstanceGroupConfigAmazonEmrOperationsApi(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """Friendly name given to the instance group."""

    market: Optional[MarketVariantOlrmzaOrStr] = Field(default=UNSET, alias="Market")
    """Market type of the Amazon EC2 instances used to create a cluster node."""

    instance_role: InstanceRoleInstanceGroupConfigOrStr = Field(alias="InstanceRole")
    """The role of the instance group in the cluster."""

    bid_price: Optional[str] = Field(default=UNSET, alias="BidPrice")
    """The bid price for each Amazon EC2 Spot Instance type as defined by InstanceType. Expressed in USD. If neither
    BidPrice nor BidPriceAsPercentageOfOnDemandPrice is provided, BidPriceAsPercentageOfOnDemandPrice defaults to
    100%."""

    instance_type: str = Field(alias="InstanceType")
    """The Amazon EC2 instance type for all instances in the instance group."""

    instance_count: int = Field(alias="InstanceCount")
    """Target number of instances for the instance group."""

    configurations: Optional[list[Configuration]] = Field(default=UNSET, alias="Configurations")
    """Amazon EMR releases 4.x or later. The list of configurations supplied for an Amazon EMR cluster instance group.
    You can specify a separate configuration for each instance group (master, core, and task)."""

    ebs_configuration: Optional[EbsConfiguration] = Field(default=UNSET, alias="EbsConfiguration")
    auto_scaling_policy: Optional[AutoScalingPolicy] = Field(default=UNSET, alias="AutoScalingPolicy")
    custom_ami_id: Optional[str] = Field(default=UNSET, alias="CustomAmiId")
    """The custom AMI ID to use for the provisioned instance group."""


class InstanceGroupConfigAmazonEmrOperationsApiDict(TypedDict):
    name: NotRequired[str]
    market: NotRequired[MarketVariantOlrmzaOrStr]
    instance_role: InstanceRoleInstanceGroupConfigOrStr
    bid_price: NotRequired[str]
    instance_type: str
    instance_count: int
    configurations: NotRequired[list[ConfigurationDict]]
    ebs_configuration: NotRequired[EbsConfigurationDict]
    auto_scaling_policy: NotRequired[AutoScalingPolicyDict]
    custom_ami_id: NotRequired[str]
