from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetSessionEndpoint(str, Enum):
    ELASTIC_MAP_REDUCE_GET_SESSION_ENDPOINT = "ElasticMapReduce.GetSessionEndpoint"

    __str__ = str.__str__


XAmzTargetGetSessionEndpointOrStr: TypeAlias = Annotated[
    XAmzTargetGetSessionEndpoint | str, open_enum_validator(XAmzTargetGetSessionEndpoint)
]
