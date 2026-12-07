from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTarget(str, Enum):
    ELASTIC_MAP_REDUCE_GET_AUTO_TERMINATION_POLICY = "ElasticMapReduce.GetAutoTerminationPolicy"

    __str__ = str.__str__


XAmzTargetOrStr: TypeAlias = Annotated[XAmzTarget | str, open_enum_validator(XAmzTarget)]
