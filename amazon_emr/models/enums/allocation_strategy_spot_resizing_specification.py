from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllocationStrategySpotResizingSpecification(str, Enum):
    """Specifies the allocation strategy to use to launch Spot instances during a resize. If you run Amazon EMR releases
    6.9.0 or higher, the default is price-capacity-optimized. If you run Amazon EMR releases 6.8.0 or lower, the default
    is capacity-optimized."""

    CAPACITY_OPTIMIZED = "capacity-optimized"
    PRICE_CAPACITY_OPTIMIZED = "price-capacity-optimized"
    LOWEST_PRICE = "lowest-price"
    DIVERSIFIED = "diversified"
    CAPACITY_OPTIMIZED_PRIORITIZED = "capacity-optimized-prioritized"

    __str__ = str.__str__


AllocationStrategySpotResizingSpecificationOrStr: TypeAlias = Annotated[
    AllocationStrategySpotResizingSpecification | str, open_enum_validator(AllocationStrategySpotResizingSpecification)
]
