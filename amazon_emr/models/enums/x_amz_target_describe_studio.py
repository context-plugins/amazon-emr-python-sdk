from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeStudio(str, Enum):
    ELASTIC_MAP_REDUCE_DESCRIBE_STUDIO = "ElasticMapReduce.DescribeStudio"

    __str__ = str.__str__


XAmzTargetDescribeStudioOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeStudio | str, open_enum_validator(XAmzTargetDescribeStudio)
]
