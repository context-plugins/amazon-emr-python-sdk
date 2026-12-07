from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateTerminateSessionOutput(str, Enum):
    """The state of the session after the terminate request has been accepted."""

    SUBMITTED = "SUBMITTED"
    STARTING = "STARTING"
    STARTED = "STARTED"
    IDLE = "IDLE"
    BUSY = "BUSY"
    TERMINATING = "TERMINATING"
    TERMINATED = "TERMINATED"
    FAILED = "FAILED"

    __str__ = str.__str__


StateTerminateSessionOutputOrStr: TypeAlias = Annotated[
    StateTerminateSessionOutput | str, open_enum_validator(StateTerminateSessionOutput)
]
