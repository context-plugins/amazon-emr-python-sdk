from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MarketScalingAction(str, Enum):
    """Not available for instance groups. Instance groups use the market type specified for the group."""

    ON_DEMAND = "ON_DEMAND"
    SPOT = "SPOT"

    __str__ = str.__str__


MarketScalingActionOrStr: TypeAlias = Annotated[MarketScalingAction | str, open_enum_validator(MarketScalingAction)]
