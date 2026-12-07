from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEmrNotebookExecutionApi(str, Enum):
    ELASTIC_MAP_REDUCE_DESCRIBE_NOTEBOOK_EXECUTION = "ElasticMapReduce.DescribeNotebookExecution"

    __str__ = str.__str__


XAmzTargetAmazonEmrNotebookExecutionApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEmrNotebookExecutionApi | str, open_enum_validator(XAmzTargetAmazonEmrNotebookExecutionApi)
]
