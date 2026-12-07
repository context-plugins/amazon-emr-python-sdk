from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetDescribePersistentAppUi(str, Enum):
    ELASTIC_MAP_REDUCE_DESCRIBE_PERSISTENT_APP_UI = "ElasticMapReduce.DescribePersistentAppUI"

    __str__ = str.__str__


XAmzTargetDescribePersistentAppUiOrStr: TypeAlias = Annotated[
    XAmzTargetDescribePersistentAppUi | str, open_enum_validator(XAmzTargetDescribePersistentAppUi)
]
