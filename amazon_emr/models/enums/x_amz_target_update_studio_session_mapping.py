from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateStudioSessionMapping(str, Enum):
    ELASTIC_MAP_REDUCE_UPDATE_STUDIO_SESSION_MAPPING = "ElasticMapReduce.UpdateStudioSessionMapping"

    __str__ = str.__str__


XAmzTargetUpdateStudioSessionMappingOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateStudioSessionMapping | str, open_enum_validator(XAmzTargetUpdateStudioSessionMapping)
]
