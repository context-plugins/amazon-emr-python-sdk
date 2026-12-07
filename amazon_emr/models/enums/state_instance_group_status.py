from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateInstanceGroupStatus(str, Enum):
    """The current state of the instance group."""

    PROVISIONING = "PROVISIONING"
    BOOTSTRAPPING = "BOOTSTRAPPING"
    RUNNING = "RUNNING"
    RECONFIGURING = "RECONFIGURING"
    RESIZING = "RESIZING"
    SUSPENDED = "SUSPENDED"
    TERMINATING = "TERMINATING"
    TERMINATED = "TERMINATED"
    ARRESTED = "ARRESTED"
    SHUTTING_DOWN = "SHUTTING_DOWN"
    ENDED = "ENDED"

    __str__ = str.__str__


StateInstanceGroupStatusOrStr: TypeAlias = Annotated[
    StateInstanceGroupStatus | str, open_enum_validator(StateInstanceGroupStatus)
]
