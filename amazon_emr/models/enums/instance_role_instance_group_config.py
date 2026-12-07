from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceRoleInstanceGroupConfig(str, Enum):
    """The role of the instance group in the cluster."""

    MASTER = "MASTER"
    CORE = "CORE"
    TASK = "TASK"

    __str__ = str.__str__


InstanceRoleInstanceGroupConfigOrStr: TypeAlias = Annotated[
    InstanceRoleInstanceGroupConfig | str, open_enum_validator(InstanceRoleInstanceGroupConfig)
]
