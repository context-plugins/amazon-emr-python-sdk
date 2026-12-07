from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEmrInstanceFleetApi(str, Enum):
    ELASTIC_MAP_REDUCE_ADD_INSTANCE_FLEET = "ElasticMapReduce.AddInstanceFleet"

    __str__ = str.__str__


XAmzTargetAmazonEmrInstanceFleetApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEmrInstanceFleetApi | str, open_enum_validator(XAmzTargetAmazonEmrInstanceFleetApi)
]
