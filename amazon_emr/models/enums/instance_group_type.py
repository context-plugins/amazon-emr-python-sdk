from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceGroupType(str, Enum):
    """The type of the instance group. Valid values are MASTER, CORE or TASK."""

    MASTER = "MASTER"
    CORE = "CORE"
    TASK = "TASK"

    __str__ = str.__str__


InstanceGroupTypeOrStr: TypeAlias = Annotated[InstanceGroupType | str, open_enum_validator(InstanceGroupType)]
