from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateJobFlowExecutionStatusDetail(str, Enum):
    """The state of the job flow."""

    STARTING = "STARTING"
    BOOTSTRAPPING = "BOOTSTRAPPING"
    RUNNING = "RUNNING"
    WAITING = "WAITING"
    SHUTTING_DOWN = "SHUTTING_DOWN"
    TERMINATED = "TERMINATED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


StateJobFlowExecutionStatusDetailOrStr: TypeAlias = Annotated[
    StateJobFlowExecutionStatusDetail | str, open_enum_validator(StateJobFlowExecutionStatusDetail)
]
