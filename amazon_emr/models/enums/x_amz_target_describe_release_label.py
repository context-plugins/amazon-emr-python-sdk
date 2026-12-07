from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeReleaseLabel(str, Enum):
    ELASTIC_MAP_REDUCE_DESCRIBE_RELEASE_LABEL = "ElasticMapReduce.DescribeReleaseLabel"

    __str__ = str.__str__


XAmzTargetDescribeReleaseLabelOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeReleaseLabel | str, open_enum_validator(XAmzTargetDescribeReleaseLabel)
]
