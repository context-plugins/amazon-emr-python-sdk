from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceFleetType(str, Enum):
    """The node type that the instance fleet hosts. Valid values are MASTER, CORE, and TASK."""

    MASTER = "MASTER"
    CORE = "CORE"
    TASK = "TASK"

    __str__ = str.__str__


InstanceFleetTypeOrStr: TypeAlias = Annotated[InstanceFleetType | str, open_enum_validator(InstanceFleetType)]
