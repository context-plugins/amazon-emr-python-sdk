from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonEmrVirtualClustersApi(str, Enum):
    """The state of the virtual cluster."""

    RUNNING = "RUNNING"
    TERMINATING = "TERMINATING"
    TERMINATED = "TERMINATED"
    ARRESTED = "ARRESTED"

    __str__ = str.__str__


StateAmazonEmrVirtualClustersApiOrStr: TypeAlias = Annotated[
    StateAmazonEmrVirtualClustersApi | str, open_enum_validator(StateAmazonEmrVirtualClustersApi)
]
