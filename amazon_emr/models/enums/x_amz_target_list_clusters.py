from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListClusters(str, Enum):
    ELASTIC_MAP_REDUCE_LIST_CLUSTERS = "ElasticMapReduce.ListClusters"

    __str__ = str.__str__


XAmzTargetListClustersOrStr: TypeAlias = Annotated[
    XAmzTargetListClusters | str, open_enum_validator(XAmzTargetListClusters)
]
