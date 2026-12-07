from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetRunJobFlow(str, Enum):
    ELASTIC_MAP_REDUCE_RUN_JOB_FLOW = "ElasticMapReduce.RunJobFlow"

    __str__ = str.__str__


XAmzTargetRunJobFlowOrStr: TypeAlias = Annotated[XAmzTargetRunJobFlow | str, open_enum_validator(XAmzTargetRunJobFlow)]
