from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEmrClustersApi(str, Enum):
    ELASTIC_MAP_REDUCE_DESCRIBE_CLUSTER = "ElasticMapReduce.DescribeCluster"

    __str__ = str.__str__


XAmzTargetAmazonEmrClustersApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEmrClustersApi | str, open_enum_validator(XAmzTargetAmazonEmrClustersApi)
]
