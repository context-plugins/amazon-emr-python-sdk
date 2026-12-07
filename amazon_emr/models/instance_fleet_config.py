from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_fleet_type import InstanceFleetTypeOrStr
from .instance_fleet_provisioning_specifications import (
    InstanceFleetProvisioningSpecifications,
    InstanceFleetProvisioningSpecificationsDict,
)
from .instance_fleet_resizing_specifications import (
    InstanceFleetResizingSpecifications,
    InstanceFleetResizingSpecificationsDict,
)
from .instance_type_config import InstanceTypeConfig, InstanceTypeConfigDict


class InstanceFleetConfig(SdkBaseModel):
    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The friendly name of the instance fleet."""

    instance_fleet_type: InstanceFleetTypeOrStr = Field(alias="InstanceFleetType")
    """The node type that the instance fleet hosts. Valid values are MASTER, CORE, and TASK."""

    target_on_demand_capacity: Optional[int] = Field(default=UNSET, alias="TargetOnDemandCapacity")
    """The target capacity of On-Demand units for the instance fleet, which determines how many On-Demand Instances to
    provision. When the instance fleet launches, Amazon EMR tries to provision On-Demand Instances as specified by
    InstanceTypeConfig. Each instance configuration has a specified WeightedCapacity. When an On-Demand Instance is
    provisioned, the WeightedCapacity units count toward the target capacity. Amazon EMR provisions instances until the
    target capacity is totally fulfilled, even if this results in an overage. For example, if there are 2 units
    remaining to fulfill capacity, and Amazon"""

    target_spot_capacity: Optional[int] = Field(default=UNSET, alias="TargetSpotCapacity")
    """The target capacity of Spot units for the instance fleet, which determines how many Spot Instances to provision.
    When the instance fleet launches, Amazon EMR tries to provision Spot Instances as specified by InstanceTypeConfig.
    Each instance configuration has a specified WeightedCapacity. When a Spot Instance is provisioned, the
    WeightedCapacity units count toward the target capacity. Amazon EMR provisions instances until the target capacity
    is totally fulfilled, even if this results in an overage. For example, if there are 2 units remaining to fulfill
    capacity, and Amazon EMR can only provisi"""

    instance_type_configs: Optional[list[InstanceTypeConfig]] = Field(default=UNSET, alias="InstanceTypeConfigs")
    """The instance type configurations that define the Amazon EC2 instances in the instance fleet."""

    launch_specifications: Optional[InstanceFleetProvisioningSpecifications] = Field(
        default=UNSET, alias="LaunchSpecifications"
    )
    resize_specifications: Optional[InstanceFleetResizingSpecifications] = Field(
        default=UNSET, alias="ResizeSpecifications"
    )
    context: Optional[str] = Field(default=UNSET, alias="Context")
    """Reserved."""


class InstanceFleetConfigDict(TypedDict):
    name: NotRequired[str]
    instance_fleet_type: InstanceFleetTypeOrStr
    target_on_demand_capacity: NotRequired[int]
    target_spot_capacity: NotRequired[int]
    instance_type_configs: NotRequired[list[InstanceTypeConfigDict]]
    launch_specifications: NotRequired[InstanceFleetProvisioningSpecificationsDict]
    resize_specifications: NotRequired[InstanceFleetResizingSpecificationsDict]
    context: NotRequired[str]
