from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEmrSessionApi(str, Enum):
    ELASTIC_MAP_REDUCE_GET_SESSION = "ElasticMapReduce.GetSession"

    __str__ = str.__str__


XAmzTargetAmazonEmrSessionApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEmrSessionApi | str, open_enum_validator(XAmzTargetAmazonEmrSessionApi)
]
