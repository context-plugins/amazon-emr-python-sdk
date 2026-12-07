from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllocationStrategyOnDemandResizingSpecification(str, Enum):
    """Specifies the allocation strategy to use to launch On-Demand instances during a resize. The default is
    lowest-price."""

    LOWEST_PRICE = "lowest-price"
    PRIORITIZED = "prioritized"

    __str__ = str.__str__


AllocationStrategyOnDemandResizingSpecificationOrStr: TypeAlias = Annotated[
    AllocationStrategyOnDemandResizingSpecification | str,
    open_enum_validator(AllocationStrategyOnDemandResizingSpecification),
]
