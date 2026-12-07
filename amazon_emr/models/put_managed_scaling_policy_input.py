from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .managed_scaling_policy import ManagedScalingPolicy, ManagedScalingPolicyDict


class PutManagedScalingPolicyInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """Specifies the ID of an Amazon EMR cluster where the managed scaling policy is attached."""

    managed_scaling_policy: ManagedScalingPolicy = Field(alias="ManagedScalingPolicy")


class PutManagedScalingPolicyInputDict(TypedDict):
    cluster_id: str
    managed_scaling_policy: ManagedScalingPolicyDict
