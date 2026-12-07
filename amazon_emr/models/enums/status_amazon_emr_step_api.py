from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonEmrStepApi(str, Enum):
    """The status of a CancelSteps Request. The value may be SUBMITTED or FAILED."""

    SUBMITTED = "SUBMITTED"
    FAILED = "FAILED"

    __str__ = str.__str__


StatusAmazonEmrStepApiOrStr: TypeAlias = Annotated[
    StatusAmazonEmrStepApi | str, open_enum_validator(StatusAmazonEmrStepApi)
]
