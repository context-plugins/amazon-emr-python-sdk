from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeInstanceStateChangeReason(str, Enum):
    """The programmable code for the state change reason."""

    INTERNAL_ERROR = "INTERNAL_ERROR"
    VALIDATION_ERROR = "VALIDATION_ERROR"
    INSTANCE_FAILURE = "INSTANCE_FAILURE"
    BOOTSTRAP_FAILURE = "BOOTSTRAP_FAILURE"
    CLUSTER_TERMINATED = "CLUSTER_TERMINATED"

    __str__ = str.__str__


CodeInstanceStateChangeReasonOrStr: TypeAlias = Annotated[
    CodeInstanceStateChangeReason | str, open_enum_validator(CodeInstanceStateChangeReason)
]
