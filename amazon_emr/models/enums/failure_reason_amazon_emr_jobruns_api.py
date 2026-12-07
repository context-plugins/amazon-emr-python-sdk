from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FailureReasonAmazonEmrJobrunsApi(str, Enum):
    """The reasons why the job run has failed."""

    INTERNAL_ERROR = "INTERNAL_ERROR"
    USER_ERROR = "USER_ERROR"
    VALIDATION_ERROR = "VALIDATION_ERROR"
    CLUSTER_UNAVAILABLE = "CLUSTER_UNAVAILABLE"

    __str__ = str.__str__


FailureReasonAmazonEmrJobrunsApiOrStr: TypeAlias = Annotated[
    FailureReasonAmazonEmrJobrunsApi | str, open_enum_validator(FailureReasonAmazonEmrJobrunsApi)
]
