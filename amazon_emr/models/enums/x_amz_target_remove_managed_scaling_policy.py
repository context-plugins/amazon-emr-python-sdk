from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRemoveManagedScalingPolicy(str, Enum):
    ELASTIC_MAP_REDUCE_REMOVE_MANAGED_SCALING_POLICY = "ElasticMapReduce.RemoveManagedScalingPolicy"

    __str__ = str.__str__


XAmzTargetRemoveManagedScalingPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetRemoveManagedScalingPolicy | str, open_enum_validator(XAmzTargetRemoveManagedScalingPolicy)
]
