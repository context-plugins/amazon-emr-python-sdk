from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDeleteSecurityConfiguration(str, Enum):
    ELASTIC_MAP_REDUCE_DELETE_SECURITY_CONFIGURATION = "ElasticMapReduce.DeleteSecurityConfiguration"

    __str__ = str.__str__


XAmzTargetDeleteSecurityConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDeleteSecurityConfiguration | str, open_enum_validator(XAmzTargetDeleteSecurityConfiguration)
]
