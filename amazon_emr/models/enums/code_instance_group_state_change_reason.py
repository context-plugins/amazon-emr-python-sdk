from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeInstanceGroupStateChangeReason(str, Enum):
    """The programmable code for the state change reason."""

    INTERNAL_ERROR = "INTERNAL_ERROR"
    VALIDATION_ERROR = "VALIDATION_ERROR"
    INSTANCE_FAILURE = "INSTANCE_FAILURE"
    CLUSTER_TERMINATED = "CLUSTER_TERMINATED"

    __str__ = str.__str__


CodeInstanceGroupStateChangeReasonOrStr: TypeAlias = Annotated[
    CodeInstanceGroupStateChangeReason | str, open_enum_validator(CodeInstanceGroupStateChangeReason)
]
