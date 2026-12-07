from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceGroupTypeAmazonEmrOperationsApi(str, Enum):
    MASTER = "MASTER"
    CORE = "CORE"
    TASK = "TASK"

    __str__ = str.__str__


InstanceGroupTypeAmazonEmrOperationsApiOrStr: TypeAlias = Annotated[
    InstanceGroupTypeAmazonEmrOperationsApi | str, open_enum_validator(InstanceGroupTypeAmazonEmrOperationsApi)
]
