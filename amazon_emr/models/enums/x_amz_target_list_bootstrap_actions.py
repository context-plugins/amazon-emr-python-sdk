from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListBootstrapActions(str, Enum):
    ELASTIC_MAP_REDUCE_LIST_BOOTSTRAP_ACTIONS = "ElasticMapReduce.ListBootstrapActions"

    __str__ = str.__str__


XAmzTargetListBootstrapActionsOrStr: TypeAlias = Annotated[
    XAmzTargetListBootstrapActions | str, open_enum_validator(XAmzTargetListBootstrapActions)
]
