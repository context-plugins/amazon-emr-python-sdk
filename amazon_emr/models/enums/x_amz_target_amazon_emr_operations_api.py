from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAmazonEmrOperationsApi(str, Enum):
    ELASTIC_MAP_REDUCE_GET_ON_CLUSTER_APP_UI_PRESIGNED_URL = "ElasticMapReduce.GetOnClusterAppUIPresignedURL"

    __str__ = str.__str__


XAmzTargetAmazonEmrOperationsApiOrStr: TypeAlias = Annotated[
    XAmzTargetAmazonEmrOperationsApi | str, open_enum_validator(XAmzTargetAmazonEmrOperationsApi)
]
