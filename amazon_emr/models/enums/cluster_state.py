from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ClusterState(str, Enum):
    STARTING = "STARTING"
    BOOTSTRAPPING = "BOOTSTRAPPING"
    RUNNING = "RUNNING"
    WAITING = "WAITING"
    TERMINATING = "TERMINATING"
    TERMINATED = "TERMINATED"
    TERMINATED_WITH_ERRORS = "TERMINATED_WITH_ERRORS"

    __str__ = str.__str__


ClusterStateOrStr: TypeAlias = Annotated[ClusterState | str, open_enum_validator(ClusterState)]
