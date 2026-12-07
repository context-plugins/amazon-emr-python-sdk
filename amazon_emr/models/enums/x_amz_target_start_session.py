from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetStartSession(str, Enum):
    ELASTIC_MAP_REDUCE_START_SESSION = "ElasticMapReduce.StartSession"

    __str__ = str.__str__


XAmzTargetStartSessionOrStr: TypeAlias = Annotated[
    XAmzTargetStartSession | str, open_enum_validator(XAmzTargetStartSession)
]
