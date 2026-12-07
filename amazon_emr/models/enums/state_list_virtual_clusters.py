from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateListVirtualClusters(str, Enum):
    RUNNING = "RUNNING"
    TERMINATING = "TERMINATING"
    TERMINATED = "TERMINATED"
    ARRESTED = "ARRESTED"

    __str__ = str.__str__


StateListVirtualClustersOrStr: TypeAlias = Annotated[
    StateListVirtualClusters | str, open_enum_validator(StateListVirtualClusters)
]
