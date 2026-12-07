from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteStudio(str, Enum):
    ELASTIC_MAP_REDUCE_DELETE_STUDIO = "ElasticMapReduce.DeleteStudio"

    __str__ = str.__str__


XAmzTargetDeleteStudioOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteStudio | str, open_enum_validator(XAmzTargetDeleteStudio)
]
