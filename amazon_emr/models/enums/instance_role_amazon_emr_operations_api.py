from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceRoleAmazonEmrOperationsApi(str, Enum):
    """Instance group role in the cluster"""

    MASTER = "MASTER"
    CORE = "CORE"
    TASK = "TASK"

    __str__ = str.__str__


InstanceRoleAmazonEmrOperationsApiOrStr: TypeAlias = Annotated[
    InstanceRoleAmazonEmrOperationsApi | str, open_enum_validator(InstanceRoleAmazonEmrOperationsApi)
]
