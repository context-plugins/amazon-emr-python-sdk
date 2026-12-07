from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetStudioSessionMapping(str, Enum):
    ELASTIC_MAP_REDUCE_GET_STUDIO_SESSION_MAPPING = "ElasticMapReduce.GetStudioSessionMapping"

    __str__ = str.__str__


XAmzTargetGetStudioSessionMappingOrStr: TypeAlias = Annotated[
    XAmzTargetGetStudioSessionMapping | str, open_enum_validator(XAmzTargetGetStudioSessionMapping)
]
