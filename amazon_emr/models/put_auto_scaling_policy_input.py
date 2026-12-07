from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .auto_scaling_policy import AutoScalingPolicy, AutoScalingPolicyDict


class PutAutoScalingPolicyInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """Specifies the ID of a cluster. The instance group to which the automatic scaling policy is applied is within this
    cluster."""

    instance_group_id: str = Field(alias="InstanceGroupId")
    """Specifies the ID of the instance group to which the automatic scaling policy is applied."""

    auto_scaling_policy: AutoScalingPolicy = Field(alias="AutoScalingPolicy")


class PutAutoScalingPolicyInputDict(TypedDict):
    cluster_id: str
    instance_group_id: str
    auto_scaling_policy: AutoScalingPolicyDict
