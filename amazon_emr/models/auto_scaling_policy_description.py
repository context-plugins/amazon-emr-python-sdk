from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_policy_status import AutoScalingPolicyStatus, AutoScalingPolicyStatusDict
from .scaling_constraints import ScalingConstraints, ScalingConstraintsDict
from .scaling_rule import ScalingRule, ScalingRuleDict


class AutoScalingPolicyDescription(SdkBaseModel):
    status: Optional[AutoScalingPolicyStatus] = Field(default=UNSET, alias="Status")
    constraints: Optional[ScalingConstraints] = Field(default=UNSET, alias="Constraints")
    rules: Optional[list[ScalingRule]] = Field(default=UNSET, alias="Rules")
    """The scale-in and scale-out rules that comprise the automatic scaling policy."""


class AutoScalingPolicyDescriptionDict(TypedDict):
    status: NotRequired[AutoScalingPolicyStatusDict]
    constraints: NotRequired[ScalingConstraintsDict]
    rules: NotRequired[list[ScalingRuleDict]]
