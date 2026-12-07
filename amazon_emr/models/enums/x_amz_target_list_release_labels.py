from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListReleaseLabels(str, Enum):
    ELASTIC_MAP_REDUCE_LIST_RELEASE_LABELS = "ElasticMapReduce.ListReleaseLabels"

    __str__ = str.__str__


XAmzTargetListReleaseLabelsOrStr: TypeAlias = Annotated[
    XAmzTargetListReleaseLabels | str, open_enum_validator(XAmzTargetListReleaseLabels)
]
