from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEmrManagedScalingPolicyApi(str, Enum):
    ELASTIC_MAP_REDUCE_GET_MANAGED_SCALING_POLICY = "ElasticMapReduce.GetManagedScalingPolicy"

    __str__ = str.__str__


XAmzTargetAmazonEmrManagedScalingPolicyApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEmrManagedScalingPolicyApi | str, open_enum_validator(XAmzTargetAmazonEmrManagedScalingPolicyApi)
]
