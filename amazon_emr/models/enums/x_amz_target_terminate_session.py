from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetTerminateSession(str, Enum):
    ELASTIC_MAP_REDUCE_TERMINATE_SESSION = "ElasticMapReduce.TerminateSession"

    __str__ = str.__str__


XAmzTargetTerminateSessionOrStr: TypeAlias = Annotated[
    XAmzTargetTerminateSession | str, open_enum_validator(XAmzTargetTerminateSession)
]
