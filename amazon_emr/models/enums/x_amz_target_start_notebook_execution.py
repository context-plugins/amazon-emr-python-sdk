from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartNotebookExecution(str, Enum):
    ELASTIC_MAP_REDUCE_START_NOTEBOOK_EXECUTION = "ElasticMapReduce.StartNotebookExecution"

    __str__ = str.__str__


XAmzTargetStartNotebookExecutionOrStr: TypeAlias = Annotated[
    XAmzTargetStartNotebookExecution | str, open_enum_validator(XAmzTargetStartNotebookExecution)
]
