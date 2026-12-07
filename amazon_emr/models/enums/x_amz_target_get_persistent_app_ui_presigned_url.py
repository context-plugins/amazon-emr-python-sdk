from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetGetPersistentAppUiPresignedUrl(str, Enum):
    ELASTIC_MAP_REDUCE_GET_PERSISTENT_APP_UI_PRESIGNED_URL = "ElasticMapReduce.GetPersistentAppUIPresignedURL"

    __str__ = str.__str__


XAmzTargetGetPersistentAppUiPresignedUrlOrStr: TypeAlias = Annotated[
    XAmzTargetGetPersistentAppUiPresignedUrl | str, open_enum_validator(XAmzTargetGetPersistentAppUiPresignedUrl)
]
