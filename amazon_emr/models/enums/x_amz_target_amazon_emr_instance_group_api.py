from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEmrInstanceGroupApi(str, Enum):
    ELASTIC_MAP_REDUCE_ADD_INSTANCE_GROUPS = "ElasticMapReduce.AddInstanceGroups"

    __str__ = str.__str__


XAmzTargetAmazonEmrInstanceGroupApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEmrInstanceGroupApi | str, open_enum_validator(XAmzTargetAmazonEmrInstanceGroupApi)
]
