from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribeSecurityConfiguration(str, Enum):
    ELASTIC_MAP_REDUCE_DESCRIBE_SECURITY_CONFIGURATION = "ElasticMapReduce.DescribeSecurityConfiguration"

    __str__ = str.__str__


XAmzTargetDescribeSecurityConfigurationOrStr: TypeAlias = Annotated[
    XAmzTargetDescribeSecurityConfiguration | str, open_enum_validator(XAmzTargetDescribeSecurityConfiguration)
]
