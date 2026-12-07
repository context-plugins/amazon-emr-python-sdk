from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateListJobRuns(str, Enum):
    PENDING = "PENDING"
    SUBMITTED = "SUBMITTED"
    RUNNING = "RUNNING"
    FAILED = "FAILED"
    CANCELLED = "CANCELLED"
    CANCEL_PENDING = "CANCEL_PENDING"
    COMPLETED = "COMPLETED"

    __str__ = str.__str__


StateListJobRunsOrStr: TypeAlias = Annotated[StateListJobRuns | str, open_enum_validator(StateListJobRuns)]
