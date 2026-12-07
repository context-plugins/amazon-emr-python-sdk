from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRemoveAutoTerminationPolicy(str, Enum):
    ELASTIC_MAP_REDUCE_REMOVE_AUTO_TERMINATION_POLICY = "ElasticMapReduce.RemoveAutoTerminationPolicy"

    __str__ = str.__str__


XAmzTargetRemoveAutoTerminationPolicyOrStr: TypeAlias = Annotated[
    XAmzTargetRemoveAutoTerminationPolicy | str, open_enum_validator(XAmzTargetRemoveAutoTerminationPolicy)
]
