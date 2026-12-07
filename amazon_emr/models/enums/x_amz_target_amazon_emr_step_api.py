from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEmrStepApi(str, Enum):
    ELASTIC_MAP_REDUCE_CANCEL_STEPS = "ElasticMapReduce.CancelSteps"

    __str__ = str.__str__


XAmzTargetAmazonEmrStepApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEmrStepApi | str, open_enum_validator(XAmzTargetAmazonEmrStepApi)
]
