from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MarketVariantOlrmza(str, Enum):
    """Market type of the Amazon EC2 instances used to create a cluster node."""

    ON_DEMAND = "ON_DEMAND"
    SPOT = "SPOT"

    __str__ = str.__str__


MarketVariantOlrmzaOrStr: TypeAlias = Annotated[MarketVariantOlrmza | str, open_enum_validator(MarketVariantOlrmza)]
