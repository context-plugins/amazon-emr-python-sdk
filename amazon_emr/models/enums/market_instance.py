from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MarketInstance(str, Enum):
    """The instance purchasing option. Valid values are ON_DEMAND or SPOT."""

    ON_DEMAND = "ON_DEMAND"
    SPOT = "SPOT"

    __str__ = str.__str__


MarketInstanceOrStr: TypeAlias = Annotated[MarketInstance | str, open_enum_validator(MarketInstance)]
