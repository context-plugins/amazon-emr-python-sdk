from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RemoveManagedScalingPolicyInput(SdkBaseModel):
    cluster_id: str = Field(alias="ClusterId")
    """Specifies the ID of the cluster from which the managed scaling policy will be removed."""


class RemoveManagedScalingPolicyInputDict(TypedDict):
    cluster_id: str
