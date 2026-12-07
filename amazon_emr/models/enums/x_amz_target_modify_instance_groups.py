from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyInstanceGroups(str, Enum):
    ELASTIC_MAP_REDUCE_MODIFY_INSTANCE_GROUPS = "ElasticMapReduce.ModifyInstanceGroups"

    __str__ = str.__str__


XAmzTargetModifyInstanceGroupsOrStr: TypeAlias = Annotated[
    XAmzTargetModifyInstanceGroups | str, open_enum_validator(XAmzTargetModifyInstanceGroups)
]
