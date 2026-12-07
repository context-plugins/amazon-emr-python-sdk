from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutManagedScalingPolicy(str, Enum):
    ELASTIC_MAP_REDUCE_PUT_MANAGED_SCALING_POLICY = "ElasticMapReduce.PutManagedScalingPolicy"

    __str__ = str.__str__


XAmzTargetPutManagedScalingPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetPutManagedScalingPolicy | str, open_enum_validator(XAmzTargetPutManagedScalingPolicy)
]
