from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListInstanceFleets(str, Enum):
    ELASTIC_MAP_REDUCE_LIST_INSTANCE_FLEETS = "ElasticMapReduce.ListInstanceFleets"

    __str__ = str.__str__


XAmzTargetListInstanceFleetsOrStr: TypeAlias = Annotated[
    XAmzTargetListInstanceFleets | str, open_enum_validator(XAmzTargetListInstanceFleets)
]
