from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutAutoScalingPolicy(str, Enum):
    ELASTIC_MAP_REDUCE_PUT_AUTO_SCALING_POLICY = "ElasticMapReduce.PutAutoScalingPolicy"

    __str__ = str.__str__


XAmzTargetPutAutoScalingPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutAutoScalingPolicy | str, open_enum_validator(XAmzTargetPutAutoScalingPolicy)
]
