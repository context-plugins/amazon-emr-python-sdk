from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllocationStrategy(str, Enum):
    """Specifies one of the following strategies to launch Spot Instance fleets: capacity-optimized,
    price-capacity-optimized, lowest-price, or diversified, and capacity-optimized-prioritized. For more information on
    the provisioning strategies, see Allocation strategies for Spot Instances in the Amazon EC2 User Guide for Linux
    Instances. When you launch a Spot Instance fleet with the old console, it automatically launches with the
    capacity-optimized strategy. You can't change the allocation strategy from the old console."""

    CAPACITY_OPTIMIZED = "capacity-optimized"
    PRICE_CAPACITY_OPTIMIZED = "price-capacity-optimized"
    LOWEST_PRICE = "lowest-price"
    DIVERSIFIED = "diversified"
    CAPACITY_OPTIMIZED_PRIORITIZED = "capacity-optimized-prioritized"

    __str__ = str.__str__


AllocationStrategyOrStr: TypeAlias = Annotated[AllocationStrategy | str, open_enum_validator(AllocationStrategy)]
