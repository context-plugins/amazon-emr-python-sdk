from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PlacementStrategy(str, Enum):
    """Amazon EC2 Placement Group strategy associated with instance role. Starting with Amazon EMR release 5.23.0, the
    only supported placement strategy is SPREAD for the MASTER instance role."""

    SPREAD = "SPREAD"
    PARTITION = "PARTITION"
    CLUSTER = "CLUSTER"
    NONE = "NONE"

    __str__ = str.__str__


PlacementStrategyOrStr: TypeAlias = Annotated[PlacementStrategy | str, open_enum_validator(PlacementStrategy)]
