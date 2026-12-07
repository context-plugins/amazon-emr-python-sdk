from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .scaling_constraints import ScalingConstraints, ScalingConstraintsDict
from .scaling_rule import ScalingRule, ScalingRuleDict


class AutoScalingPolicy(SdkBaseModel):
    constraints: ScalingConstraints = Field(alias="Constraints")
    rules: list[ScalingRule] = Field(alias="Rules")
    """The scale-in and scale-out rules that comprise the automatic scaling policy."""


class AutoScalingPolicyDict(TypedDict):
    constraints: ScalingConstraintsDict
    rules: list[ScalingRuleDict]
