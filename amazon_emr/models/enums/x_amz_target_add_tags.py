from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class XAmzTargetAddTags(str, Enum):
    ELASTIC_MAP_REDUCE_ADD_TAGS = "ElasticMapReduce.AddTags"

    __str__ = str.__str__


XAmzTargetAddTagsOrStr: TypeAlias = Annotated[XAmzTargetAddTags | str, open_enum_validator(XAmzTargetAddTags)]
