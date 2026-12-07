from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListStudioSessionMappings(str, Enum):
    ELASTIC_MAP_REDUCE_LIST_STUDIO_SESSION_MAPPINGS = "ElasticMapReduce.ListStudioSessionMappings"

    __str__ = str.__str__


XAmzTargetListStudioSessionMappingsOrStr: TypeAlias = Annotated[
    XAmzTargetListStudioSessionMappings | str, open_enum_validator(XAmzTargetListStudioSessionMappings)
]
