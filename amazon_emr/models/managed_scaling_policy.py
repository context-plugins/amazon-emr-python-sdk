from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .compute_limits import ComputeLimits, ComputeLimitsDict
from .enums.scaling_strategy import ScalingStrategyOrStr


class ManagedScalingPolicy(SdkBaseModel):
    compute_limits: Optional[ComputeLimits] = Field(default=UNSET, alias="ComputeLimits")
    utilization_performance_index: Optional[int] = Field(default=UNSET, alias="UtilizationPerformanceIndex")
    """An integer value that represents an advanced scaling strategy. Setting a higher value optimizes for performance.
    Setting a lower value optimizes for resource conservation. Setting the value to 50 balances performance and resource
    conservation. Possible values are 1, 25, 50, 75, and 100."""

    scaling_strategy: Optional[ScalingStrategyOrStr] = Field(default=UNSET, alias="ScalingStrategy")
    """Determines whether a custom scaling utilization performance index can be set. Possible values include ADVANCED or
    DEFAULT."""


class ManagedScalingPolicyDict(TypedDict):
    compute_limits: NotRequired[ComputeLimitsDict]
    utilization_performance_index: NotRequired[int]
    scaling_strategy: NotRequired[ScalingStrategyOrStr]
