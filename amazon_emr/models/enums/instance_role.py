from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceRole(str, Enum):
    """Role of the instance in the cluster. Starting with Amazon EMR release 5.23.0, the only supported instance role is
    MASTER."""

    MASTER = "MASTER"
    CORE = "CORE"
    TASK = "TASK"

    __str__ = str.__str__


InstanceRoleOrStr: TypeAlias = Annotated[InstanceRole | str, open_enum_validator(InstanceRole)]
