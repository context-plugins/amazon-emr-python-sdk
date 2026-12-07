from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetSetVisibleToAllUsers(str, Enum):
    ELASTIC_MAP_REDUCE_SET_VISIBLE_TO_ALL_USERS = "ElasticMapReduce.SetVisibleToAllUsers"

    __str__ = str.__str__


XAmzTargetSetVisibleToAllUsersOrStr: TypeAlias = Annotated[
    XAmzTargetSetVisibleToAllUsers | str, open_enum_validator(XAmzTargetSetVisibleToAllUsers)
]
