from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.market import MarketOrStr
from .simple_scaling_policy_configuration import SimpleScalingPolicyConfiguration, SimpleScalingPolicyConfigurationDict


class ScalingAction(SdkBaseModel):
    market: Optional[MarketOrStr] = Field(default=UNSET, alias="Market")
    """Not available for instance groups. Instance groups use the market type specified for the group."""

    simple_scaling_policy_configuration: SimpleScalingPolicyConfiguration = Field(
        alias="SimpleScalingPolicyConfiguration"
    )


class ScalingActionDict(TypedDict):
    market: NotRequired[MarketOrStr]
    simple_scaling_policy_configuration: SimpleScalingPolicyConfigurationDict
