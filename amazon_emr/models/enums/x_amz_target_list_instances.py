from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListInstances(str, Enum):
    ELASTIC_MAP_REDUCE_LIST_INSTANCES = "ElasticMapReduce.ListInstances"

    __str__ = str.__str__


XAmzTargetListInstancesOrStr: TypeAlias = Annotated[
    XAmzTargetListInstances | str, open_enum_validator(XAmzTargetListInstances)
]
