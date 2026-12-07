from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllocationStrategyOnDemandProvisioningSpecification(str, Enum):
    """Specifies the strategy to use in launching On-Demand instance fleets. Available options are lowest-price and
    prioritized. lowest-price specifies to launch the instances with the lowest price first, and prioritized specifies
    that Amazon EMR should launch the instances with the highest priority first. The default is lowest-price."""

    LOWEST_PRICE = "lowest-price"
    PRIORITIZED = "prioritized"

    __str__ = str.__str__


AllocationStrategyOnDemandProvisioningSpecificationOrStr: TypeAlias = Annotated[
    AllocationStrategyOnDemandProvisioningSpecification | str,
    open_enum_validator(AllocationStrategyOnDemandProvisioningSpecification),
]
