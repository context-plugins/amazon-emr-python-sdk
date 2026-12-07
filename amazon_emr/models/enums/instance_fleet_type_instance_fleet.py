from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceFleetTypeInstanceFleet(str, Enum):
    """The node type that the instance fleet hosts. Valid values are MASTER, CORE, or TASK."""

    MASTER = "MASTER"
    CORE = "CORE"
    TASK = "TASK"

    __str__ = str.__str__


InstanceFleetTypeInstanceFleetOrStr: TypeAlias = Annotated[
    InstanceFleetTypeInstanceFleet | str, open_enum_validator(InstanceFleetTypeInstanceFleet)
]
