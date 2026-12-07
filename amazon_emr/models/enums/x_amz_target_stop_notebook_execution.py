from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStopNotebookExecution(str, Enum):
    ELASTIC_MAP_REDUCE_STOP_NOTEBOOK_EXECUTION = "ElasticMapReduce.StopNotebookExecution"

    __str__ = str.__str__


XAmzTargetStopNotebookExecutionOrStr: TypeAlias = Annotated[
    XAmzTargetStopNotebookExecution | str, open_enum_validator(XAmzTargetStopNotebookExecution)
]
