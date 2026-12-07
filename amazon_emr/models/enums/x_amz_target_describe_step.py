from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeStep(str, Enum):
    ELASTIC_MAP_REDUCE_DESCRIBE_STEP = "ElasticMapReduce.DescribeStep"

    __str__ = str.__str__


XAmzTargetDescribeStepOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeStep | str, open_enum_validator(XAmzTargetDescribeStep)
]
