from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetPutBlockPublicAccessConfiguration(str, Enum):
    ELASTIC_MAP_REDUCE_PUT_BLOCK_PUBLIC_ACCESS_CONFIGURATION = "ElasticMapReduce.PutBlockPublicAccessConfiguration"

    __str__ = str.__str__


XAmzTargetPutBlockPublicAccessConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetPutBlockPublicAccessConfiguration | str, open_enum_validator(XAmzTargetPutBlockPublicAccessConfiguration)
]
