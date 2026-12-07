from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StepState(str, Enum):
    PENDING = "PENDING"
    CANCEL_PENDING = "CANCEL_PENDING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"
    FAILED = "FAILED"
    INTERRUPTED = "INTERRUPTED"

    __str__ = str.__str__


StepStateOrStr: TypeAlias = Annotated[StepState | str, open_enum_validator(StepState)]
