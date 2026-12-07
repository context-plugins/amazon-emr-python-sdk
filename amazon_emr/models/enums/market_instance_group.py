from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MarketInstanceGroup(str, Enum):
    """The marketplace to provision instances for this group. Valid values are ON_DEMAND or SPOT."""

    ON_DEMAND = "ON_DEMAND"
    SPOT = "SPOT"

    __str__ = str.__str__


MarketInstanceGroupOrStr: TypeAlias = Annotated[MarketInstanceGroup | str, open_enum_validator(MarketInstanceGroup)]
