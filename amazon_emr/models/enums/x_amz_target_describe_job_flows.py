from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeJobFlows(str, Enum):
    ELASTIC_MAP_REDUCE_DESCRIBE_JOB_FLOWS = "ElasticMapReduce.DescribeJobFlows"

    __str__ = str.__str__


XAmzTargetDescribeJobFlowsOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeJobFlows | str, open_enum_validator(XAmzTargetDescribeJobFlows)
]
