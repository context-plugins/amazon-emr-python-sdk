from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetModifyInstanceFleet(str, Enum):
    ELASTIC_MAP_REDUCE_MODIFY_INSTANCE_FLEET = "ElasticMapReduce.ModifyInstanceFleet"

    __str__ = str.__str__


XAmzTargetModifyInstanceFleetOrStr: TypeAlias = Annotated[
    XAmzTargetModifyInstanceFleet | str, open_enum_validator(XAmzTargetModifyInstanceFleet)
]
