from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAddJobFlowSteps(str, Enum):
    ELASTIC_MAP_REDUCE_ADD_JOB_FLOW_STEPS = "ElasticMapReduce.AddJobFlowSteps"

    __str__ = str.__str__


XAmzTargetAddJobFlowStepsOrStr: TypeAlias = Annotated[
    XAmzTargetAddJobFlowSteps | str, open_enum_validator(XAmzTargetAddJobFlowSteps)
]
