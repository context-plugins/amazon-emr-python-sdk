from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonEmrInstanceFleetApi(str, Enum):
    """A code corresponding to the reason the state change occurred."""

    INTERNAL_ERROR = "INTERNAL_ERROR"
    VALIDATION_ERROR = "VALIDATION_ERROR"
    INSTANCE_FAILURE = "INSTANCE_FAILURE"
    CLUSTER_TERMINATED = "CLUSTER_TERMINATED"

    __str__ = str.__str__


CodeAmazonEmrInstanceFleetApiOrStr: TypeAlias = Annotated[
    CodeAmazonEmrInstanceFleetApi | str, open_enum_validator(CodeAmazonEmrInstanceFleetApi)
]
