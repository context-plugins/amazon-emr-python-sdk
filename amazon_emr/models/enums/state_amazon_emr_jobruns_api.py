from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonEmrJobrunsApi(str, Enum):
    """The state of the job run."""

    PENDING = "PENDING"
    SUBMITTED = "SUBMITTED"
    RUNNING = "RUNNING"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    CANCEL_PENDING = "CANCEL_PENDING"
    COMPLETED = "COMPLETED"

    __str__ = str.__str__


StateAmazonEmrJobrunsApiOrStr: TypeAlias = Annotated[
    StateAmazonEmrJobrunsApi | str, open_enum_validator(StateAmazonEmrJobrunsApi)
]
