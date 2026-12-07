from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetUnhealthyNodeReplacement(str, Enum):
    ELASTIC_MAP_REDUCE_SET_UNHEALTHY_NODE_REPLACEMENT = "ElasticMapReduce.SetUnhealthyNodeReplacement"

    __str__ = str.__str__


XAmzTargetSetUnhealthyNodeReplacementOrStr: TypeAlias = Annotated[
    XAmzTargetSetUnhealthyNodeReplacement | str, open_enum_validator(XAmzTargetSetUnhealthyNodeReplacement)
]
