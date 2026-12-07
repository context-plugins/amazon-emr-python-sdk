from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceRolePlacementGroupConfig(str, Enum):
    """Role of the instance in the cluster. Starting with Amazon EMR release 5.23.0, the only supported instance role is
    MASTER."""

    MASTER = "MASTER"
    CORE = "CORE"
    TASK = "TASK"

    __str__ = str.__str__


InstanceRolePlacementGroupConfigOrStr: TypeAlias = Annotated[
    InstanceRolePlacementGroupConfig | str, open_enum_validator(InstanceRolePlacementGroupConfig)
]
