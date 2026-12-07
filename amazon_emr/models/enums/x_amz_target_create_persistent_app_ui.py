from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetCreatePersistentAppUi(str, Enum):
    ELASTIC_MAP_REDUCE_CREATE_PERSISTENT_APP_UI = "ElasticMapReduce.CreatePersistentAppUI"

    __str__ = str.__str__


XAmzTargetCreatePersistentAppUiOrStr: TypeAlias = Annotated[
    XAmzTargetCreatePersistentAppUi | str, open_enum_validator(XAmzTargetCreatePersistentAppUi)
]
