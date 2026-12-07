from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allocation_strategy_on_demand_provisioning_specification import (
    AllocationStrategyOnDemandProvisioningSpecificationOrStr,
)
from .on_demand_capacity_reservation_options import (
    OnDemandCapacityReservationOptions,
    OnDemandCapacityReservationOptionsDict,
)


class OnDemandProvisioningSpecification(SdkBaseModel):
    allocation_strategy: AllocationStrategyOnDemandProvisioningSpecificationOrStr = Field(alias="AllocationStrategy")
    """Specifies the strategy to use in launching On-Demand instance fleets. Available options are lowest-price and
    prioritized. lowest-price specifies to launch the instances with the lowest price first, and prioritized specifies
    that Amazon EMR should launch the instances with the highest priority first. The default is lowest-price."""

    capacity_reservation_options: Optional[OnDemandCapacityReservationOptions] = Field(
        default=UNSET, alias="CapacityReservationOptions"
    )


class OnDemandProvisioningSpecificationDict(TypedDict):
    allocation_strategy: AllocationStrategyOnDemandProvisioningSpecificationOrStr
    capacity_reservation_options: NotRequired[OnDemandCapacityReservationOptionsDict]
