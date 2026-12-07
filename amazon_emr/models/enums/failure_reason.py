from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailureReason(str, Enum):
    """The reasons why the endpoint has failed."""

    INTERNAL_ERROR = "INTERNAL_ERROR"
    USER_ERROR = "USER_ERROR"
    VALIDATION_ERROR = "VALIDATION_ERROR"
    CLUSTER_UNAVAILABLE = "CLUSTER_UNAVAILABLE"

    __str__ = str.__str__


FailureReasonOrStr: TypeAlias = Annotated[FailureReason | str, open_enum_validator(FailureReason)]
