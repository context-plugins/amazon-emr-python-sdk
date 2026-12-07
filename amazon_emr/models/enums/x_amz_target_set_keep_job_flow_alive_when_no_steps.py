from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetKeepJobFlowAliveWhenNoSteps(str, Enum):
    ELASTIC_MAP_REDUCE_SET_KEEP_JOB_FLOW_ALIVE_WHEN_NO_STEPS = "ElasticMapReduce.SetKeepJobFlowAliveWhenNoSteps"

    __str__ = str.__str__


XAmzTargetSetKeepJobFlowAliveWhenNoStepsOrStr: TypeAlias = Annotated[
    XAmzTargetSetKeepJobFlowAliveWhenNoSteps | str, open_enum_validator(XAmzTargetSetKeepJobFlowAliveWhenNoSteps)
]
