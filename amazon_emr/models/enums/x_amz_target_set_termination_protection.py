from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetTerminationProtection(str, Enum):
    ELASTIC_MAP_REDUCE_SET_TERMINATION_PROTECTION = "ElasticMapReduce.SetTerminationProtection"

    __str__ = str.__str__


XAmzTargetSetTerminationProtectionOrStr: TypeAlias = Annotated[
    XAmzTargetSetTerminationProtection | str, open_enum_validator(XAmzTargetSetTerminationProtection)
]
