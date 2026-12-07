from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEmrStudioApi(str, Enum):
    ELASTIC_MAP_REDUCE_CREATE_STUDIO = "ElasticMapReduce.CreateStudio"

    __str__ = str.__str__


XAmzTargetAmazonEmrStudioApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEmrStudioApi | str, open_enum_validator(XAmzTargetAmazonEmrStudioApi)
]
