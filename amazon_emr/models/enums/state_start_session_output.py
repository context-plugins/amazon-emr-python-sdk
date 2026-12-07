from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateStartSessionOutput(str, Enum):
    """The state of the session at the time the request returned. When a session is first created, it enters the
    SUBMITTED state."""

    SUBMITTED = "SUBMITTED"
    STARTING = "STARTING"
    STARTED = "STARTED"
    IDLE = "IDLE"
    BUSY = "BUSY"
    TERMINATING = "TERMINATING"
    TERMINATED = "TERMINATED"
    FAILED = "FAILED"

    __str__ = str.__str__


StateStartSessionOutputOrStr: TypeAlias = Annotated[
    StateStartSessionOutput | str, open_enum_validator(StateStartSessionOutput)
]
