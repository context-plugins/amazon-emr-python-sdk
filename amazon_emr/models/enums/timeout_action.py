from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TimeoutAction(str, Enum):
    """The action to take when TargetSpotCapacity has not been fulfilled when the TimeoutDurationMinutes has expired;
    that is, when all Spot Instances could not be provisioned within the Spot provisioning timeout. Valid values are
    TERMINATE_CLUSTER and SWITCH_TO_ON_DEMAND. SWITCH_TO_ON_DEMAND specifies that if no Spot Instances are available,
    On-Demand Instances should be provisioned to fulfill any remaining Spot capacity."""

    SWITCH_TO_ON_DEMAND = "SWITCH_TO_ON_DEMAND"
    TERMINATE_CLUSTER = "TERMINATE_CLUSTER"

    __str__ = str.__str__


TimeoutActionOrStr: TypeAlias = Annotated[TimeoutAction | str, open_enum_validator(TimeoutAction)]
