from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.capacity_reservation_preference import CapacityReservationPreferenceOrStr
from .enums.usage_strategy import UsageStrategyOrStr


class OnDemandCapacityReservationOptions(SdkBaseModel):
    usage_strategy: Optional[UsageStrategyOrStr] = Field(default=UNSET, alias="UsageStrategy")
    """Indicates whether to use unused Capacity Reservations for fulfilling On-Demand capacity. If you specify
    use-capacity-reservations-first, the fleet uses unused Capacity Reservations to fulfill On-Demand capacity up to the
    target On-Demand capacity. If multiple instance pools have unused Capacity Reservations, the On-Demand allocation
    strategy (lowest-price) is applied. If the number of unused Capacity Reservations is less than the On-Demand target
    capacity, the remaining On-Demand target capacity is launched according to the On-Demand allocation strategy
    (lowest-price). If you do not specify a"""

    capacity_reservation_preference: Optional[CapacityReservationPreferenceOrStr] = Field(
        default=UNSET, alias="CapacityReservationPreference"
    )
    """Indicates the instance's Capacity Reservation preferences. Possible preferences include: open - The instance can
    run in any open Capacity Reservation that has matching attributes (instance type, platform, Availability Zone). none
    - The instance avoids running in a Capacity Reservation even if one is available. The instance runs as an On-Demand
    Instance."""

    capacity_reservation_resource_group_arn: Optional[str] = Field(
        default=UNSET, alias="CapacityReservationResourceGroupArn"
    )
    """The ARN of the Capacity Reservation resource group in which to run the instance."""


class OnDemandCapacityReservationOptionsDict(TypedDict):
    usage_strategy: NotRequired[UsageStrategyOrStr]
    capacity_reservation_preference: NotRequired[CapacityReservationPreferenceOrStr]
    capacity_reservation_resource_group_arn: NotRequired[str]
