from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListNotebookExecutions(str, Enum):
    ELASTIC_MAP_REDUCE_LIST_NOTEBOOK_EXECUTIONS = "ElasticMapReduce.ListNotebookExecutions"

    __str__ = str.__str__


XAmzTargetListNotebookExecutionsOrStr: TypeAlias = Annotated[
    XAmzTargetListNotebookExecutions | str, open_enum_validator(XAmzTargetListNotebookExecutions)
]
