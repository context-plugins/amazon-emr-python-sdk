from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetListSupportedInstanceTypes(str, Enum):
    ELASTIC_MAP_REDUCE_LIST_SUPPORTED_INSTANCE_TYPES = "ElasticMapReduce.ListSupportedInstanceTypes"

    __str__ = str.__str__


XAmzTargetListSupportedInstanceTypesOrStr: TypeAlias = Annotated[
    XAmzTargetListSupportedInstanceTypes | str, open_enum_validator(XAmzTargetListSupportedInstanceTypes)
]
