from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Statistic(str, Enum):
    """The statistic to apply to the metric associated with the alarm. The default is AVERAGE."""

    SAMPLE_COUNT = "SAMPLE_COUNT"
    AVERAGE = "AVERAGE"
    SUM = "SUM"
    MINIMUM = "MINIMUM"
    MAXIMUM = "MAXIMUM"

    __str__ = str.__str__


StatisticOrStr: TypeAlias = Annotated[Statistic | str, open_enum_validator(Statistic)]
