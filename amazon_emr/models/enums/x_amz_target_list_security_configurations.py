from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSecurityConfigurations(str, Enum):
    ELASTIC_MAP_REDUCE_LIST_SECURITY_CONFIGURATIONS = "ElasticMapReduce.ListSecurityConfigurations"

    __str__ = str.__str__


XAmzTargetListSecurityConfigurationsOrStr: TypeAlias = Annotated[
    XAmzTargetListSecurityConfigurations | str, open_enum_validator(XAmzTargetListSecurityConfigurations)
]
