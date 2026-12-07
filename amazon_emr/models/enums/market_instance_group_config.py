from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MarketInstanceGroupConfig(str, Enum):
    """Market type of the Amazon EC2 instances used to create a cluster node."""

    ON_DEMAND = "ON_DEMAND"
    SPOT = "SPOT"

    __str__ = str.__str__


MarketInstanceGroupConfigOrStr: TypeAlias = Annotated[
    MarketInstanceGroupConfig | str, open_enum_validator(MarketInstanceGroupConfig)
]
