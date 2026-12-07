from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetClusterSessionCredentials(str, Enum):
    ELASTIC_MAP_REDUCE_GET_CLUSTER_SESSION_CREDENTIALS = "ElasticMapReduce.GetClusterSessionCredentials"

    __str__ = str.__str__


XAmzTargetGetClusterSessionCredentialsOrStr: TypeAlias = Annotated[
    XAmzTargetGetClusterSessionCredentials | str, open_enum_validator(XAmzTargetGetClusterSessionCredentials)
]
