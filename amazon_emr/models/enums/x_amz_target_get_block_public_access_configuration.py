from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetBlockPublicAccessConfiguration(str, Enum):
    ELASTIC_MAP_REDUCE_GET_BLOCK_PUBLIC_ACCESS_CONFIGURATION = "ElasticMapReduce.GetBlockPublicAccessConfiguration"

    __str__ = str.__str__


XAmzTargetGetBlockPublicAccessConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetGetBlockPublicAccessConfiguration | str, open_enum_validator(XAmzTargetGetBlockPublicAccessConfiguration)
]
