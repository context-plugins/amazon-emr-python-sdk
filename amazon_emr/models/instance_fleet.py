from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_fleet_type_instance_fleet import InstanceFleetTypeInstanceFleetOrStr
from .instance_fleet_provisioning_specifications import (
    InstanceFleetProvisioningSpecifications,
    InstanceFleetProvisioningSpecificationsDict,
)
from .instance_fleet_resizing_specifications import (
    InstanceFleetResizingSpecifications,
    InstanceFleetResizingSpecificationsDict,
)
from .instance_fleet_status import InstanceFleetStatus, InstanceFleetStatusDict
from .instance_type_specification import InstanceTypeSpecification, InstanceTypeSpecificationDict


class InstanceFleet(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The unique identifier of the instance fleet."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """A friendly name for the instance fleet."""

    status: Optional[InstanceFleetStatus] = Field(default=UNSET, alias="Status")
    instance_fleet_type: Optional[InstanceFleetTypeInstanceFleetOrStr] = Field(default=UNSET, alias="InstanceFleetType")
    """The node type that the instance fleet hosts. Valid values are MASTER, CORE, or TASK."""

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
    Each instance configuration has a specified WeightedCapacity. When a Spot instance is provisioned, the
    WeightedCapacity units count toward the target capacity. Amazon EMR provisions instances until the target capacity
    is totally fulfilled, even if this results in an overage. For example, if there are 2 units remaining to fulfill
    capacity, and Amazon EMR can only provisi"""

    provisioned_on_demand_capacity: Optional[int] = Field(default=UNSET, alias="ProvisionedOnDemandCapacity")
    """The number of On-Demand units that have been provisioned for the instance fleet to fulfill
    TargetOnDemandCapacity. This provisioned capacity might be less than or greater than TargetOnDemandCapacity."""

    provisioned_spot_capacity: Optional[int] = Field(default=UNSET, alias="ProvisionedSpotCapacity")
    """The number of Spot units that have been provisioned for this instance fleet to fulfill TargetSpotCapacity. This
    provisioned capacity might be less than or greater than TargetSpotCapacity."""

    instance_type_specifications: Optional[list[InstanceTypeSpecification]] = Field(
        default=UNSET, alias="InstanceTypeSpecifications"
    )
    """An array of specifications for the instance types that comprise an instance fleet."""

    launch_specifications: Optional[InstanceFleetProvisioningSpecifications] = Field(
        default=UNSET, alias="LaunchSpecifications"
    )
    resize_specifications: Optional[InstanceFleetResizingSpecifications] = Field(
        default=UNSET, alias="ResizeSpecifications"
    )
    context: Optional[str] = Field(default=UNSET, alias="Context")
    """Reserved."""


class InstanceFleetDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    status: NotRequired[InstanceFleetStatusDict]
    instance_fleet_type: NotRequired[InstanceFleetTypeInstanceFleetOrStr]
    target_on_demand_capacity: NotRequired[int]
    target_spot_capacity: NotRequired[int]
    provisioned_on_demand_capacity: NotRequired[int]
    provisioned_spot_capacity: NotRequired[int]
    instance_type_specifications: NotRequired[list[InstanceTypeSpecificationDict]]
    launch_specifications: NotRequired[InstanceFleetProvisioningSpecificationsDict]
    resize_specifications: NotRequired[InstanceFleetResizingSpecificationsDict]
    context: NotRequired[str]
