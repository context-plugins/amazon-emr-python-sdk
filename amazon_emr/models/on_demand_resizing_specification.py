from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allocation_strategy_on_demand_resizing_specification import (
    AllocationStrategyOnDemandResizingSpecificationOrStr,
)
from .on_demand_capacity_reservation_options import (
    OnDemandCapacityReservationOptions,
    OnDemandCapacityReservationOptionsDict,
)


class OnDemandResizingSpecification(SdkBaseModel):
    timeout_duration_minutes: Optional[int] = Field(default=UNSET, alias="TimeoutDurationMinutes")
    """On-Demand resize timeout in minutes. If On-Demand Instances are not provisioned within this time, the resize
    workflow stops. The minimum value is 5 minutes, and the maximum value is 10,080 minutes (7 days). The timeout
    applies to all resize workflows on the Instance Fleet. The resize could be triggered by Amazon EMR Managed Scaling
    or by the customer (via Amazon EMR Console, Amazon EMR CLI modify-instance-fleet or Amazon EMR SDK
    ModifyInstanceFleet API) or by Amazon EMR due to Amazon EC2 Spot Reclamation."""

    allocation_strategy: Optional[AllocationStrategyOnDemandResizingSpecificationOrStr] = Field(
        default=UNSET, alias="AllocationStrategy"
    )
    """Specifies the allocation strategy to use to launch On-Demand instances during a resize. The default is
    lowest-price."""

    capacity_reservation_options: Optional[OnDemandCapacityReservationOptions] = Field(
        default=UNSET, alias="CapacityReservationOptions"
    )


class OnDemandResizingSpecificationDict(TypedDict):
    timeout_duration_minutes: NotRequired[int]
    allocation_strategy: NotRequired[AllocationStrategyOnDemandResizingSpecificationOrStr]
    capacity_reservation_options: NotRequired[OnDemandCapacityReservationOptionsDict]
