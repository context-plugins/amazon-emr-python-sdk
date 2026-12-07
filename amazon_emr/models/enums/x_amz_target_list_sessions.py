from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSessions(str, Enum):
    ELASTIC_MAP_REDUCE_LIST_SESSIONS = "ElasticMapReduce.ListSessions"

    __str__ = str.__str__


XAmzTargetListSessionsOrStr: TypeAlias = Annotated[
    XAmzTargetListSessions | str, open_enum_validator(XAmzTargetListSessions)
]
