from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonEmrSessionApi(str, Enum):
    """The current state of the session. Valid values are SUBMITTED, STARTING, STARTED, IDLE, BUSY, TERMINATING,
    TERMINATED, and FAILED."""

    SUBMITTED = "SUBMITTED"
    STARTING = "STARTING"
    STARTED = "STARTED"
    IDLE = "IDLE"
    BUSY = "BUSY"
    TERMINATING = "TERMINATING"
    TERMINATED = "TERMINATED"
    FAILED = "FAILED"

    __str__ = str.__str__


StateAmazonEmrSessionApiOrStr: TypeAlias = Annotated[
    StateAmazonEmrSessionApi | str, open_enum_validator(StateAmazonEmrSessionApi)
]
