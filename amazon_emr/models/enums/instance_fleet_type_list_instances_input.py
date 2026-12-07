from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceFleetTypeListInstancesInput(str, Enum):
    """The node type of the instance fleet. For example MASTER, CORE, or TASK."""

    MASTER = "MASTER"
    CORE = "CORE"
    TASK = "TASK"

    __str__ = str.__str__


InstanceFleetTypeListInstancesInputOrStr: TypeAlias = Annotated[
    InstanceFleetTypeListInstancesInput | str, open_enum_validator(InstanceFleetTypeListInstancesInput)
]
