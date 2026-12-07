from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTerminateJobFlows(str, Enum):
    ELASTIC_MAP_REDUCE_TERMINATE_JOB_FLOWS = "ElasticMapReduce.TerminateJobFlows"

    __str__ = str.__str__


XAmzTargetTerminateJobFlowsOrStr: TypeAlias = Annotated[
    XAmzTargetTerminateJobFlows | str, open_enum_validator(XAmzTargetTerminateJobFlows)
]
