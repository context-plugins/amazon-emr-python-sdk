from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListInstanceGroups(str, Enum):
    ELASTIC_MAP_REDUCE_LIST_INSTANCE_GROUPS = "ElasticMapReduce.ListInstanceGroups"

    __str__ = str.__str__


XAmzTargetListInstanceGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetListInstanceGroups | str, open_enum_validator(XAmzTargetListInstanceGroups)
]
