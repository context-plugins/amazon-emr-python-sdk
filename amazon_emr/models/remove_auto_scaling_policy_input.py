from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveAutoScalingPolicyInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """Specifies the ID of a cluster. The instance group to which the automatic scaling policy is applied is within this
    cluster."""

    instance_group_id: str = Field(alias="InstanceGroupId")
    """Specifies the ID of the instance group to which the scaling policy is applied."""


class RemoveAutoScalingPolicyInputDict(TypedDict):
    cluster_id: str
    instance_group_id: str
