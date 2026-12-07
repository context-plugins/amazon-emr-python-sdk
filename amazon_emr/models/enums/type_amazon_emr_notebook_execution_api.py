from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonEmrNotebookExecutionApi(str, Enum):
    """The type of execution engine. A value of EMR specifies an Amazon EMR cluster."""

    EMR = "EMR"

    __str__ = str.__str__


TypeAmazonEmrNotebookExecutionApiOrStr: TypeAlias = Annotated[
    TypeAmazonEmrNotebookExecutionApi | str, open_enum_validator(TypeAmazonEmrNotebookExecutionApi)
]
