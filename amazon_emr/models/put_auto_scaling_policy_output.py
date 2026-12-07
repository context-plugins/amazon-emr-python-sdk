from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .auto_scaling_policy_description import AutoScalingPolicyDescription, AutoScalingPolicyDescriptionDict


class PutAutoScalingPolicyOutput(SdkBaseModel):
    cluster_id: Optional[str] = Field(default=UNSET, alias="ClusterId")
    """Specifies the ID of a cluster. The instance group to which the automatic scaling policy is applied is within this
    cluster."""

    instance_group_id: Optional[str] = Field(default=UNSET, alias="InstanceGroupId")
    """Specifies the ID of the instance group to which the scaling policy is applied."""

    auto_scaling_policy: Optional[AutoScalingPolicyDescription] = Field(default=UNSET, alias="AutoScalingPolicy")
    cluster_arn: Optional[str] = Field(default=UNSET, alias="ClusterArn")
    """The Amazon Resource Name (ARN) of the cluster."""


class PutAutoScalingPolicyOutputDict(TypedDict):
    cluster_id: NotRequired[str]
    instance_group_id: NotRequired[str]
    auto_scaling_policy: NotRequired[AutoScalingPolicyDescriptionDict]
    cluster_arn: NotRequired[str]
