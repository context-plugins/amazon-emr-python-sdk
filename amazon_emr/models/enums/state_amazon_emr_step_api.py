from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonEmrStepApi(str, Enum):
    """The execution state of the cluster step."""

    PENDING = "PENDING"
    CANCEL_PENDING = "CANCEL_PENDING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"
    FAILED = "FAILED"
    INTERRUPTED = "INTERRUPTED"

    __str__ = str.__str__


StateAmazonEmrStepApiOrStr: TypeAlias = Annotated[
    StateAmazonEmrStepApi | str, open_enum_validator(StateAmazonEmrStepApi)
]
