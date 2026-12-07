from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateInstanceStatus(str, Enum):
    """The current state of the instance."""

    AWAITING_FULFILLMENT = "AWAITING_FULFILLMENT"
    PROVISIONING = "PROVISIONING"
    BOOTSTRAPPING = "BOOTSTRAPPING"
    RUNNING = "RUNNING"
    TERMINATED = "TERMINATED"

    __str__ = str.__str__


StateInstanceStatusOrStr: TypeAlias = Annotated[StateInstanceStatus | str, open_enum_validator(StateInstanceStatus)]
