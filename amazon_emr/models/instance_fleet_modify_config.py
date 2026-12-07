from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_fleet_resizing_specifications import (
    InstanceFleetResizingSpecifications,
    InstanceFleetResizingSpecificationsDict,
)
from .instance_type_config import InstanceTypeConfig, InstanceTypeConfigDict


class InstanceFleetModifyConfig(SdkBaseModel):
    instance_fleet_id: str = Field(alias="InstanceFleetId")
    """A unique identifier for the instance fleet."""

    target_on_demand_capacity: Optional[int] = Field(default=UNSET, alias="TargetOnDemandCapacity")
    """The target capacity of On-Demand units for the instance fleet. For more information see
    InstanceFleetConfig$TargetOnDemandCapacity."""

    target_spot_capacity: Optional[int] = Field(default=UNSET, alias="TargetSpotCapacity")
    """The target capacity of Spot units for the instance fleet. For more information, see
    InstanceFleetConfig$TargetSpotCapacity."""

    resize_specifications: Optional[InstanceFleetResizingSpecifications] = Field(
        default=UNSET, alias="ResizeSpecifications"
    )
    instance_type_configs: Optional[list[InstanceTypeConfig]] = Field(default=UNSET, alias="InstanceTypeConfigs")
    """An array of InstanceTypeConfig objects that specify how Amazon EMR provisions Amazon EC2 instances when it
    fulfills On-Demand and Spot capacities. For more information, see InstanceTypeConfig."""

    context: Optional[str] = Field(default=UNSET, alias="Context")
    """Reserved."""


class InstanceFleetModifyConfigDict(TypedDict):
    instance_fleet_id: str
    target_on_demand_capacity: NotRequired[int]
    target_spot_capacity: NotRequired[int]
    resize_specifications: NotRequired[InstanceFleetResizingSpecificationsDict]
    instance_type_configs: NotRequired[list[InstanceTypeConfigDict]]
    context: NotRequired[str]
