from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyCluster(str, Enum):
    ELASTIC_MAP_REDUCE_MODIFY_CLUSTER = "ElasticMapReduce.ModifyCluster"

    __str__ = str.__str__


XAmzTargetModifyClusterOrStr: TypeAlias = Annotated[
    XAmzTargetModifyCluster | str, open_enum_validator(XAmzTargetModifyCluster)
]
