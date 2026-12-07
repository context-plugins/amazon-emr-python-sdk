from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListStudios(str, Enum):
    ELASTIC_MAP_REDUCE_LIST_STUDIOS = "ElasticMapReduce.ListStudios"

    __str__ = str.__str__


XAmzTargetListStudiosOrStr: TypeAlias = Annotated[
    XAmzTargetListStudios | str, open_enum_validator(XAmzTargetListStudios)
]
