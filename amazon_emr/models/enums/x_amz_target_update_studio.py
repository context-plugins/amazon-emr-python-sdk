from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetUpdateStudio(str, Enum):
    ELASTIC_MAP_REDUCE_UPDATE_STUDIO = "ElasticMapReduce.UpdateStudio"

    __str__ = str.__str__


XAmzTargetUpdateStudioOrStr: TypeAlias = Annotated[
    XAmzTargetUpdateStudio | str, open_enum_validator(XAmzTargetUpdateStudio)
]
