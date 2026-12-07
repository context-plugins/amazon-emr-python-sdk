from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_scaling_policy import ManagedScalingPolicy, ManagedScalingPolicyDict


class GetManagedScalingPolicyOutput(SdkBaseModel):
    managed_scaling_policy: Optional[ManagedScalingPolicy] = Field(default=UNSET, alias="ManagedScalingPolicy")


class GetManagedScalingPolicyOutputDict(TypedDict):
    managed_scaling_policy: NotRequired[ManagedScalingPolicyDict]
