from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEmrStudioSessionMappingApi(str, Enum):
    ELASTIC_MAP_REDUCE_CREATE_STUDIO_SESSION_MAPPING = "ElasticMapReduce.CreateStudioSessionMapping"

    __str__ = str.__str__


XAmzTargetAmazonEmrStudioSessionMappingApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEmrStudioSessionMappingApi | str, open_enum_validator(XAmzTargetAmazonEmrStudioSessionMappingApi)
]
