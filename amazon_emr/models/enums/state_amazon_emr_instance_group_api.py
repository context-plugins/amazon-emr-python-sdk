from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonEmrInstanceGroupApi(str, Enum):
    """Indicates the status of the automatic scaling policy."""

    PENDING = "PENDING"
    ATTACHING = "ATTACHING"
    ATTACHED = "ATTACHED"
    DETACHING = "DETACHING"
    DETACHED = "DETACHED"
    FAILED = "FAILED"

    __str__ = str.__str__


StateAmazonEmrInstanceGroupApiOrStr: TypeAlias = Annotated[
    StateAmazonEmrInstanceGroupApi | str, open_enum_validator(StateAmazonEmrInstanceGroupApi)
]
