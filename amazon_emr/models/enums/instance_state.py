from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceState(str, Enum):
    AWAITING_FULFILLMENT = "AWAITING_FULFILLMENT"
    PROVISIONING = "PROVISIONING"
    BOOTSTRAPPING = "BOOTSTRAPPING"
    RUNNING = "RUNNING"
    TERMINATED = "TERMINATED"

    __str__ = str.__str__


InstanceStateOrStr: TypeAlias = Annotated[InstanceState | str, open_enum_validator(InstanceState)]
