from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SessionState(str, Enum):
    SUBMITTED = "SUBMITTED"
    STARTING = "STARTING"
    STARTED = "STARTED"
    IDLE = "IDLE"
    BUSY = "BUSY"
    TERMINATING = "TERMINATING"
    TERMINATED = "TERMINATED"
    FAILED = "FAILED"

    __str__ = str.__str__


SessionStateOrStr: TypeAlias = Annotated[SessionState | str, open_enum_validator(SessionState)]
