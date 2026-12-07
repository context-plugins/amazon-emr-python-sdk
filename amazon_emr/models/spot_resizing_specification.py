from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.allocation_strategy_spot_resizing_specification import AllocationStrategySpotResizingSpecificationOrStr


class SpotResizingSpecification(SdkBaseModel):
    timeout_duration_minutes: Optional[int] = Field(default=UNSET, alias="TimeoutDurationMinutes")
    """Spot resize timeout in minutes. If Spot Instances are not provisioned within this time, the resize workflow will
    stop provisioning of Spot instances. Minimum value is 5 minutes and maximum value is 10,080 minutes (7 days). The
    timeout applies to all resize workflows on the Instance Fleet. The resize could be triggered by Amazon EMR Managed
    Scaling or by the customer (via Amazon EMR Console, Amazon EMR CLI modify-instance-fleet or Amazon EMR SDK
    ModifyInstanceFleet API) or by Amazon EMR due to Amazon EC2 Spot Reclamation."""

    allocation_strategy: Optional[AllocationStrategySpotResizingSpecificationOrStr] = Field(
        default=UNSET, alias="AllocationStrategy"
    )
    """Specifies the allocation strategy to use to launch Spot instances during a resize. If you run Amazon EMR releases
    6.9.0 or higher, the default is price-capacity-optimized. If you run Amazon EMR releases 6.8.0 or lower, the default
    is capacity-optimized."""


class SpotResizingSpecificationDict(TypedDict):
    timeout_duration_minutes: NotRequired[int]
    allocation_strategy: NotRequired[AllocationStrategySpotResizingSpecificationOrStr]
