from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEmrSecurityConfigurationApi(str, Enum):
    ELASTIC_MAP_REDUCE_CREATE_SECURITY_CONFIGURATION = "ElasticMapReduce.CreateSecurityConfiguration"

    __str__ = str.__str__


XAmzTargetAmazonEmrSecurityConfigurationApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEmrSecurityConfigurationApi | str, open_enum_validator(XAmzTargetAmazonEmrSecurityConfigurationApi)
]
