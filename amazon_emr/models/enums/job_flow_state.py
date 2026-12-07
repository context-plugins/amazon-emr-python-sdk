from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class JobFlowState(str, Enum):
    STARTING = "STARTING"
    BOOTSTRAPPING = "BOOTSTRAPPING"
    RUNNING = "RUNNING"
    WAITING = "WAITING"
    SHUTTING_DOWN = "SHUTTING_DOWN"
    TERMINATED = "TERMINATED"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    __str__ = str.__str__


JobFlowStateOrStr: TypeAlias = Annotated[JobFlowState | str, open_enum_validator(JobFlowState)]
