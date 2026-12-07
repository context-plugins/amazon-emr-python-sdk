from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.unit_type import UnitTypeOrStr


class ComputeLimits(SdkBaseModel):
    unit_type: UnitTypeOrStr = Field(alias="UnitType")
    """The unit type used for specifying a managed scaling policy."""

    minimum_capacity_units: int = Field(alias="MinimumCapacityUnits")
    """The lower boundary of Amazon EC2 units. It is measured through vCPU cores or instances for instance groups and
    measured through units for instance fleets. Managed scaling activities are not allowed beyond this boundary. The
    limit only applies to the core and task nodes. The master node cannot be scaled after initial configuration."""

    maximum_capacity_units: int = Field(alias="MaximumCapacityUnits")
    """The upper boundary of Amazon EC2 units. It is measured through vCPU cores or instances for instance groups and
    measured through units for instance fleets. Managed scaling activities are not allowed beyond this boundary. The
    limit only applies to the core and task nodes. The master node cannot be scaled after initial configuration."""

    maximum_on_demand_capacity_units: Optional[int] = Field(default=UNSET, alias="MaximumOnDemandCapacityUnits")
    """The upper boundary of On-Demand Amazon EC2 units. It is measured through vCPU cores or instances for instance
    groups and measured through units for instance fleets. The On-Demand units are not allowed to scale beyond this
    boundary. The parameter is used to split capacity allocation between On-Demand and Spot Instances."""

    maximum_core_capacity_units: Optional[int] = Field(default=UNSET, alias="MaximumCoreCapacityUnits")
    """The upper boundary of Amazon EC2 units for core node type in a cluster. It is measured through vCPU cores or
    instances for instance groups and measured through units for instance fleets. The core units are not allowed to
    scale beyond this boundary. The parameter is used to split capacity allocation between core and task nodes."""


class ComputeLimitsDict(TypedDict):
    unit_type: UnitTypeOrStr
    minimum_capacity_units: int
    maximum_capacity_units: int
    maximum_on_demand_capacity_units: NotRequired[int]
    maximum_core_capacity_units: NotRequired[int]
