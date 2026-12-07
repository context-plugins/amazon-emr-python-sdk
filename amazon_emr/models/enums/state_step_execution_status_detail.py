from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateStepExecutionStatusDetail(str, Enum):
    """The state of the step."""

    PENDING = "PENDING"
    RUNNING = "RUNNING"
    CONTINUE = "CONTINUE"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"
    FAILED = "FAILED"
    INTERRUPTED = "INTERRUPTED"

    __str__ = str.__str__


StateStepExecutionStatusDetailOrStr: TypeAlias = Annotated[
    StateStepExecutionStatusDetail | str, open_enum_validator(StateStepExecutionStatusDetail)
]
