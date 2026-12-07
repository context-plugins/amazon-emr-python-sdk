from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteStudioSessionMapping(str, Enum):
    ELASTIC_MAP_REDUCE_DELETE_STUDIO_SESSION_MAPPING = "ElasticMapReduce.DeleteStudioSessionMapping"

    __str__ = str.__str__


XAmzTargetDeleteStudioSessionMappingOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteStudioSessionMapping | str, open_enum_validator(XAmzTargetDeleteStudioSessionMapping)
]
