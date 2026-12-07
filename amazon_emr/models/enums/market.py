from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Market(str, Enum):
    """Not available for instance groups. Instance groups use the market type specified for the group."""

    ON_DEMAND = "ON_DEMAND"
    SPOT = "SPOT"

    __str__ = str.__str__


MarketOrStr: TypeAlias = Annotated[Market | str, open_enum_validator(Market)]
