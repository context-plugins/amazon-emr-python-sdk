from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRemoveAutoScalingPolicy(str, Enum):
    ELASTIC_MAP_REDUCE_REMOVE_AUTO_SCALING_POLICY = "ElasticMapReduce.RemoveAutoScalingPolicy"

    __str__ = str.__str__


XAmzTargetRemoveAutoScalingPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetRemoveAutoScalingPolicy | str, open_enum_validator(XAmzTargetRemoveAutoScalingPolicy)
]
