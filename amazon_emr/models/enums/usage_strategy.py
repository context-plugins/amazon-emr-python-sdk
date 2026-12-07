from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UsageStrategy(str, Enum):
    """Indicates whether to use unused Capacity Reservations for fulfilling On-Demand capacity. If you specify
    use-capacity-reservations-first, the fleet uses unused Capacity Reservations to fulfill On-Demand capacity up to the
    target On-Demand capacity. If multiple instance pools have unused Capacity Reservations, the On-Demand allocation
    strategy (lowest-price) is applied. If the number of unused Capacity Reservations is less than the On-Demand target
    capacity, the remaining On-Demand target capacity is launched according to the On-Demand allocation strategy
    (lowest-price). If you do not specify a"""

    USE_CAPACITY_RESERVATIONS_FIRST = "use-capacity-reservations-first"

    __str__ = str.__str__


UsageStrategyOrStr: TypeAlias = Annotated[UsageStrategy | str, open_enum_validator(UsageStrategy)]
