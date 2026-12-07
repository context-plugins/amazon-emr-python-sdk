from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScalingStrategy(str, Enum):
    """Determines whether a custom scaling utilization performance index can be set. Possible values include ADVANCED or
    DEFAULT."""

    DEFAULT = "DEFAULT"
    ADVANCED = "ADVANCED"

    __str__ = str.__str__


ScalingStrategyOrStr: TypeAlias = Annotated[ScalingStrategy | str, open_enum_validator(ScalingStrategy)]
