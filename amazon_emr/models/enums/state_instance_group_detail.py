from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateInstanceGroupDetail(str, Enum):
    """State of instance group. The following values are no longer supported: STARTING, TERMINATED, and FAILED."""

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


StateInstanceGroupDetailOrStr: TypeAlias = Annotated[
    StateInstanceGroupDetail | str, open_enum_validator(StateInstanceGroupDetail)
]
